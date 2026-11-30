"""Local HTTP app: a small JSON API plus the single-page UI.

Stdlib only, bound to 127.0.0.1. No telemetry, no CDN, no external fonts.
"""

from __future__ import annotations

import base64
import json
import mimetypes
import threading
import time
import traceback
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

from . import kb
from .service import Service
from .taxonomy import CROPS
from .vision import VisionClient, ensure_server, find_running

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "web"
MAX_BODY = 24 * 1024 * 1024

SERVICE: Service | None = None
START_TIME = time.time()


def _json(handler: BaseHTTPRequestHandler, obj, status: int = 200) -> None:
    data = json.dumps(obj, ensure_ascii=False).encode()
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(data)))
    handler.send_header("Cache-Control", "no-store")
    handler.end_headers()
    handler.wfile.write(data)


class Handler(BaseHTTPRequestHandler):
    server_version = "Phyllomancy/0.1"

    def log_message(self, fmt, *args):  # quieter than the default
        pass

    def _body(self) -> bytes:
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_BODY:
            raise ValueError("request too large")
        return self.rfile.read(n)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/health":
            _json(self, {
                "ok": True,
                "model": bool(SERVICE and SERVICE.client),
                "kb": len(kb.load_conditions()),
                "uptime_s": round(time.time() - START_TIME, 1),
            })
            return
        if path == "/api/conditions":
            q = parse_qs(urlparse(self.path).query)
            crop = (q.get("crop") or [None])[0]
            _json(self, {"conditions": [
                {"id": c.id, "name": c.name, "type": c.type, "summary": c.summary}
                for c in sorted(kb.for_crop(crop), key=lambda x: x.name)
            ]})
            return
        if path == "/api/crops":
            _json(self, {"crops": [{"id": k, "name": v["name"]} for k, v in CROPS.items()]})
            return
        if path == "/api/cases":
            from .service import CASE_DIR
            files = sorted(CASE_DIR.glob("*.json"), reverse=True)[:20] if CASE_DIR.exists() else []
            out = []
            for f in files:
                try:
                    p = json.loads(f.read_text())
                    out.append({k: p.get(k) for k in ("case_id", "crop_name", "filename", "elapsed_s")} | {
                        "top": (p.get("hypotheses") or [{}])[0].get("name")})
                except Exception:
                    continue
            _json(self, {"cases": out})
            return
        self._static(path)

    def _static(self, path: str):
        if path in ("", "/"):
            path = "/index.html"
        target = (WEB / path.lstrip("/")).resolve()
        if not str(target).startswith(str(WEB.resolve())) or not target.is_file():
            self.send_error(404)
            return
        data = target.read_bytes()
        ctype = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        path = urlparse(self.path).path
        try:
            raw = self._body()
            body = json.loads(raw or b"{}")
        except Exception as e:
            _json(self, {"error": f"bad request: {e}"}, 400)
            return

        if path == "/api/analyze":
            try:
                data_url = body.get("image") or ""
                if "," in data_url:
                    data_url = data_url.split(",", 1)[1]
                image = base64.b64decode(data_url)
                if not image:
                    raise ValueError("empty image")
                payload = SERVICE.analyze(
                    image,
                    crop=body.get("crop") or None,
                    answers=body.get("answers") or {},
                    filename=body.get("filename") or "leaf.jpg",
                )
                _json(self, payload)
            except Exception as e:
                traceback.print_exc()
                _json(self, {"error": str(e)}, 500)
            return

        if path == "/api/followup":
            try:
                question = str(body.get("question") or "")[:800]
                payload = body.get("payload") or {}
                answer = SERVICE.followup(payload, question)
                _json(self, {"answer": answer})
            except Exception as e:
                _json(self, {"error": str(e)}, 500)
            return

        _json(self, {"error": "not found"}, 404)


def run(host: str = "127.0.0.1", port: int = 8000, no_model: bool = False, open_browser: bool = False) -> None:
    global SERVICE
    handle = None
    client = None
    if not no_model:
        url = find_running([8099])
        if url:
            client = VisionClient(url, timeout=300)
            print(f"Using existing model server at {url}")
        else:
            print("Starting local MiniCPM-V server (first load takes a few seconds)...")
            try:
                handle = ensure_server()
                client = VisionClient(handle.url, timeout=300)
                print(f"Model ready at {handle.url}")
            except Exception as e:
                print(f"Model unavailable ({e}); continuing in questionnaire-only mode.")
    SERVICE = Service(client)
    httpd = ThreadingHTTPServer((host, port), Handler)
    url = f"http://{host}:{port}"
    print(f"\nPhyllomancy running at {url}")
    print("Press Ctrl+C to stop.\n")
    if open_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
        if handle:
            handle.stop()
