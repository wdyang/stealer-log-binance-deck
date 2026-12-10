"""Add a phone layout to the Binance deck (index.html). Run once on the original file."""
import sys

path = sys.argv[1]
s = open(path, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f"expected {count} of {old[:60]!r}, found {n}"
    s = s.replace(old, new)


# 1. viewport: let the page run under the notch / home bar and size it ourselves
rep('<meta name="viewport" content="width=device-width,initial-scale=1">',
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
    '<meta name="theme-color" content="#0c0d10">')

# 2. CSS, appended to the presenter stylesheet
CSS = r"""
/* ---------- mobile: phones held upright (body.bx-m) ----------
   graph on top, copy in a bottom sheet, nav bar at the thumb. */
body.bx-m {
  --top-h: 46px; --stage-h: 41dvh; --nav-h: 56px; --cred-h: 28px;
  --safe-b: env(safe-area-inset-bottom, 0px);
  --sheet-top: calc(var(--top-h) + var(--stage-h));
  --sheet-bot: calc(var(--nav-h) + var(--cred-h) + var(--safe-b));
}
body.bx-m #stage, body.bx-m.bx-cover #stage {
  left: 0 !important; right: 0 !important; top: var(--top-h) !important;
  bottom: auto !important; height: var(--stage-h) !important; width: auto !important;
}
body.bx-m #bx-top { gap: 12px; padding: 0 14px; }
body.bx-m #bx-brand { display: none; }
body.bx-m #bx-chapters { gap: 4px; }
body.bx-m .bx-ch { padding: 14px 0; }
body.bx-m .bx-ch .bx-bar { margin: 0; height: 5px; }
body.bx-m .bx-ch span { display: none; }
body.bx-m #bx-count { font-size: 11.5px; }

/* the sheet */
body.bx-m #bx-panel {
  top: var(--sheet-top); bottom: var(--sheet-bot) !important; width: 100%; padding: 26px 20px 24px;
  border-right: 0; border-top: 1px solid var(--line); border-radius: 14px 14px 0 0;
  box-shadow: 0 -10px 30px rgba(0, 0, 0, .45); overscroll-behavior: contain; -webkit-overflow-scrolling: touch;
  transition: top .32s cubic-bezier(.2, .7, .2, 1); touch-action: pan-y;
}
body.bx-m.bx-open #bx-panel { top: calc(var(--top-h) + 10px); }
#bx-grab { display: none; }
body.bx-m #bx-grab {
  display: block; position: fixed; z-index: 16; left: 50%; top: var(--sheet-top); transform: translateX(-50%);
  width: 88px; height: 22px; padding: 0; border: 0; background: none; cursor: pointer; touch-action: none;
  transition: top .32s cubic-bezier(.2, .7, .2, 1);
}
body.bx-m.bx-open #bx-grab { top: calc(var(--top-h) + 10px); }
body.bx-m #bx-grab::before { content: ""; display: block; width: 38px; height: 4px; margin: 9px auto 0; border-radius: 2px; background: #3a3e48; }
body.bx-m.bx-cover #bx-grab { display: none; }
body.bx-m .bx-kicker { margin-bottom: 10px; font-size: 11px; }
body.bx-m #bx-panel h1 { margin-bottom: 10px; font-size: 23px; line-height: 1.15; }
body.bx-m .bx-lede { margin-bottom: 16px; font-size: 15.5px; max-width: none; }
body.bx-m .bx-stat { margin-bottom: 16px; padding: 10px 0; gap: 12px; }
body.bx-m .bx-stat strong { font-size: 42px; }
body.bx-m .bx-stat span { max-width: none; }
body.bx-m .bx-rows { margin-bottom: 16px; }
body.bx-m .bx-row { grid-template-columns: 64px 1fr; gap: 12px; padding: 8px 0; font-size: 15px; }
body.bx-m .bx-row .k { font-size: 12px; }
body.bx-m .bx-cols li { font-size: 15px; }
body.bx-m .bx-note, body.bx-m .bx-conf p { font-size: 14.5px; }

/* nav bar: back, play, next, all thumb-sized */
body.bx-m #nav {
  left: 0 !important; right: 0 !important; bottom: 0 !important; height: calc(var(--nav-h) + var(--safe-b)); box-sizing: border-box;
  padding: 0 10px var(--safe-b) !important; justify-content: space-between; gap: 8px;
  border: 0 !important; border-top: 1px solid var(--line) !important; border-radius: 0 !important; background: #0e1014 !important;
}
body.bx-m #nav button { width: 52px !important; height: 44px !important; border-radius: 10px !important; font-size: 20px !important; }
body.bx-m #nav button:hover { background: transparent !important; }
body.bx-m #nav button:active { background: #23262e !important; }
body.bx-m #nav #bx-play { width: auto !important; height: 36px !important; padding: 0 16px 0 13px; font-size: 12px !important; border-radius: 999px !important; }
body.bx-m #help { display: none !important; }

/* credit line sits on the nav bar */
body.bx-m #bx-credit, body.bx-m.bx-cover #bx-credit {
  width: 100% !important; height: var(--cred-h); bottom: calc(var(--nav-h) + var(--safe-b)) !important; padding: 0 20px;
  justify-content: center; border-right: 0; background: #0e1014; font-size: 11.5px !important; gap: 6px;
}
body.bx-m #bx-credit .kv img { width: 15px; height: 15px; }
body.bx-m #gl-badge { display: none !important; }

/* legend: compact, along the foot of the graph */
body.bx-m #bx-legend {
  left: 8px; right: 8px; top: calc(var(--sheet-top) - 8px); bottom: auto; transform: translateY(-100%);
  width: auto; max-width: none; gap: 5px 11px; padding: 6px 9px; font-size: 10.5px; border-radius: 6px;
}
body.bx-m #bx-legend i { width: 7px; height: 7px; }
body.bx-m #bx-legend i.dash { width: 14px; }
body.bx-m.bx-open #bx-legend { display: none; }

/* callouts and labels, sized for a small graph */
body.bx-m .bx-co { max-width: 150px; padding: 5px 8px 6px; font-size: 12px; line-height: 1.3; border-left-width: 2px; }
body.bx-m .bx-co em { font-size: 10px; }
body.bx-m .bx-lb { font-size: 11px; padding: 1px 4px; }
body.bx-m .bx-lb.hero { font-size: 12px; }

/* cover: graph on top, the question in the sheet */
body.bx-m #bx-cover {
  inset: var(--sheet-top) 0 var(--sheet-bot) 0; display: none; overflow-y: auto; pointer-events: auto; overscroll-behavior: contain;
  background: var(--panel); border-top: 1px solid var(--line); border-radius: 14px 14px 0 0; box-shadow: 0 -10px 30px rgba(0, 0, 0, .45);
}
body.bx-m.bx-cover #bx-cover { display: block; }
body.bx-m #bx-cover .in { margin: 0; padding: 24px 20px 22px; max-width: none; }
body.bx-m #bx-cover .eyebrow { margin-bottom: 12px; font-size: 11px; }
body.bx-m #bx-cover h1 { margin-bottom: 14px; font-size: 29px; line-height: 1.08; }
body.bx-m #bx-cover p { margin-bottom: 14px; font-size: 15.5px; }
body.bx-m #bx-cover .ans { display: flex; font-size: 15px; padding: 11px 13px; }
body.bx-m #bx-cover .meta { margin-top: 18px; font-size: 11px; line-height: 1.65; }

/* ---------- mobile: phones held sideways (body.bx-l) ---------- */
body.bx-l { --top-h: 40px; --panel-w: clamp(280px, 44vw, 420px); --foot-h: 30px; }
body.bx-l #bx-top { gap: 14px; padding: 0 14px; }
body.bx-l #bx-brand { display: none; }
body.bx-l .bx-ch { padding-top: 9px; font-size: 11px; }
body.bx-l .bx-ch .bx-bar { margin-bottom: 5px; }
body.bx-l #bx-play { height: 26px; }
body.bx-l #bx-play span { display: none; }
body.bx-l #bx-panel { padding: 14px 18px 14px max(18px, env(safe-area-inset-left)); }
body.bx-l .bx-kicker { margin-bottom: 8px; font-size: 10.5px; }
body.bx-l #bx-panel h1 { margin-bottom: 8px; font-size: 20px; }
body.bx-l .bx-lede { margin-bottom: 10px; font-size: 14px; }
body.bx-l .bx-stat { margin-bottom: 10px; padding: 6px 0; }
body.bx-l .bx-stat strong { font-size: 32px; }
body.bx-l .bx-rows { margin-bottom: 10px; }
body.bx-l .bx-row { grid-template-columns: 58px 1fr; gap: 10px; padding: 5px 0; font-size: 13.5px; }
body.bx-l .bx-row .k { font-size: 11.5px; }
body.bx-l .bx-note, body.bx-l .bx-conf p, body.bx-l .bx-cols li { font-size: 13px; }
body.bx-l #bx-credit { padding: 0 18px; font-size: 11px !important; gap: 5px; }
body.bx-l #bx-credit .kv img { width: 14px; height: 14px; }
body.bx-l #bx-legend { bottom: 10px; left: calc(var(--panel-w) + 10px); max-width: calc(100vw - var(--panel-w) - 150px); gap: 5px 10px; padding: 6px 8px; font-size: 10.5px; }
body.bx-l #nav { right: max(12px, env(safe-area-inset-right)) !important; bottom: 10px !important; }
body.bx-l #nav button { width: 40px !important; height: 40px !important; }
body.bx-l #help, body.bx-l #gl-badge { display: none !important; }
body.bx-l .bx-co { max-width: 170px; padding: 5px 8px 6px; font-size: 12px; }
body.bx-l .bx-co em { font-size: 10px; }
body.bx-l .bx-lb { font-size: 11px; }
body.bx-l #bx-cover { inset: var(--top-h) 0 var(--foot-h) 0; pointer-events: auto; overflow-y: auto; }
body.bx-l #bx-cover .in { margin: auto 0 auto 5vw; padding: 18px 0 44px; max-width: 34rem; }
body.bx-l #bx-cover .eyebrow { margin-bottom: 10px; }
body.bx-l #bx-cover h1 { margin-bottom: 12px; font-size: 30px; }
body.bx-l #bx-cover p { margin-bottom: 10px; font-size: 14.5px; }
body.bx-l #bx-cover .ans { font-size: 14px; padding: 9px 12px; }
body.bx-l #bx-cover .meta { margin-top: 14px; font-size: 10.5px; line-height: 1.6; }
"""
rep("#bx-credit .kv img { width: 18px; height: 18px; display: block; margin-left: 1px; }\n</style>",
    "#bx-credit .kv img { width: 18px; height: 18px; display: block; margin-left: 1px; }\n" + CSS + "</style>")

# 3. JS: no type-shrinking on phones; the sheet scrolls instead
rep('      panel.classList.remove("t1", "t2", "t3");\n      for (const t of ["t1", "t2", "t3"]) {',
    '      panel.classList.remove("t1", "t2", "t3");\n      if (!MOB.portrait) for (const t of ["t1", "t2", "t3"]) {')

# 4. callouts: shorter leaders on phones, and keep cards clear of the legend
rep("      const len = 30;", "      const len = MOB.portrait ? 16 : MOB.landscape ? 22 : 30;")
rep("      topY = Math.max(r.top + 8, Math.min(topY, r.bottom - h - 8));",
    "      topY = Math.max(r.top + 8, Math.min(topY, r.bottom - legH - h - 8));")
rep("    const V = cam.position.constructor, r = cv.getBoundingClientRect();",
    "    const V = cam.position.constructor, r = cv.getBoundingClientRect();\n"
    "    const legH = MOB.portrait && legend.offsetHeight ? legend.offsetHeight + 8 : 0;")

rep('      L.el.style.visibility = n.hidden || n.cx < r.left || n.cx > r.right || n.cy < r.top || n.cy > r.bottom ? "hidden" : "";\n    });',
    '      L.el.style.visibility = n.hidden || n.cx < r.left || n.cx > r.right || n.cy < r.top || n.cy > r.bottom ? "hidden" : "";\n      L.box = [left, topY, left + L.w, topY + L.h];\n    });\n    // on phones, a label that collides with a more important one steps aside\n    if (MOB.portrait || MOB.landscape) {\n      const kept = [];\n      [...labels.entries()].filter(([, L]) => L.on && L.box && L.el.style.visibility !== "hidden")\n        .sort((a, b) => (LPRI[b[0]] || 0) - (LPRI[a[0]] || 0))\n        .forEach(([, L]) => {\n          const [l, t, rr, bb] = L.box;\n          if (kept.some((q) => l < q[2] + 2 && rr > q[0] - 2 && t < q[3] + 1 && bb > q[1] - 1)) L.el.style.visibility = "hidden";\n          else kept.push(L.box);\n        });\n    }')

rep("      callouts.push({ nid, dir, card, line, dot, at: 0 });",
    "      callouts.push({ nid, dir: (MOB.portrait && (CALL_M[id] || {})[nid]) || dir, card, line, dot, at: 0 });")

# 5. camera: a bit more room around the nodes on a small graph
rep("try { api.camera.flyToNodes(ids, { duration: still ? 0 : 700, scale: FRAME[step.id] || 1.5 }); } catch (e) {}",
    "try { fly(ids, step.id, still ? 0 : 700); } catch (e) {}")

# callouts: on phones, nudge a card off any card already shown
rep("""    const now = performance.now();
    for (const c of callouts) {""", """    const now = performance.now(), placed = [];
    for (const c of callouts) {""")
rep("""      topY = Math.max(r.top + 8, Math.min(topY, r.bottom - legH - h - 8));
""", """      topY = Math.max(r.top + 8, Math.min(topY, r.bottom - legH - h - 8));
      if (MOB.portrait || MOB.landscape) {
        for (const q of placed) {
          if (left < q.r + 3 && left + w > q.l - 3 && topY < q.b + 3 && topY + h > q.t - 3) {
            const down = q.b + 5, up = q.t - h - 5, okD = down + h <= r.bottom - legH - 8, okU = up >= r.top + 8;
            topY = okD && (!okU || Math.abs(down - topY) <= Math.abs(up - topY)) ? down : okU ? up : topY;
          }
        }
        placed.push({ l: left, r: left + w, t: topY, b: topY + h });
      }
""")

# 6. the mobile controller, defined before anything else in the overlay uses it
MOB_JS = r"""
  /* ---------- mobile: layout mode, bottom sheet, swipe between steps ---------- */
  const MOB = { portrait: false, landscape: false };
  const mqP = matchMedia("(max-width: 820px) and (orientation: portrait), (max-width: 560px)");
  const mqL = matchMedia("(max-height: 520px) and (orientation: landscape)");
  let renderedId = null;
  // callout sides that change on an upright phone, where wide steps leave room above and below
  const CALL_M = { overview: { theft: "n" } };
  // label priority when space runs out on a phone: the story's main nodes win
  const LPRI = { mac: 9, theft: 9, wallets: 8, engA: 7, engB: 7, dprk: 7, aitool: 6, okta: 6, kibana: 6, ad: 5, stealer: 5, arhont: 5, buyer: 5, aws: 4, google: 4, git: 4, kmail: 4 };
"""
rep('  const range = (p, n) => Array.from({ length: n }, (_, i) => p + i);',
    '  const range = (p, n) => Array.from({ length: n }, (_, i) => p + i);' + MOB_JS)

MOB_WIRE = r"""
  /* ---------- mobile wiring ---------- */
  const grab = el("button", { id: "bx-grab", type: "button", title: "Show more" });
  grab.setAttribute("aria-label", "Expand or collapse the text");
  document.body.appendChild(grab);
  const navEl = document.getElementById("nav");
  const setOpen = (v) => { document.body.classList.toggle("bx-open", v); grab.title = v ? "Show the graph" : "Show more"; };
  grab.onclick = () => { setOpen(!document.body.classList.contains("bx-open")); if (playing) setPlaying(false); };
  // drag the handle: up opens the sheet, down closes it
  let gy = null;
  grab.addEventListener("touchstart", (e) => { gy = e.touches[0].clientY; }, { passive: true });
  grab.addEventListener("touchend", (e) => {
    if (gy == null) return;
    const dy = e.changedTouches[0].clientY - gy; gy = null;
    if (Math.abs(dy) > 24) { e.preventDefault(); setOpen(dy < 0); if (playing) setPlaying(false); }
  });
  // swipe sideways on the copy to change step (the Next button's card-first rule still applies)
  let sx = null, sy = null;
  const onStart = (e) => { if (e.touches.length === 1) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; } };
  const onEnd = (e) => {
    if (sx == null || !MOB.portrait) return;
    const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy; sx = null;
    if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.6) document.getElementById(dx < 0 ? "next" : "prev").click();
  };
  for (const t of [panel, cover]) { t.addEventListener("touchstart", onStart, { passive: true }); t.addEventListener("touchend", onEnd, { passive: true }); }
  // reading on a phone means scrolling: a scroll the reader makes pauses auto-play
  let ownScroll = false;
  panel.addEventListener("touchmove", () => { if (playing && panel.scrollHeight > panel.clientHeight + 4) { ownScroll = true; } }, { passive: true });
  panel.addEventListener("scroll", () => { if (ownScroll && playing) setPlaying(false); ownScroll = false; }, { passive: true });

  function applyMode() {
    const p = mqP.matches, l = !p && mqL.matches, was = MOB.portrait + "," + MOB.landscape;
    MOB.portrait = p; MOB.landscape = l;
    document.body.classList.toggle("bx-m", p);
    document.body.classList.toggle("bx-l", l);
    if (!p) { setOpen(false); setPhase("read"); }
    // on phones the play button lives in the nav bar, between back and next
    if (p && navEl && play.parentNode !== navEl) navEl.insertBefore(play, document.getElementById("next"));
    if (!p && play.parentNode !== top) top.insertBefore(play, count);
    return was !== p + "," + l;
  }
  let reframeT = 0;
  function reframe() {   // the graph area changed size: fit the current step again
    clearTimeout(reframeT);
    reframeT = setTimeout(() => {
      const api = window.glApi, step = deck.steps[last];
      if (!api || !step) return;
      const ids = (step.camera || {}).fitNodes || (step.id === "cover" ? [...NODES.keys()] : null);
      try { if (ids) fly(ids, step.id, 0); } catch (e) {}
      if (last >= 0 && step.id !== "cover") { const keep = panel.scrollTop; render(last); panel.scrollTop = keep; }
    }, 180);
  }
  /* fit the camera; on phones, check the result and pull back if nodes or their labels spill off the graph */
  function fly(ids, stepId, duration) {
    const api = window.glApi, base = FRAME[stepId] || 1.5;
    try { api.renderer.setNodeSizeScale(MOB.portrait ? 0.66 : MOB.landscape ? 0.8 : 1); } catch (e) {}
    if (!MOB.portrait && !MOB.landscape) { api.camera.flyToNodes(ids, { duration, scale: base }); return; }
    // work out the final framing first, by trying camera spots within this one task (nothing is drawn in between),
    // then make a single smooth move to it
    const cam = api.camera, gc = cam.interaction.graphControl, from = gc.getFullPosition();
    let scale = base, tgt = null;
    try {
      for (let i = 0; i < 7; i++) {
        const b = cam.computeBBox(ids, scale);
        if (!b) break;
        tgt = gc.computeFlyToTarget(b.center, b.offset);
        gc.moveSceneTo(tgt);
        const k = overflow(ids);
        if (k <= 1 && (!MOB.portrait || k >= 0.82)) break;
        scale *= k > 1 ? k * 1.03 : k / 0.92;
      }
    } catch (e) { tgt = null; }
    try { gc.moveSceneTo(from); } catch (e) {}
    if (tgt) cam.animateToTarget(gc, tgt, { duration }); else cam.flyToNodes(ids, { duration, scale: base });
  }
  function overflow(ids) {   // >1 when the nodes (with their labels) need more room than the graph area has
    const api = window.glApi;
    try {
      const gc = api.camera.interaction.graphControl, cam = gc.getCamera(), obj = gc.object, cv = gc.getCanvas(), st = api.store;
      const P = st._positionProvider.getPositions(), V = cam.position.constructor, r = cv.getBoundingClientRect();
      obj.updateMatrixWorld();
      const scr = (x, y, z) => { const v = new V(x, y, z).applyMatrix4(obj.matrixWorld).project(cam); return [r.left + (v.x + 1) / 2 * r.width, r.top + (1 - v.y) / 2 * r.height]; };
      const mx = r.left + r.width / 2, my = r.top + r.height / 2;
      const legH = MOB.portrait && legend.offsetHeight ? legend.offsetHeight + 8 : 0;
      let hx = 0, hy = 0;
      for (const nid of ids) {
        const k = st._index.getNodeIndex(nid);
        if (k === undefined || st._nodeState.hidden[k]) continue;
        const hp = home && home.get(nid), x = hp ? hp.x : P[k * 3], y = hp ? hp.y : P[k * 3 + 1], z = hp ? hp.z : P[k * 3 + 2];
        const [cx, cy] = scr(x, y, z);
        const rad = Math.abs(scr(x + st._nodeState.effectiveSizes[k] * 0.0215, y, z)[0] - cx);
        let l = cx - rad, rt = cx + rad, t = cy - rad, b = cy + rad;
        const L = labels.get(nid);
        if (L && L.on && !L.w) { L.w = L.el.offsetWidth; L.h = L.el.offsetHeight; }
        if (L && L.on && L.w) {
          const [dx, dy] = DIRS[L.dir];
          if (dx > 0.1) rt = Math.max(rt, cx + rad + 8 + L.w); else if (dx < -0.1) l = Math.min(l, cx - rad - 8 - L.w);
          else { l = Math.min(l, cx - L.w / 2); rt = Math.max(rt, cx + L.w / 2); }
          if (dy > 0.1) b = Math.max(b, cy + rad + 5 + L.h); else if (dy < -0.1) t = Math.min(t, cy - rad - 5 - L.h);
        }
        hx = Math.max(hx, mx - l, rt - mx); hy = Math.max(hy, my - t, b - my);
      }
      return Math.max(hx / (r.width / 2 - 12), hy / (r.height / 2 - legH / 2 - 10));
    } catch (e) { return 1; }
  }
  applyMode();
  mqP.addEventListener("change", () => { applyMode(); reframe(); });
  mqL.addEventListener("change", () => { applyMode(); reframe(); });
  let lastW = innerWidth, lastH = innerHeight;
  addEventListener("resize", () => {
    // ignore the address bar sliding in and out; refit on real size changes
    if (Math.abs(innerWidth - lastW) > 40 || Math.abs(innerHeight - lastH) > 120) { lastW = innerWidth; lastH = innerHeight; reframe(); }
  });
"""
# insert after the auto-play block (needs play, playing, setPlaying, top, count) and before step tracking
rep("  setPlaying(true);\n\n  /* ---------- step tracking ---------- */",
    "  setPlaying(true);\n" + MOB_WIRE + "\n  /* ---------- step tracking ---------- */")

# 7. a new step closes the sheet and starts at the top
rep("      panel.innerHTML = `<div class=\"bx-in\">${h}</div>`;",
    "      panel.innerHTML = `<div class=\"bx-in\">${h}</div>`;\n      if (MOB.portrait && fresh) setOpen(false);")
rep('    document.body.classList.toggle("bx-cover", id === "cover");',
    '    document.body.classList.toggle("bx-cover", id === "cover");\n    const fresh = renderedId !== id; renderedId = id;\n    if (id === "cover" && fresh) { cover.scrollTop = 0; setOpen(false); }')


# ---------- v2: graph first, then text; smaller nodes; cards that keep off the nodes ----------
CSS2 = r"""
/* v2: each step opens on the graph; the sheet peeks with the title, then rises once the cards are done */
body.bx-m { --peek-h: 104px; --peek-top: calc(100dvh - var(--sheet-bot) - var(--peek-h)); }
body.bx-m.ph-graph #stage { height: calc(var(--peek-top) - var(--top-h) + 12px) !important; }
body.bx-m.ph-graph #bx-panel {
  top: var(--peek-top); overflow: hidden; cursor: pointer;
  -webkit-mask-image: linear-gradient(#000 52%, transparent 97%); mask-image: linear-gradient(#000 52%, transparent 97%);
  transition: top .45s cubic-bezier(.2, .7, .2, 1);
}
body.bx-m #bx-panel { transition: top .45s cubic-bezier(.2, .7, .2, 1); }
body.bx-m.ph-graph #bx-grab { top: var(--peek-top); transition: top .45s cubic-bezier(.2, .7, .2, 1); }
body.bx-m.ph-graph #bx-legend { display: none; }
body.bx-m #bx-legend { animation: bx-fade .5s .25s ease-out both; }
@keyframes bx-fade { from { opacity: 0; } to { opacity: 1; } }
body.bx-m .bx-co { transition: none !important; }
"""
rep("body.bx-l { --top-h: 40px;", CSS2 + "body.bx-l { --top-h: 40px;")

rep("""  let renderedId = null;
""", """  let renderedId = null;
  let phase = "read";   // upright phones: "graph" while nodes and cards come in, then "read"
""")

# phase on step change
rep("""    const fresh = renderedId !== id; renderedId = id;""",
    """    const fresh = renderedId !== id; renderedId = id;
    if (fresh) setPhase(id === "cover" ? "read" : "graph");""")

# timing: on phones the reader watches first, then reads
rep("    dwell = callouts.length ? Math.max(base, due(callouts.length - 1) + 3) : base;",
    "    dwell = MOB.portrait ? graphDone() + base : callouts.length ? Math.max(base, due(callouts.length - 1) + 3) : base;")
rep("""    callouts.forEach((c, k) => { if (!c.at && elapsed >= due(k)) c.at = now; });
""", """    callouts.forEach((c, k) => { if (!c.at && elapsed >= due(k)) c.at = now; });
    if (MOB.portrait && phase === "graph" && at >= 0 && IDS[at] !== "cover" && elapsed >= graphDone()) setPhase("read");
""")
rep("""    const k = callouts.findIndex((c) => !c.at);
    if (k < 0) return false;""", """    const k = callouts.findIndex((c) => !c.at);
    if (k < 0) {
      if (MOB.portrait && phase === "graph") { elapsed = Math.max(elapsed, graphDone()); setPhase("read"); return true; }
      return false;
    }""")

# cards on phones: placed by their own routine
rep("    const now = performance.now(), placed = [];",
    """    const now = performance.now(), placed = [];
    const shownCards = callouts.filter((c) => c.at), latest = shownCards[shownCards.length - 1];
    const circ = MOB.portrait && latest ? [...labels.entries()].filter(([, L]) => L.on).map(([nid]) => node(nid)).filter((q) => q && !q.hidden) : null;""")
rep("""      const n = node(c.nid); if (!n) continue;
      const cx = n.cx, cy = n.cy, L = labels.get(c.nid);""",
    """      const n = node(c.nid); if (!n) continue;
      if (MOB.portrait) { placeMobile(c, n, e, r, circ, c === latest && phase === "graph"); continue; }
      const cx = n.cx, cy = n.cy, L = labels.get(c.nid);""")

# sheet controls know about the peek
rep("""  grab.onclick = () => { setOpen(!document.body.classList.contains("bx-open")); if (playing) setPlaying(false); };""",
    """  grab.onclick = () => {
    if (phase === "graph") { toRead(); return; }
    setOpen(!document.body.classList.contains("bx-open")); if (playing) setPlaying(false);
  };
  panel.addEventListener("click", () => { if (MOB.portrait && phase === "graph") toRead(); });
  function toRead() { elapsed = Math.max(elapsed, graphDone()); revealDue(); setPhase("read"); }
  function graphDone() { return callouts.length ? due(callouts.length - 1) + 2.4 : 1.9; }
  function setPhase(p) {
    if (!MOB.portrait) p = "read";
    if (phase === p) return;
    phase = p;
    document.body.classList.toggle("ph-graph", p === "graph");
    if (p === "graph") setOpen(false);
    else setTimeout(refit, 40);   // the graph area just got shorter: fit the step into what is left
  }
  function refit() {
    const step = deck.steps[last];
    if (!window.glApi || !step) return;
    const ids = (step.camera || {}).fitNodes || (step.id === "cover" ? [...NODES.keys()] : null);
    try { if (ids) fly(ids, step.id, still ? 0 : 450); } catch (e) {}
  }
  /* phone cards: try spots around the node, keep the one that covers no node and no label */
  function placeMobile(c, n, e, r, circ, show) {
    const vis = (v) => { c.card.style.visibility = c.line.style.visibility = c.dot.style.visibility = v ? "" : "hidden"; };
    if (!show || n.cx < r.left || n.cx > r.right || n.cy < r.top || n.cy > r.bottom) { vis(false); c.pick = null; return; }
    const w = c.card.offsetWidth, h = c.card.offsetHeight, pad = 8;
    const L0 = r.left + pad, R0 = r.right - pad, T0 = r.top + pad, B0 = r.bottom - pad;
    const boxes = [];
    labels.forEach((L) => { if (L.on && L.box && L.el.style.visibility !== "hidden") boxes.push(L.box); });
    const order = [c.dir].concat(Object.keys(DIRS).filter((d) => d !== c.dir));
    const at = (d, dist) => {
      const [dx, dy] = DIRS[d], ax = n.cx + dx * (n.rad + dist), ay = n.cy + dy * (n.rad + dist);
      const l = dx > 0.1 ? ax : dx < -0.1 ? ax - w : ax - w / 2, t = dy > 0.1 ? ay : dy < -0.1 ? ay - h : ay - h / 2;
      const cl = Math.max(L0, Math.min(l, R0 - w)), ct = Math.max(T0, Math.min(t, B0 - h));
      return [cl, ct, Math.hypot(cl - l, ct - t)];
    };
    const cost = (d, dist) => {
      const [l, t, moved] = at(d, dist);
      let s = dist * 0.6 + order.indexOf(d) * 6 + moved * 1.5;
      for (const q of circ || []) {
        const px = Math.max(l - 5, Math.min(q.cx, l + w + 5)), py = Math.max(t - 5, Math.min(q.cy, t + h + 5));
        const gap = Math.hypot(px - q.cx, py - q.cy) - q.rad;
        if (gap < 3) s += 1000 + (3 - gap) * 20;
      }
      for (const b of boxes) {
        const ox = Math.min(l + w, b[2]) - Math.max(l, b[0]), oy = Math.min(t + h, b[3]) - Math.max(t, b[1]);
        if (ox > 0 && oy > 0) s += 60 + ox * oy * 0.05;
      }
      return [s, l, t];
    };
    let best = null;
    for (const d of order) for (const dist of [14, 32, 56, 84, 120]) {
      const [s, l, t] = cost(d, dist);
      if (!best || s < best.s) best = { s, l, t, d, dist };
    }
    if (c.pick) { const [s, l, t] = cost(c.pick.d, c.pick.dist); if (s <= best.s + 30) best = { s, l, t, d: c.pick.d, dist: c.pick.dist }; }
    c.pick = best;
    const { l, t } = best;
    const fx = n.cx - w / 2 + (l - (n.cx - w / 2)) * e, fy = n.cy - h / 2 + (t - (n.cy - h / 2)) * e;
    c.card.style.transform = `translate(${Math.round(fx)}px, ${Math.round(fy)}px) scale(${(0.25 + 0.75 * e).toFixed(3)})`;
    c.card.style.opacity = Math.min(1, e * 1.6).toFixed(3);
    c.card.classList.remove("old");
    // leader: from the node's rim to the nearest point of the card
    const px = Math.max(l, Math.min(n.cx, l + w)), py = Math.max(t, Math.min(n.cy, t + h));
    const vx = px - n.cx, vy = py - n.cy, len = Math.hypot(vx, vy) || 1;
    const sx = n.cx + vx / len * n.rad, sy = n.cy + vy / len * n.rad;
    c.line.setAttribute("x1", sx); c.line.setAttribute("y1", sy);
    c.line.setAttribute("x2", sx + (px - sx) * e); c.line.setAttribute("y2", sy + (py - sy) * e);
    c.dot.setAttribute("cx", sx); c.dot.setAttribute("cy", sy);
    c.line.style.opacity = c.dot.style.opacity = 0.85 * Math.min(1, e * 2);
    vis(true);
  }""")

open(path, "w", encoding="utf-8").write(s)
print("patched", path)
