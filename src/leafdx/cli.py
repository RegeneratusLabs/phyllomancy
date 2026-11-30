"""Command line entry points: analyse one photo, validate the KB, or serve."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import kb
from .service import Service
from .vision import VisionClient, ensure_server, find_running


def cmd_analyze(args: argparse.Namespace) -> int:
    image = Path(args.image).read_bytes()
    answers = json.loads(Path(args.answers).read_text()) if args.answers else {}
    if args.weather:
        answers["weather"] = args.weather
    if args.soil:
        answers["soil"] = args.soil
    if args.pattern:
        answers["pattern"] = args.pattern
    if args.age:
        answers["leaf_age"] = args.age
    handle = None
    client = None
    if not args.no_model:
        url = find_running([args.port]) if args.port else find_running()
        if not url:
            if args.no_start:
                print("No local model server found. Start one with: leafdx serve", file=sys.stderr)
                return 2
            handle = ensure_server(ctx=args.ctx, image_max_tokens=args.image_tokens)
            url = handle.url
        client = VisionClient(url, timeout=args.timeout)
    try:
        svc = Service(client)
        payload = svc.analyze(image, crop=args.crop, answers=answers, filename=Path(args.image).name)
    finally:
        if handle:
            handle.stop()
    if args.json:
        print(json.dumps({k: v for k, v in payload.items() if k != "markdown"}, indent=2))
    else:
        print(payload["markdown"])
    if args.out:
        Path(args.out).write_text(payload["markdown"])
        print(f"\nWrote {args.out}", file=sys.stderr)
    return 0


def cmd_conditions(args: argparse.Namespace) -> int:
    conds = kb.for_crop(args.crop)
    for c in sorted(conds, key=lambda x: (x.type, x.name)):
        print(f"{c.id:<30} {c.type:<10} {c.name}")
    print(f"\n{len(conds)} conditions" + (f" for {args.crop}" if args.crop else ""))
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    conds = kb.load_conditions()
    print(f"conditions: {len(conds)}")
    bad = []
    for c in conds.values():
        for tag in c.tags:
            if tag not in kb.TAGS:
                bad.append((c.id, tag))
        if c.type not in kb.TYPES:
            bad.append((c.id, f"type:{c.type}"))
    if bad:
        print("unknown tags/types:")
        for row in bad:
            print("  ", row)
    else:
        print("all tags and types valid")
    for crop in kb.SHORTLIST:
        names = kb.shortlist_for(crop)
        missing = [i for i in kb.SHORTLIST[crop] if i not in conds]
        if missing:
            print(f"{crop}: missing shortlist ids {missing}")
    print("model:", "present" if (Path(__file__).resolve().parents[2] / "models/minicpm-v-4.7-1b/MiniCPM-V-4_7-1B-Q4_K_M.gguf").exists() else "missing")
    return 0 if not bad else 1


def cmd_serve(args: argparse.Namespace) -> int:
    from .server import run

    run(host=args.host, port=args.port, no_model=args.no_model, open_browser=args.open)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="leafdx", description="Local, offline leaf pest & disease diagnosis")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("analyze", help="analyse one leaf photo")
    a.add_argument("image")
    a.add_argument("--crop")
    a.add_argument("--answers", help="JSON file with questionnaire answers")
    a.add_argument("--weather")
    a.add_argument("--soil")
    a.add_argument("--pattern")
    a.add_argument("--age", choices=["old", "young", "mixed"])
    a.add_argument("--out", help="write markdown report here")
    a.add_argument("--json", action="store_true")
    a.add_argument("--no-model", action="store_true", help="questionnaire/knowledge only")
    a.add_argument("--no-start", action="store_true", help="do not start a model server")
    a.add_argument("--port", type=int, default=0)
    a.add_argument("--ctx", type=int, default=4096)
    a.add_argument("--image-tokens", type=int, default=256)
    a.add_argument("--timeout", type=float, default=300)
    a.set_defaults(func=cmd_analyze)

    c = sub.add_parser("conditions", help="list conditions")
    c.add_argument("--crop")
    c.set_defaults(func=cmd_conditions)

    k = sub.add_parser("check", help="validate the knowledge base")
    k.set_defaults(func=cmd_check)

    s = sub.add_parser("serve", help="run the local web app")
    s.add_argument("--host", default="127.0.0.1")
    s.add_argument("--port", type=int, default=8000)
    s.add_argument("--no-model", action="store_true")
    s.add_argument("--open", action="store_true")
    s.set_defaults(func=cmd_serve)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
