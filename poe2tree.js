/* PoE 2 passive tree viewer (official GGG export, compacted by tools-poe2/make_tree.py).
   Markup: <div class="p2tree" data-plan="<slug>"></div>. Loads /data/poe2-tree.json + /data/poe2-plan-<slug>.json.
   Shows the allocated path per act checkpoint: earlier acts in blue, nodes new in the chosen act in gold.
   Links with data-tree-cp="act-N" anywhere on the page switch the checkpoint. No dependencies. */
(() => {
  "use strict";
  const hosts = [...document.querySelectorAll(".p2tree[data-plan]")];
  if (!hosts.length) return;
  const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const getJSON = (u) => fetch(u).then((r) => { if (!r.ok) throw new Error(u + " " + r.status); return r.json(); });
  const R = { s: 26, n: 46, k: 70, j: 40, c: 90 };
  const COL = {
    edge: "rgba(120, 110, 95, 0.35)", node: "rgba(140, 130, 112, 0.55)",
    old: "#6fb4d6", oldEdge: "rgba(111, 180, 214, 0.85)", fresh: "#f0c05a", freshEdge: "rgba(240, 192, 90, 0.95)",
    target: "#ffe39a", text: "#f3ead8",
  };

  class View {
    constructor(host, tree, plan) {
      this.host = host; this.plan = plan;
      this.nodes = tree.nodes; this.by = new Map(this.nodes.map((n) => [n.i, n]));
      this.edges = [];
      for (const n of this.nodes) for (const o of n.o) { const m = this.by.get(o); if (m) this.edges.push([n, m]); }
      host.innerHTML = `
        <div class="p2t-bar">
          <span class="p2t-label">Show tree at</span>
          ${plan.checkpoints.map((c) => `<button type="button" class="btn p2t-cp" data-cp="${esc(c.id)}">${esc(c.label.replace("End of ", ""))}</button>`).join("")}
          <span class="p2t-sep"></span>
          <button type="button" class="btn p2t-fit">Fit</button>
        </div>
        <div class="p2t-stage"><canvas></canvas><div class="p2t-tip" hidden></div></div>
        <p class="p2t-status"></p>
        <p class="p2t-legend"><span class="sw sw-old"></span>taken in earlier acts <span class="sw sw-new"></span>new this act <span class="sw sw-tgt"></span>goal notables · drag to move, wheel or pinch to zoom, hover or tap a node for details</p>`;
      this.cv = host.querySelector("canvas"); this.ctx = this.cv.getContext("2d");
      this.tip = host.querySelector(".p2t-tip"); this.status = host.querySelector(".p2t-status");
      this.s = 0.03; this.tx = 0; this.ty = 0; this.ptrs = new Map(); this.hover = null;
      host.querySelectorAll(".p2t-cp").forEach((b) => b.addEventListener("click", () => this.set(b.dataset.cp)));
      host.querySelector(".p2t-fit").addEventListener("click", () => { this.fit(); this.draw(); });
      this.bind();
      new ResizeObserver(() => this.resize()).observe(host.querySelector(".p2t-stage"));
      this.resize();
    }
    set(id) {
      const i = Math.max(0, this.plan.checkpoints.findIndex((c) => c.id === id));
      const cp = this.plan.checkpoints[i], prev = this.plan.checkpoints[i - 1];
      this.cp = cp;
      this.alloc = new Set(cp.nodes);
      this.prevAlloc = new Set(prev ? prev.nodes : [this.plan.start]);
      this.targets = new Set(cp.targets);
      this.host.querySelectorAll(".p2t-cp").forEach((b) => b.classList.toggle("active", b.dataset.cp === cp.id));
      const fresh = cp.nodes.filter((n) => !this.prevAlloc.has(n));
      const goals = cp.targets.map((t) => this.by.get(t)?.n).filter(Boolean);
      this.status.innerHTML = `<strong>${esc(cp.label)}:</strong> ${cp.points} points allocated (${fresh.length} new this act)${cp.budget ? `, about ${cp.budget} available by then` : ""}. Goals: ${goals.map(esc).join(", ")}.`;
      this.fit(); this.draw();
    }
    resize() {
      const st = this.host.querySelector(".p2t-stage");
      const dpr = window.devicePixelRatio || 1;
      this.w = st.clientWidth; this.h = st.clientHeight;
      this.cv.width = Math.round(this.w * dpr); this.cv.height = Math.round(this.h * dpr);
      this.cv.style.width = this.w + "px"; this.cv.style.height = this.h + "px";
      this.dpr = dpr;
      if (this.alloc) { this.fit(); this.draw(); }
    }
    fit() {
      const ns = [...this.alloc].map((i) => this.by.get(i)).filter(Boolean);
      let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      for (const n of ns) { x0 = Math.min(x0, n.x); y0 = Math.min(y0, n.y); x1 = Math.max(x1, n.x); y1 = Math.max(y1, n.y); }
      const pad = 900;
      this.s = Math.min(this.w / (x1 - x0 + 2 * pad), this.h / (y1 - y0 + 2 * pad));
      this.tx = this.w / 2 - ((x0 + x1) / 2) * this.s; this.ty = this.h / 2 - ((y0 + y1) / 2) * this.s;
    }
    toWorld(px, py) { return [(px - this.tx) / this.s, (py - this.ty) / this.s]; }
    draw() {
      if (this.raf) return;
      this.raf = requestAnimationFrame(() => { this.raf = 0; this.paint(); });
    }
    paint() {
      const c = this.ctx, s = this.s, d = this.dpr;
      c.setTransform(d, 0, 0, d, 0, 0); c.clearRect(0, 0, this.w, this.h);
      c.setTransform(d * s, 0, 0, d * s, d * this.tx, d * this.ty);
      const [wx0, wy0] = this.toWorld(-50, -50), [wx1, wy1] = this.toWorld(this.w + 50, this.h + 50);
      const vis = (n) => n.x > wx0 && n.x < wx1 && n.y > wy0 && n.y < wy1;
      const line = (path, a, b) => { path.moveTo(a.x, a.y); path.lineTo(b.x, b.y); };
      const dim = new Path2D(), old = new Path2D(), fresh = new Path2D();
      for (const [a, b] of this.edges) {
        if (!vis(a) && !vis(b)) continue;
        const on = this.alloc.has(a.i) && this.alloc.has(b.i);
        if (!on) line(dim, a, b);
        else if (this.prevAlloc.has(a.i) && this.prevAlloc.has(b.i)) line(old, a, b);
        else line(fresh, a, b);
      }
      c.lineCap = "round";
      c.strokeStyle = COL.edge; c.lineWidth = Math.max(6, 1.2 / s); c.stroke(dim);
      c.strokeStyle = COL.oldEdge; c.lineWidth = Math.max(14, 3 / s); c.stroke(old);
      c.strokeStyle = COL.freshEdge; c.lineWidth = Math.max(16, 3.4 / s); c.stroke(fresh);
      for (const n of this.nodes) {
        if (!vis(n)) continue;
        const r = Math.max(R[n.k] || 26, (n.k === "s" ? 1.6 : 2.6) / s);
        const on = this.alloc.has(n.i), was = this.prevAlloc.has(n.i);
        c.beginPath(); c.arc(n.x, n.y, r, 0, Math.PI * 2);
        c.fillStyle = on ? (was ? COL.old : COL.fresh) : COL.node;
        c.fill();
        if (this.targets.has(n.i) || n === this.hover) { c.lineWidth = Math.max(10, 2 / s); c.strokeStyle = COL.target; c.stroke(); }
      }
      // Labels: goal notables always, other allocated notables when zoomed in enough.
      c.setTransform(d, 0, 0, d, 0, 0);
      c.font = "600 12px system-ui, sans-serif"; c.textAlign = "center"; c.textBaseline = "bottom";
      for (const n of this.nodes) {
        if (!vis(n)) continue;
        // Goal notables and the class start always; other notables on your path when zoomed in; everything else only when zoomed far in.
        const big = n.k === "n" || n.k === "k" || n.k === "c";
        const show = (big && this.targets.has(n.i)) || n.k === "c" || (big && this.alloc.has(n.i) && s > 0.035) || (n.k !== "s" && s > 0.16);
        if (!show || !n.n) continue;
        const px = n.x * s + this.tx, py = n.y * s + this.ty - Math.max(R[n.k] || 26, 2.6 / s) * s - 4;
        c.lineWidth = 3; c.strokeStyle = "rgba(10, 9, 8, 0.85)"; c.strokeText(n.n, px, py);
        c.fillStyle = this.targets.has(n.i) ? COL.target : COL.text; c.fillText(n.n, px, py);
      }
    }
    pick(px, py) {
      const [x, y] = this.toWorld(px, py);
      let best = null, bd = Infinity;
      for (const n of this.nodes) {
        const r = Math.max(R[n.k] || 26, 2.6 / this.s) + 12 / this.s;
        const dd = (n.x - x) ** 2 + (n.y - y) ** 2;
        if (dd < r * r && dd < bd) { bd = dd; best = n; }
      }
      return best;
    }
    showTip(n, px, py) {
      this.hover = n;
      if (!n) { this.tip.hidden = true; this.draw(); return; }
      const where = this.alloc.has(n.i) ? (this.prevAlloc.has(n.i) ? "Taken in an earlier act" : `New in ${this.cp.label.replace("End of ", "")}`) : "Not in the plan";
      const kind = { k: "Keystone", n: "Notable", j: "Jewel socket", c: "Class start", s: "" }[n.k];
      this.tip.innerHTML = `<strong>${esc(n.n || kind)}</strong>${kind && n.n ? ` <span class="p2t-kind">${kind}</span>` : ""}${(n.s || []).map((t) => `<div>${esc(t)}</div>`).join("")}<div class="p2t-where">${where}</div>`;
      this.tip.hidden = false;
      const tw = this.tip.offsetWidth, th = this.tip.offsetHeight;
      this.tip.style.left = Math.min(Math.max(8, px + 14), this.w - tw - 8) + "px";
      this.tip.style.top = (py + th + 20 > this.h ? Math.max(8, py - th - 14) : py + 14) + "px";
      this.draw();
    }
    bind() {
      const cv = this.cv;
      const rel = (e) => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
      const zoomAt = (px, py, f) => {
        const ns = Math.min(0.6, Math.max(0.012, this.s * f)); f = ns / this.s;
        this.tx = px - (px - this.tx) * f; this.ty = py - (py - this.ty) * f; this.s = ns; this.draw();
      };
      cv.addEventListener("wheel", (e) => { e.preventDefault(); const [x, y] = rel(e); zoomAt(x, y, Math.exp(-e.deltaY * 0.0015)); }, { passive: false });
      let moved = false, last = null, pinch = 0;
      cv.addEventListener("pointerdown", (e) => { cv.setPointerCapture(e.pointerId); this.ptrs.set(e.pointerId, rel(e)); moved = false; last = rel(e); });
      cv.addEventListener("pointermove", (e) => {
        const p = rel(e);
        if (this.ptrs.has(e.pointerId)) {
          const prev = this.ptrs.get(e.pointerId); this.ptrs.set(e.pointerId, p);
          if (this.ptrs.size === 2) {
            const [a, b] = [...this.ptrs.values()]; const dist = Math.hypot(a[0] - b[0], a[1] - b[1]);
            if (pinch) zoomAt((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, dist / pinch);
            pinch = dist; moved = true; return;
          }
          const dx = p[0] - prev[0], dy = p[1] - prev[1];
          if (Math.abs(p[0] - last[0]) + Math.abs(p[1] - last[1]) > 4) moved = true;
          this.tx += dx; this.ty += dy; this.tip.hidden = true; this.draw();
        } else if (e.pointerType === "mouse") {
          const n = this.pick(...p);
          if (n !== this.hover) this.showTip(n, ...p);
          cv.style.cursor = n ? "pointer" : "grab";
        }
      });
      const up = (e) => {
        const p = rel(e); this.ptrs.delete(e.pointerId); if (this.ptrs.size < 2) pinch = 0;
        if (!moved) this.showTip(this.pick(...p), ...p); // tap/click shows the tooltip (touch has no hover)
      };
      cv.addEventListener("pointerup", up);
      cv.addEventListener("pointercancel", (e) => { this.ptrs.delete(e.pointerId); pinch = 0; });
      cv.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse" && !this.ptrs.size) this.showTip(null); });
    }
  }

  const tree = getJSON("/data/poe2-tree.json");
  for (const host of hosts) {
    host.classList.add("loading");
    Promise.all([tree, getJSON(`/data/poe2-plan-${host.dataset.plan}.json`)]).then(([t, plan]) => {
      host.classList.remove("loading");
      const view = new View(host, t, plan);
      // Start on the act you're in (the "I'm in act" state from app.js), capped to the planned acts.
      const cur = document.querySelector(".act-block.is-current");
      const n = Math.min(Number(cur?.dataset.act || 1), plan.checkpoints.length);
      view.set(`act-${n}`);
      document.addEventListener("click", (e) => {
        const a = e.target.closest("[data-tree-cp]");
        if (a) view.set(a.getAttribute("data-tree-cp"));
      });
    }).catch((err) => { host.classList.remove("loading"); host.innerHTML = `<p class="note">The tree couldn’t load (${esc(err.message)}).</p>`; });
  }
})();
