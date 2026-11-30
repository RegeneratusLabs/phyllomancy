(() => {
  "use strict";

  const $ = (id) => document.getElementById(id);
  const state = {
    dataUrl: null,
    fileName: null,
    crop: "",
    answers: {},
    analysis: null,
    busy: false,
  };

  const esc = (s) =>
    String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  function toast(msg, ms = 3200) {
    const t = $("toast");
    t.textContent = msg;
    t.hidden = false;
    clearTimeout(toast._t);
    toast._t = setTimeout(() => (t.hidden = true), ms);
  }

  async function api(path, opts = {}) {
    const res = await fetch(path, {
      headers: { "Content-Type": "application/json" },
      ...opts,
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data.error || `Request failed (${res.status})`);
    return data;
  }

  async function boot() {
    try {
      const [health, crops] = await Promise.all([api("/api/health"), api("/api/crops")]);
      const sel = $("crop");
      for (const c of crops.crops) {
        const o = document.createElement("option");
        o.value = c.id;
        o.textContent = c.name;
        sel.appendChild(o);
      }
      const st = $("status");
      if (health.model) {
        st.classList.add("ok");
        $("statusText").textContent = "Model ready · offline";
      } else {
        st.classList.add("warn");
        $("statusText").textContent = "Questionnaire only";
      }
      $("status").title = `${health.kb} conditions in the local knowledge base`;
      const cc = $("condCount");
      if (cc) cc.textContent = `${health.kb} conditions`;
      const lc = $("libCount");
      if (lc) lc.textContent = String(health.kb);
    } catch (e) {
      $("status").classList.add("warn");
      $("statusText").textContent = "Server unavailable";
    }
  }

  // ---------- photo ----------
  const dz = $("dropzone");
  const fileInput = $("fileInput");

  function setPhoto(dataUrl, name, crop) {
    state.dataUrl = dataUrl;
    state.fileName = name;
    $("preview").src = dataUrl;
    $("preview").hidden = false;
    $("dzEmpty").hidden = true;
    $("clearBtn").hidden = false;
    if (crop) {
      $("crop").value = crop;
      state.crop = crop;
    }
    $("analyzeBtn").disabled = false;
  }

  function clearPhoto() {
    state.dataUrl = null;
    state.fileName = null;
    $("preview").hidden = true;
    $("preview").src = "";
    $("dzEmpty").hidden = false;
    $("clearBtn").hidden = true;
    $("analyzeBtn").disabled = true;
  }

  dz.addEventListener("click", (e) => {
    if (e.target.closest(".clear")) return;
    fileInput.click();
  });
  dz.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") fileInput.click();
  });
  $("clearBtn").addEventListener("click", (e) => {
    e.stopPropagation();
    clearPhoto();
  });

  ["dragenter", "dragover"].forEach((ev) =>
    dz.addEventListener(ev, (e) => {
      e.preventDefault();
      dz.classList.add("drag");
    })
  );
  ["dragleave", "drop"].forEach((ev) =>
    dz.addEventListener(ev, (e) => {
      e.preventDefault();
      dz.classList.remove("drag");
    })
  );
  dz.addEventListener("drop", (e) => {
    const f = e.dataTransfer.files?.[0];
    if (f) readFile(f);
  });
  fileInput.addEventListener("change", () => {
    const f = fileInput.files?.[0];
    if (f) readFile(f);
  });

  function readFile(file) {
    if (!file.type.startsWith("image/")) return toast("That file is not an image.");
    if (file.size > 20 * 1024 * 1024) return toast("Please use an image under 20 MB.");
    const r = new FileReader();
    r.onload = () => setPhoto(r.result, file.name);
    r.readAsDataURL(file);
  }

  document.querySelectorAll("[data-sample]").forEach((b) =>
    b.addEventListener("click", async () => {
      try {
        const res = await fetch(b.dataset.sample);
        const blob = await res.blob();
        const r = new FileReader();
        r.onload = () => setPhoto(r.result, b.dataset.name, b.dataset.crop);
        r.readAsDataURL(blob);
      } catch {
        toast("Sample image could not be loaded.");
      }
    })
  );

  // ---------- chips ----------
  document.querySelectorAll(".chips").forEach((group) => {
    const single = group.dataset.single;
    const multi = group.dataset.multi;
    group.addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b) return;
      if (single) {
        group.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b));
        state.answers[single] = b.dataset.value;
      } else if (multi) {
        b.classList.toggle("on");
        state.answers[multi] = [...group.querySelectorAll("button.on")].map((x) => x.dataset.value);
      }
    });
  });

  $("weather").addEventListener("change", (e) => (state.answers.weather = e.target.value));
  $("soil").addEventListener("change", (e) => (state.answers.soil = e.target.value));
  $("crop").addEventListener("change", (e) => {
    state.crop = e.target.value;
    state.answers.crop = e.target.value;
  });

  // ---------- analyse ----------
  $("analyzeBtn").addEventListener("click", analyze);

  async function analyze() {
    if (!state.dataUrl || state.busy) return;
    state.busy = true;
    $("analyzeBtn").disabled = true;
    $("emptyState").hidden = true;
    $("report").hidden = true;
    $("loading").hidden = false;
    $("loadingTitle").textContent = "Reading the leaf…";
    $("loadingSub").textContent = "Describing symptoms, then scoring a differential against the local evidence base.";
    const started = performance.now();
    const timer = setInterval(() => {
      $("elapsed").textContent = ((performance.now() - started) / 1000).toFixed(1) + " s";
    }, 100);
    $("results").scrollIntoView({ behavior: "smooth", block: "start" });

    try {
      const payload = await api("/api/analyze", {
        method: "POST",
        body: JSON.stringify({
          image: state.dataUrl,
          crop: state.crop || null,
          filename: state.fileName || "leaf.jpg",
          answers: state.answers,
        }),
      });
      state.analysis = payload;
      render(payload);
      $("loading").hidden = true;
      $("report").hidden = false;
      $("report").scrollIntoView({ behavior: "smooth", block: "start" });
    } catch (e) {
      $("loading").hidden = true;
      $("emptyState").hidden = false;
      toast(e.message || "Analysis failed.");
    } finally {
      clearInterval(timer);
      state.busy = false;
      $("analyzeBtn").disabled = !state.dataUrl;
    }
  }

  // ---------- render ----------
  function render(p) {
    const top = p.hypotheses?.[0];
    if (!top) return;
    const pct = Math.round(top.confidence * 100);
    const vision = p.vision || {};
    const quality = p.image?.issues || [];
    const mismatch =
      p.crop && vision.crop && vision.crop !== p.crop
        ? `The model leaned toward <b>${esc(vision.crop)}</b>, but the crop you chose is <b>${esc(p.crop_name)}</b>. The differential is scored for your crop.`
        : "";

    const report = $("report");
    report.innerHTML = `
      <div class="report-top">
        <div class="report-kicker">
          <span class="label">Most consistent with</span>
          <span class="chip type">${esc(top.type_label)}</span>
          <span class="chip tier">Evidence tier ${esc(p.tier)}</span>
          ${p.elapsed_s ? `<span class="chip">${esc(p.elapsed_s)} s on device</span>` : ""}
        </div>
        <h2>${esc(top.name)}</h2>
        <p class="report-sub">${esc(top.summary)}</p>
        <div class="confidence">
          <div class="meter"><i style="width:${Math.max(6, pct)}%"></i></div>
          <b>${esc(top.confidence_label)} · ${pct}% relative</b>
        </div>
        <p class="tier-note">${esc(p.tier_note)}</p>
      </div>

      ${quality.length ? `<div class="notice warn">${icon("warn")}<div><b>Photo note.</b> ${quality.map(esc).join(" ")}</div></div>` : ""}
      ${mismatch ? `<div class="notice warn">${icon("warn")}<div>${mismatch}</div></div>` : ""}
      ${(p.hard_blocks || []).map((b) => `<div class="notice stop">${icon("stop")}<div><b>Hard stop.</b> ${esc(b)}</div></div>`).join("")}

      <div class="report-shell">
        <div class="tabs" role="tablist">
          <button class="tab on" data-tab="diff" role="tab">Differential</button>
          <button class="tab" data-tab="min" role="tab">Minerals &amp; soil</button>
          <button class="tab" data-tab="plan" role="tab">Action plan</button>
          <button class="tab" data-tab="confirm" role="tab">Confirm</button>
        </div>
        <div class="panel" id="tab-diff">${renderDiff(p)}</div>
        <div class="panel" id="tab-min" hidden>${renderMinerals(p)}</div>
        <div class="panel" id="tab-plan" hidden>${renderPlan(p)}</div>
        <div class="panel" id="tab-confirm" hidden>${renderConfirm(p)}</div>
      </div>

      <div class="report-actions">
        <button class="ghost primary-sm" id="downloadBtn" type="button">Download report (.md)</button>
        <button class="ghost" id="copyBtn" type="button">Copy summary</button>
        <button class="ghost" id="newBtn" type="button">New diagnosis</button>
      </div>

      <div class="follow">
        <h3>Ask a follow-up</h3>
        <p class="sub">Answered locally from this case and the curated notes. It will not invent a rate or a product.</p>
        <div class="follow-row">
          <input id="followInput" placeholder="e.g. how do I raise pH without hurting the potatoes?" maxlength="500">
          <button id="followBtn" type="button">Ask</button>
        </div>
        <div class="answer" id="followAnswer"></div>
      </div>
    `;

    report.querySelectorAll(".tab").forEach((t) =>
      t.addEventListener("click", () => {
        report.querySelectorAll(".tab").forEach((x) => x.classList.toggle("on", x === t));
        ["diff", "min", "plan", "confirm"].forEach((k) => {
          const el = $("tab-" + k);
          if (el) el.hidden = k !== t.dataset.tab;
        });
      })
    );

    $("downloadBtn").addEventListener("click", () => {
      const blob = new Blob([p.markdown || ""], { type: "text/markdown;charset=utf-8" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = `phyllomancy-${(p.crop || "leaf")}-${(top.id || "report")}.md`;
      a.click();
      URL.revokeObjectURL(a.href);
    });
    $("copyBtn").addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(p.markdown || "");
        toast("Report copied.");
      } catch {
        toast("Clipboard is blocked; download the report instead.");
      }
    });
    $("newBtn").addEventListener("click", () => {
      clearPhoto();
      $("report").hidden = true;
      $("emptyState").hidden = false;
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
    $("followBtn").addEventListener("click", askFollowup);
    $("followInput").addEventListener("keydown", (e) => {
      if (e.key === "Enter") askFollowup();
    });
  }

  function icon(kind) {
    if (kind === "stop")
      return `<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 5.5v6M10 14.2v.6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>`;
    return `<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 3 18 17H2L10 3Z" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M10 8v4M10 14.4v.5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>`;
  }

  function renderDiff(p) {
    const hs = p.hypotheses || [];
    const seen = p.observations?.from_photo || [];
    const said = p.observations?.from_you || [];
    const obsLine = seen.length || said.length
      ? `<p class="sub">Model saw: ${seen.map((x) => esc(x.replaceAll("_", " "))).join(", ") || "—"}${
          said.length ? ` · You added: ${said.map((x) => esc(x.replaceAll("_", " "))).join(", ")}` : ""
        }</p>`
      : "";
    return `
      <h3>What else it could be</h3>
      ${obsLine}
      ${hs
        .map(
          (h, i) => `
        <div class="hypo ${i === 0 ? "first" : ""}">
          <div class="rank">${i + 1}</div>
          <div>
            <h4>${esc(h.name)} ${h.sci ? `<span class="sci">${esc(h.sci)}</span>` : ""}</h4>
            <p>${esc(h.summary)}</p>
            ${h.matched?.length ? `<p class="why">Supports: ${h.matched.map(esc).join("; ")}</p>` : ""}
            ${h.missing?.length ? `<p class="why">Not seen: ${h.missing.map(esc).join("; ")}</p>` : ""}
          </div>
          <div class="score">
            <b>${Math.round(h.confidence * 100)}%</b>
            <span>${esc(h.confidence_label)}</span>
            <div class="mini-meter"><i style="width:${Math.max(5, Math.round(h.confidence * 100))}%"></i></div>
          </div>
        </div>`
        )
        .join("")}
    `;
  }

  function gradeClass(g) {
    const k = String(g || "").toLowerCase();
    if (k.startsWith("s")) return "s";
    if (k.startsWith("m")) return "m";
    if (k.startsWith("l")) return "l";
    return "a";
  }

  function renderMinerals(p) {
    const ns = p.minerals?.nutrients || [];
    if (!ns.length) {
      const weak = p.minerals?.weak || [];
      return `<h3>No strong mineral signal</h3><p class="sub">The leading candidates are not primarily nutritional.</p>
        <p>Do not add nutrients blindly. A soil test (pH, EC, organic matter, and the nutrients relevant to this crop) is cheaper than a guess, and it is the only way to separate a deficiency from a lock-up.</p>
        ${weak.length ? `<div class="subhead">Weak or indirect signals — check, don’t treat</div><p class="sub">${weak.map((n) => `<b>${esc(n.name)}</b> (${esc(n.nutrient)})`).join(" · ")}</p>` : ""}`;
    }
    return `
      <h3>What the pattern suggests about the soil</h3>
      <p class="sub">These are predisposing factors and lookalikes, not confirmed deficiencies. Each one needs a test before dosing.</p>
      ${ns
        .map(
          (n) => `
        <div class="mineral">
          <div class="mineral-top"><span class="sym">${esc(n.nutrient)}</span><b>${esc(n.name)}</b>
            <span class="chip">${n.mobile ? "mobile in plant" : "immobile in plant"}</span></div>
          <p>${esc(n.role)}</p>
          <ul>${(n.links || []).slice(0, 4).map((l) => `<li>${esc(l.relation)} <span class="grade ${gradeClass(l.grade)}">${esc(l.grade || "—")}</span>${l.condition ? ` <em>via ${esc(l.condition)}</em>` : ""}</li>`).join("")}</ul>
          <div class="test"><b>Test:</b> ${esc(n.test)}</div>
        </div>`
        )
        .join("")}
      <p class="sub" style="margin-top:16px">Mobility tells you where to look: mobile nutrients (N, P, K, Mg) show on old leaves first; immobile ones (Ca, Fe, Mn, Zn, B, S) show on new growth.</p>
    `;
  }

  function renderPlan(p) {
    const acts = p.actions || [];
    return `
      <h3>Organic / regenerative plan</h3>
      <p class="sub">Ordered from “do now” to “change the system”. Products are named only where the evidence supports a class of input.</p>
      <div class="plan">
        ${acts
          .map(
            (a, i) => `<div class="plan-step"><b>${i + 1}</b><div>${esc(a)}</div></div>`
          )
          .join("")}
      </div>
      ${p.avoid?.length ? `<div class="subhead">Do not</div><ul class="list cross">${p.avoid.map((a) => `<li>${esc(a)}</li>`).join("")}</ul>` : ""}
      ${p.safe_anyway?.length ? `<div class="subhead">Safe under almost every hypothesis</div><ul class="list check">${p.safe_anyway.map((a) => `<li>${esc(a)}</li>`).join("")}</ul>` : ""}
    `;
  }

  function renderConfirm(p) {
    const cs = p.confirm || [];
    return `
      <h3>What would change the answer</h3>
      <p class="sub">A photograph shows a pattern, not a cause. Do the cheapest discriminating test before spending money.</p>
      <div class="confirm-grid">
        ${cs.map((c, i) => `<div class="confirm-card"><b>Check ${i + 1}</b>${esc(c)}</div>`).join("")}
      </div>
      ${p.sources?.length ? `<div class="subhead">Sources</div><div class="sources">${p.sources.map((s) => `<a href="${esc(s)}" target="_blank" rel="noopener">${esc(s)}</a>`).join("")}</div>` : ""}
      <div class="subhead">Model & evidence</div>
      <p class="sub">${esc(p.model || "")} · tier ${esc(p.tier)} · ${esc(p.tier_note || "")}</p>
    `;
  }

  async function askFollowup() {
    if (!state.analysis) return;
    const q = $("followInput").value.trim();
    if (!q) return;
    const box = $("followAnswer");
    box.classList.add("show");
    box.textContent = "Thinking locally…";
    try {
      const slim = {
        crop_name: state.analysis.crop_name,
        hypotheses: state.analysis.hypotheses,
        minerals: state.analysis.minerals,
        actions: state.analysis.actions,
        confirm: state.analysis.confirm,
        tier: state.analysis.tier,
      };
      const r = await api("/api/followup", {
        method: "POST",
        body: JSON.stringify({ question: q, payload: slim }),
      });
      box.textContent = r.answer || "No answer.";
    } catch (e) {
      box.textContent = e.message || "Follow-up failed.";
    }
  }

  boot();
})();
