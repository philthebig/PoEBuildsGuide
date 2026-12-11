// Static site generator: renders every builds/<slug>.json with the shared templates into dist/.
// Zero dependencies. Run: node build.mjs
import fs from "node:fs";
import path from "node:path";

const ROOT = path.dirname(new URL(import.meta.url).pathname);
const OUT = path.join(ROOT, "dist");
const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const common = JSON.parse(fs.readFileSync(path.join(ROOT, "common.json"), "utf8"));
const builds = fs.readdirSync(path.join(ROOT, "builds"))
  .filter((f) => f.endsWith(".json"))
  .map((f) => JSON.parse(fs.readFileSync(path.join(ROOT, "builds", f), "utf8")))
  .sort((a, b) => (a.order ?? 99) - (b.order ?? 99));
const featured = builds.find((b) => b.featured) || builds[0];
// PoE 2 area: a hub page (/poe2) plus one page per build module in poe2/builds/ (/poe2/<slug>).
const poe2Hub = (await import("./poe2/hub.mjs")).default;
const poe2Builds = (await Promise.all(fs.readdirSync(path.join(ROOT, "poe2", "builds"))
  .filter((f) => f.endsWith(".mjs"))
  .map(async (f) => ({ file: f, mod: (await import(`./poe2/builds/${f}`)).default }))))
  .map(({ file, mod }) => { if (`${mod.slug}.mjs` !== file) throw new Error(`poe2/builds/${file}: slug must match the file name`); return mod; })
  .sort((a, b) => (a.order ?? 99) - (b.order ?? 99));
const poe2Featured = poe2Builds.find((b) => b.featured) || poe2Builds[0];
const readJson = (p, dflt) => { try { return JSON.parse(fs.readFileSync(path.join(ROOT, p), "utf8")); } catch { return dflt; } };
const hl = readJson("highlight.json", {});
const viewerCfg = readJson("viewer.json", {});
const gemNames = (slug) => { const g = readJson(`data/${slug}-gems.json`, null); return g ? Object.keys(g) : []; };

// ---------- rendering-time highlighter (act readability + gem hover refs). Works on text nodes only, never touches tags/attributes/links.
const reEsc = (t) => t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const HL_ORDER = [["npc", "h-npc"], ["boss", "h-boss"], ["quest", "h-quest"], ["zone", "h-zone"], ["key", "h-key"], ["pts", "h-pt"], ["rew", "h-rew"]];
function makeMarker(slug, mode) {
  const map = new Map();
  if (mode === "act") for (const [k, cls] of HL_ORDER) for (const t of hl[k] || []) if (!map.has(t)) map.set(t, [cls, null]);
  for (const g of gemNames(slug)) if (g.length > 3) map.set(g, [mode === "act" ? "h-gem gem-ref" : "gem-ref", g]);
  const terms = [...map.keys()].sort((a, b) => b.length - a.length);
  if (!terms.length) return (h) => h;
  const re = new RegExp("(?<![\\p{L}\\p{N}_])(" + terms.map(reEsc).join("|") + ")(?![\\p{L}\\p{N}_])", "gu");
  return (html) => {
    if (!html || typeof html !== "string") return html;
    let skip = 0;
    return html.split(/(<[^>]*>)/).map((part) => {
      if (part.startsWith("<")) {
        const m = part.match(/^<(\/?)(a|code|button|script|style|kbd)\b/i);
        if (m) skip += m[1] ? -1 : 1;
        return part;
      }
      if (skip > 0 || !part) return part;
      return part.replace(re, (t) => {
        const [cls, gem] = map.get(t);
        return gem ? `<span class="${cls}" data-gem="${esc(gem.replace(/’/g, "'"))}">${t}</span>` : `<span class="${cls}">${t}</span>`;
      });
    }).join("");
  };
}
const normGem = (n) => String(n || "").replace(/’/g, "'").replace(/\s*\(.*?\)\s*$/, "").trim();

// ---------- validation (fail the deploy on broken data)
for (const b of builds) {
  for (const k of ["slug", "name", "class", "ascendancy", "status", "storageKey", "hero", "leveling"]) {
    if (!b[k]) throw new Error(`${b.slug || "?"}: missing ${k}`);
  }
  const ids = new Set();
  const walk = (o) => { if (Array.isArray(o)) o.forEach(walk); else if (o && typeof o === "object") { if (o.id && typeof o.id === "string" && o.text !== undefined) { if (ids.has(o.id)) throw new Error(`${b.slug}: duplicate step id ${o.id}`); ids.add(o.id); } Object.values(o).forEach(walk); } };
  walk(b.leveling.acts);
}

{
  const keys = new Set([poe2Hub.storageKey]);
  for (const p of poe2Builds) {
    for (const k of ["slug", "storageKey", "status", "hero", "stages", "before", "after", "callouts"]) if (!p[k]) throw new Error(`poe2/${p.slug || "?"}: missing ${k}`);
    if (keys.has(p.storageKey)) throw new Error(`poe2/${p.slug}: storageKey ${p.storageKey} is used twice`);
    keys.add(p.storageKey);
  }
  if (!poe2Builds.some((p) => p.slug === poe2Hub.legacyHashTarget)) throw new Error("poe2 hub: legacyHashTarget does not match a build");
}

// ---------- shared pieces
const gemLi = (g) => `<li class="gem ${g.color}${g.new ? " is-new" : ""}" data-gem="${esc(normGem(g.name))}"><span class="jewel" title="${{ r: "Red", g: "Green", b: "Blue", w: "White" }[g.color]} socket"></span><span class="name">${esc(g.name)}${g.new ? ' <span class="new">NEW</span>' : ""}</span></li>`;
let MK = (h) => h;
let CPV = {}; // checkpoint id -> {stage,label} for the build being rendered // act-mode marker for the build being rendered
const blocks = {
  route: (bl) => `<ol class="route">${bl.steps.map((s) => `<li><label><input type="checkbox" id="${esc(s.id)}"${s.optional ? " data-optional" : ""}><span class="n">${s.optional ? "•" : s.n}</span><span class="t">${MK(s.text)}</span></label></li>`).join("\n")}</ol>`,
  setup: (bl) => `<div class="link-setup"><p class="link-setup-kicker">Link setup · ${esc(bl.kicker)}</p><div class="link-groups">${bl.cards.map((c) => `<article class="link-card${c.unlinked ? " unlinked" : ""}"><header><span class="slot">${esc(c.slot)}</span><span class="nlink">${esc(c.nlink)}</span></header><ol class="socks">${c.gems.map(gemLi).join("")}</ol></article>`).join("")}</div>${bl.note ? `<p class="link-note">${MK(bl.note)}</p>` : ""}</div>`,
  checkpoint: (bl) => `<article class="cp-card" id="${esc(bl.id)}"><p class="cp-kicker">Gear checkpoint · ${esc(bl.label)}</p><h3>Good enough, buy, leave</h3>${bl.items.map(([k, v]) => `<p><strong>${k}:</strong> ${MK(v)}</p>`).join("")}<p class="cp-rule">${MK(bl.rule)}</p><ul class="checklist" data-group="${esc(bl.id)}">${bl.checks.map(([id, t]) => `<li><label><input type="checkbox" id="${esc(id)}"><span>${MK(t)}</span></label></li>`).join("")}</ul>${CPV[bl.id] ? `<details class="cp-viewer" data-pv-mini data-stage="${esc(CPV[bl.id].stage)}"><summary>Show example gear, gems and stats here <span class="cpv-src">(${esc(CPV[bl.id].label)})</span></summary><div class="pv-mini-body"></div></details>` : ""}</article>`,
  html: (bl) => bl.html,
};
const renderAct = (a, i) => `
<details class="act-block" id="act-${a.n}" data-act="${a.n}"${i === 0 ? " open" : ""}>
  <summary>Act ${a.n} — ${esc(a.title)} <span class="act-meta">${esc(a.meta)}</span></summary>
  <div class="act-body">
    ${a.intro ? `<p>${MK(a.intro)}</p>` : ""}
    ${a.blocks.map((bl) => { const f = blocks[bl.type]; if (!f) throw new Error("unknown block " + bl.type); return f(bl); }).join("\n")}
    <p class="act-done-row"><label><input type="checkbox" id="actdone-${a.n}"><span>Done with Act ${a.n} — collapse this act</span></label></p>
  </div>
</details>`;
let REF = (h) => h; // gem-mention marker for plain sections
const section = (s) => `<section class="section" id="${esc(s.id)}"><h2>${esc(s.title)}</h2>${REF(s.html)}</section>`;
const rain = `<div class="rain" aria-hidden="true">${[8, 16, 27, 39, 48, 61, 72, 81, 91].map((l, i) => `<span style="left:${l}%;animation-duration:${(3.6 + (i * 0.37) % 2).toFixed(1)}s;animation-delay:-${(i * 0.4).toFixed(1)}s"></span>`).join("")}</div>`;
const statusClass = (s) => (/archiv/i.test(s) ? "status-archived" : /main/i.test(s) ? "status-main" : "status-alt");
const head = (title, desc) => `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="dark">
  <title>${esc(title)}</title>
  <meta name="description" content="${esc(desc)}">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='15' fill='%231a1206' stroke='%23d4af37'/%3E%3Cpath d='M16 5c4 7 8 10 8 15a8 8 0 1 1-16 0c0-5 4-8 8-15z' fill='%23e8742f'/%3E%3C/svg%3E">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css">
</head>`;
const brand = (title) => `<a class="brand" href="/">
      <span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none"><path d="M12 3c3.2 5.6 6 8 6 12a6 6 0 1 1-12 0c0-4 2.8-6.4 6-12z" fill="#1a1206" opacity=".85"/><path d="M12 8c1.4 2.4 2.4 3.5 2.4 5.2a2.4 2.4 0 1 1-4.8 0C9.6 11.5 10.6 10.4 12 8z" fill="#f0d78c"/></svg></span>
      <span class="brand-text"><p class="brand-kicker">${esc(common.site.kicker)}</p><p class="brand-title">${esc(title)}</p></span>
    </a>`;
const switcher = (current) => `<label class="build-switch"><span class="sr-only">Switch build</span><select id="build-switch" aria-label="Switch build">
      <optgroup label="Path of Exile 1 · 3.30">
      <option value="/"${current ? "" : " selected"}>All builds</option>
      ${builds.map((b) => `<option value="/builds/${b.slug}"${current === b.slug ? " selected" : ""}>${esc(b.name)} — ${esc(b.status)}</option>`).join("")}
      </optgroup>
      <optgroup label="Path of Exile 2 · 1.0">
      <option value="/poe2"${current === "poe2" ? " selected" : ""}>PoE 2 launch plan (both characters)</option>
      ${poe2Builds.map((p) => `<option value="/poe2/${p.slug}"${current === `poe2:${p.slug}` ? " selected" : ""}>${esc(p.hero.title)} — ${esc(p.status)}</option>`).join("")}
      </optgroup>
    </select></label>`;
const playTools = `<button class="btn play-tool hide-sm" type="button" data-text-toggle aria-pressed="false" title="Bigger text for reading from across the desk">A+</button><button class="btn play-tool hide-sm" type="button" data-wake hidden aria-pressed="false" title="Stop this screen from going to sleep while the guide is open">Keep screen on</button>`;
const poe2Link = (active) => `<a class="btn poe2-link hide-sm${active ? " active" : ""}" href="/poe2">PoE 2 · 1.0</a>`;
const poe2Toc = (activeSlug) => `<li><a class="build-link${activeSlug === "hub" ? " active-build" : ""}" href="/poe2">Launch plan (both characters)</a></li>${poe2Builds.map((p) => `<li><a class="build-link${activeSlug === p.slug ? " active-build" : ""}" href="/poe2/${p.slug}">${esc(p.hero.title)} <span class="status-tag status-poe2">${esc(p.status)}</span></a></li>`).join("")}`;
const poe2Card = (p) => `<a class="build-card poe2-card${p.featured ? " featured" : ""}" href="/poe2/${p.slug}">
        <span class="status-tag status-poe2">${esc(p.status)}</span>
        <h2>${esc(p.hero.title)}</h2>
        <p class="build-class">${esc(p.listBlurb)} · patch ${esc(p.patch)}</p>
        <p>${esc(p.homeBlurb)}</p>
      </a>`;

// ---------- build page
const LEGEND = `<div class="hl-legend" aria-label="Color legend"><b>Legend</b>
  <span class="h-npc">NPC</span><span class="h-boss">Boss / bandit</span><span class="h-zone">Zone</span><span class="h-quest">Quest</span><span class="h-gem">Gem (hover for details)</span><span class="h-key">Waypoint / logout / lab</span><span class="h-pt">Points / books / bandit</span></div>`;
function buildPage(b) {
  const lv = b.leveling;
  const vc = viewerCfg[b.slug];
  const hasViewer = !!vc && fs.existsSync(path.join(ROOT, "data", `${b.slug}-pob.json`));
  MK = makeMarker(b.slug, "act"); REF = makeMarker(b.slug, "ref");
  CPV = {};
  if (hasViewer) for (const [cp, stage] of Object.entries(vc.checkpoints || {})) CPV[cp] = { stage, label: (vc.labels || {})[stage] || "PoB reference" };
  const before = [...(b.before || [])];
  if (common.launch) before.splice(Math.min(1, before.length), 0, common.launch);
  const fastItems = b.fastOverride
    ? b.fastOverride
    : [...common.fast, ...(b.fastExtra || [])].map(([id, t]) => `<li><label><input type="checkbox" id="${esc(id)}"><span>${t}</span></label></li>`).join("");
  const toc = [
    ...before.map((s) => [s.id, s.title]),
    ...(hasViewer ? [["viewer", "Gear, gems and passive tree (PoB)"]] : []),
    ["leveling", "Leveling the acts"],
    ["act-1", "Acts 1–10"],
    ["checkpoints", "Gear checkpoints (in the acts)"],
    ["fast", "Fast leveling"],
    ...(b.after || []).map((s) => [s.id, s.title]),
  ];
  const n = lv.acts.length;
  return `${head(`${b.name} — 3.30 guide`, b.summary || b.name)}
<body data-storage-key="${esc(b.storageKey)}" data-build="${esc(b.slug)}">
  <header class="site-header">
    <button class="btn menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="sidebar" aria-label="Open table of contents">☰</button>
    ${brand(`${b.name} · ${b.status}`)}
    <div class="header-actions">
      ${playTools}${poe2Link(false)}${switcher(b.slug)}
      <span class="progress-chip" id="progress-chip"><strong>0</strong> / 0 steps done</span>
      ${b.pob ? `<button class="btn btn-gold hide-sm" type="button" data-copy="${esc(b.pob)}">Copy PoB</button><a class="btn hide-sm" href="${esc(b.pob)}" target="_blank" rel="noopener">Open PoB</a>` : ""}
    </div>
  </header>
  <div class="overlay" id="overlay"></div>
  <div class="shell">
    <aside class="sidebar" id="sidebar">
      <h2>Contents</h2>
      <nav aria-label="On this page"><ul class="toc">${toc.map(([id, t]) => `<li><a href="#${esc(id)}">${esc(t)}</a></li>`).join("")}</ul></nav>
      <h2 class="toc-builds">Builds</h2>
      <ul class="toc">${builds.map((x) => `<li><a class="build-link${x.slug === b.slug ? " active-build" : ""}" href="/builds/${x.slug}">${esc(x.name)} <span class="status-tag ${statusClass(x.status)}">${esc(x.status)}</span></a></li>`).join("")}<li><a class="build-link" href="/">All builds</a></li></ul>
      <h2 class="toc-builds">Path of Exile 2</h2>
      <ul class="toc">${poe2Toc(null)}</ul>
    </aside>
    <main class="main" id="top">
      <section class="hero">${rain}<div class="hero-glow" aria-hidden="true"></div>
        <p class="eyebrow">${esc(b.hero.eyebrow)} <span class="status-tag ${statusClass(b.status)}">${esc(b.status)}</span></p>
        <h1>${esc(b.hero.title)}</h1>
        <p class="lede">${b.hero.lede}</p>
        <div class="meta-row">${(b.hero.pills || []).map((p) => `<span class="pill">${esc(p)}</span>`).join("")}</div>
      </section>
      ${(b.callouts || []).map((c) => `<div class="callout ${esc(c.kind || "warn")}"><p class="lead">${esc(c.title)}</p><p>${c.html}</p></div>`).join("\n")}
      ${before.map(section).join("\n")}
      ${hasViewer ? `<section class="section" id="viewer"><h2>Gear, gems and passive tree</h2>
        <p class="viewer-intro">${vc.intro || "Every stage of the PoB files this guide is built from: what the author wore, which gems were linked, and the passive tree. Hover (or tap) an item, a gem or a tree node for details."}</p>
        <div class="pv" data-pv data-cfg="${esc(JSON.stringify({ default: vc.default, order: vc.order }))}"><div class="pv-tabs"></div><p class="pv-meta">Loading viewer…</p><div class="pv-body"><noscript>The viewer needs JavaScript.</noscript></div></div>
        <p class="viewer-src">Data: gems from the 3.29 game export (RePoE-fork) with the 3.30 gem notes applied where the notes touch them; items rendered by Path of Building from the PoB files; passive tree from GGG’s <code>skilltree-export</code> (3.30.0 preview). Item and gem art: Grinding Gear Games, shown for personal reference.</p>
      </section>` : ""}
      <section class="section" id="leveling">
        <h2>Leveling the acts</h2>
        ${lv.introHtml}
        <div class="callout warn resist-note">${common.resist.html}</div>
        <div class="regex-box" id="vendor-regex"><h3>Vendor searches</h3><p class="note">${lv.regex.note}</p>
          ${lv.regex.rows.map(([l, s]) => `<div class="copy-row"><span>${esc(l)}</span><code>${esc(s)}</code><button class="btn" type="button" data-copy="${esc(s)}">Copy</button></div>`).join("\n")}
        </div>
        <p class="jump-mini">Jump: ${lv.acts.map((a) => `<a href="#act-${a.n}">${a.n}</a>`).join(" · ")} · ${lv.acts.flatMap((a) => a.blocks.filter((x) => x.type === "checkpoint")).map((c) => `<a href="#${c.id}">${esc(c.label)} gear</a>`).join(" · ")}</p>
        ${LEGEND}
        <div class="act-jump" role="navigation" aria-label="Jump to act"><span>I’m in Act</span>${lv.acts.map((a) => `<button type="button" data-goto-act="${a.n}">${a.n}</button>`).join("")}</div>
        ${lv.acts.map(renderAct).join("\n")}
      </section>
      <section class="section" id="fast">
        <h2>Fast leveling</h2>
        <p>General Path of Exile 1 campaign habits (shared across builds)${b.fastExtra && b.fastExtra.length ? ", followed by tips for this build" : ""}. Ticks save in this browser only.</p>
        <ul class="checklist" data-group="fast">${fastItems}</ul>
      </section>
      ${(b.after || []).map(section).join("\n")}
      <footer class="footer">Personal reference for GreySky. Progress is saved only in this browser, per build. Not affiliated with Grinding Gear Games. <a href="/">All builds</a></footer>
    </main>
  </div>
  <script src="/app.js"></script>
  <script src="/viewer.js" defer></script>
</body>
</html>`;
}

// ---------- home page
function homePage() {
  return `${head(common.site.title, "GreySky's personal Path of Exile 3.30 (Covens of Umbra) build guides.")}
<body class="home" data-featured="${esc(featured.slug)}">
  <script>
    // Old single-page links (e.g. /#act-3, /#checkpoints) land on the featured build.
    if (location.hash && location.hash.length > 1) location.replace("/builds/${featured.slug}" + location.hash);
  </script>
  <header class="site-header">
    ${brand("3.30 build guides")}
    <div class="header-actions">${poe2Link(false)}${switcher(null)}</div>
  </header>
  <main class="home-main">
    <section class="hero">${rain}<div class="hero-glow" aria-hidden="true"></div>
      <p class="eyebrow">Path of Exile 1 · Covens of Umbra (3.30)</p>
      <h1>${esc(common.site.title)}</h1>
      <p class="lede">Personal league-start guides. The featured build is the current pick; archived builds are kept for reference. Each build keeps its own checklist progress in this browser.</p>
      <p><a class="btn btn-gold" href="/builds/${featured.slug}">Open featured: ${esc(featured.name)}</a></p>
    </section>
    <div class="build-grid">
      ${builds.map((b) => `<a class="build-card${b.featured ? " featured" : ""}" href="/builds/${b.slug}">
        <span class="status-tag ${statusClass(b.status)}">${esc(b.status)}</span>
        <h2>${esc(b.name)}</h2>
        <p class="build-class">${esc(b.class)} → ${esc(b.ascendancy)}</p>
        <p>${esc(b.summary || "")}</p>
        ${b.statusNote ? `<p class="build-note">${esc(b.statusNote)}</p>` : ""}
        <p class="build-credit">Guide: ${esc(b.guideCredit || "")}</p>
      </a>`).join("\n")}
    </div>
    <section class="section poe2-home" id="poe2-home">
      <h2>Path of Exile 2 — 1.0 <span class="status-tag status-poe2">separate from PoE 1</span></h2>
      <p>A separate area for the PoE 2 full release (Fri Dec 11 2026, 2 PM Toronto): ${esc(poe2Featured.hero.title)} is the launch character, with a backup ready. <a href="/poe2">Open the launch plan</a>. Checklist progress is stored separately from the PoE 1 builds and per PoE 2 build.</p>
      <div class="build-grid poe2-grid">${poe2Builds.map(poe2Card).join("\n")}</div>
    </section>
    <section class="section">${common.launch ? `<h2>${esc(common.launch.title)}</h2>${common.launch.html}` : ""}</section>
    <footer class="footer">Personal reference for GreySky. Not affiliated with Grinding Gear Games.</footer>
  </main>
  <script src="/app.js"></script>
</body>
</html>`;
}


// ---------- PoE 2 page (separate area, own storage key, own content in poe2/)
const skLi = (g) => `<li class="gem sk sk-${esc(g.kind)}"><span class="jewel" title="${g.kind === "main" ? "Skill" : g.kind === "sup" ? "Support" : g.kind === "node" ? "Ascendancy node" : "Pending"}"></span><span class="name">${esc(g.name)}</span></li>`;
function poe2Page(p) {
  const word = p.stageWord || "Stage";
  const lab = (st) => st.label || String(st.n);
  const stageBlock = (st) => `
<details class="act-block" id="act-${st.n}" data-act="${st.n}" data-label="${esc(word)} ${esc(lab(st))}"${st.n === 1 ? " open" : ""}>
  <summary>${esc(word)} ${esc(lab(st))} — ${esc(st.title)} <span class="act-meta">${esc(st.meta)}</span></summary>
  <div class="act-body">
    <p>${st.intro}</p>
    <ol class="route">${st.steps.map(([id, text, opt], i) => `<li><label><input type="checkbox" id="${esc(id)}"${opt ? " data-optional" : ""}><span class="n">${opt ? "•" : i + 1}</span><span class="t">${text}</span></label></li>`).join("\n")}</ol>
    <div class="link-setup"><p class="link-setup-kicker">Skills and supports · ${esc(word.toLowerCase())} ${esc(lab(st))}</p><div class="link-groups">${st.setups.map((c) => `<article class="link-card unlinked"><header><span class="slot">${esc(c.slot)}</span><span class="nlink">${esc(c.nlink)}</span></header><ol class="socks">${c.gems.map(skLi).join("")}</ol></article>`).join("")}</div>${st.note ? `<p class="link-note">${st.note}</p>` : ""}</div>
    ${st.html || ""}
    ${p.treePlan && st.n <= (p.treeActs || 4) ? `<p class="tree-for-act"><a class="btn" href="#tree" data-tree-cp="act-${st.n}">Passive tree for ${esc(word.toLowerCase())} ${esc(lab(st))}</a></p>` : ""}
    <p class="act-done-row"><label><input type="checkbox" id="actdone-${st.n}"><span>Done with ${esc(word.toLowerCase())} ${esc(lab(st))} — collapse it</span></label></p>
  </div>
</details>`;
  const toc = [...p.before.map((s) => [s.id, s.title]), ["leveling", `Leveling by ${(p.stageWord || "Stage").toLowerCase()}`], ...(p.quickLinks || []).map(([id, t]) => [id, `↳ ${t}`]), ...p.after.map((s) => [s.id, s.title])];
  const ids = new Set();
  const chk = (h) => { for (const m of String(h).matchAll(/id="([^"]+)"/g)) { if (ids.has(m[1])) throw new Error("poe2: duplicate id " + m[1]); ids.add(m[1]); } };
  for (const s of [...p.before, ...p.after]) chk(s.html);
  for (const st of p.stages) if (st.html) chk(st.html);
  for (const st of p.stages) { st.steps.forEach(([id]) => chk(`id="${id}"`)); chk(`id="actdone-${st.n}"`); }
  return `${head(`${p.title} — launch plan`, p.hero.lede.replace(/<[^>]+>/g, ""))}
<body class="poe2" data-storage-key="${esc(p.storageKey)}" data-build="poe2-${esc(p.slug)}">
  <header class="site-header">
    <button class="btn menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="sidebar" aria-label="Open table of contents">☰</button>
    ${brand(`PoE 2 · 1.0 · ${p.status}`).replace(esc(common.site.kicker), "GreySky · Path of Exile 2")}
    <div class="header-actions">
      ${playTools}${poe2Link(true)}${switcher(`poe2:${p.slug}`)}
      <span class="progress-chip" id="progress-chip"><strong>0</strong> / 0 steps done</span>
    </div>
  </header>
  <div class="overlay" id="overlay"></div>
  <div class="shell">
    <aside class="sidebar" id="sidebar">
      <h2>Contents</h2>
      <nav aria-label="On this page"><ul class="toc">${toc.map(([id, t]) => `<li><a href="#${esc(id)}">${esc(t)}</a></li>`).join("")}</ul></nav>
      <h2 class="toc-builds">Path of Exile 2</h2>
      <ul class="toc">${poe2Toc(p.slug)}</ul>
      <h2 class="toc-builds">Path of Exile 1 · 3.30</h2>
      <ul class="toc">${builds.map((x) => `<li><a class="build-link" href="/builds/${x.slug}">${esc(x.name)} <span class="status-tag ${statusClass(x.status)}">${esc(x.status)}</span></a></li>`).join("")}<li><a class="build-link" href="/">All builds</a></li></ul>
    </aside>
    <main class="main" id="top">
      <section class="hero">${rain}<div class="hero-glow" aria-hidden="true"></div>
        <p class="eyebrow">${esc(p.hero.eyebrow)} <span class="status-tag status-poe2">PoE 2 only</span></p>
        <h1>${esc(p.hero.title)}</h1>
        <p class="lede">${p.hero.lede}</p>
        <div class="meta-row">${p.hero.pills.map((x) => `<span class="pill">${esc(x)}</span>`).join("")}</div>
        <p class="hero-actions">${p.planner ? `<a class="btn btn-gold" href="${esc(p.planner)}" target="_blank" rel="noopener">${esc(p.plannerLabel || "Open the 1.0 build planner")}</a>` : (p.planner === null ? `<span class="pill pill-pending" title="Fill the planner field in poe2/builds/${esc(p.slug)}.mjs once creators publish their 1.0 planner">Build planner link: pending (launch day)</span>` : "")}${(p.quickLinks || []).map(([id, t]) => `<a class="btn" href="#${esc(id)}">${esc(t)}</a>`).join("")}</p>
      </section>
      ${p.callouts.map((c) => `<div class="callout ${esc(c.kind)}"><p class="lead">${esc(c.title)}</p><p>${c.html}</p></div>`).join("\n")}
      ${p.before.map((s) => `<section class="section" id="${esc(s.id)}"><h2>${esc(s.title)}</h2>${s.html}</section>`).join("\n")}
      <section class="section" id="leveling">
        <h2>Leveling by ${esc(word.toLowerCase())}</h2>
        <p>${p.levelingIntro || "Tick steps as you go; progress saves in this browser only."}</p>
        <div class="act-jump" role="navigation" aria-label="Jump to ${esc(word.toLowerCase())}"><span>I’m in ${esc(word.toLowerCase())}</span>${p.stages.map((st) => `<button type="button" data-goto-act="${st.n}">${esc(lab(st))}</button>`).join("")}</div>
        ${p.stages.map(stageBlock).join("\n")}
        <p><button class="btn" type="button" id="reset-progress">Reset progress for this build</button></p>
      </section>
      ${p.after.map((s) => `<section class="section" id="${esc(s.id)}"><h2>${esc(s.title)}</h2>${s.html}</section>`).join("\n")}
      <footer class="footer">Personal reference for GreySky · Path of Exile 2 area, patch ${esc(p.patch)}, compiled ${esc(p.compiled || "")}. Progress is saved only in this browser. Not affiliated with Grinding Gear Games. <a href="/poe2">PoE 2 plan</a> · <a href="/">PoE 1 builds</a></footer>
    </main>
  </div>
  ${p.treePlan ? `<script src="/poe2tree.js" defer></script>` : ""}
  <script src="/app.js"></script>
</body>
</html>`;
}

// ---------- PoE 2 hub (/poe2): the plan, shared launch info, build cards, shortlist
function poe2HubPage(h) {
  const ids = new Set();
  for (const s of h.sections) for (const m of String(s.html).matchAll(/id="([^"]+)"/g)) { if (ids.has(m[1])) throw new Error("poe2 hub: duplicate id " + m[1]); ids.add(m[1]); }
  const toc = [["plan", "The plan"], ["builds", "Builds"], ...h.sections.map((s) => [s.id, s.title])];
  return `${head("PoE 2 1.0 — launch plan", h.hero.lede.replace(/<[^>]+>/g, ""))}
<body class="poe2" data-storage-key="${esc(h.storageKey)}" data-build="poe2-hub">
  <header class="site-header">
    <button class="btn menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="sidebar" aria-label="Open table of contents">☰</button>
    ${brand("PoE 2 · 1.0 · Launch plan").replace(esc(common.site.kicker), "GreySky · Path of Exile 2")}
    <div class="header-actions">${poe2Link(true)}${switcher("poe2")}</div>
  </header>
  <div class="overlay" id="overlay"></div>
  <div class="shell">
    <aside class="sidebar" id="sidebar">
      <h2>Contents</h2>
      <nav aria-label="On this page"><ul class="toc">${toc.map(([id, t]) => `<li><a href="#${esc(id)}">${esc(t)}</a></li>`).join("")}</ul></nav>
      <h2 class="toc-builds">Path of Exile 2</h2>
      <ul class="toc">${poe2Toc("hub")}</ul>
      <h2 class="toc-builds">Path of Exile 1 · 3.30</h2>
      <ul class="toc">${builds.map((x) => `<li><a class="build-link" href="/builds/${x.slug}">${esc(x.name)} <span class="status-tag ${statusClass(x.status)}">${esc(x.status)}</span></a></li>`).join("")}<li><a class="build-link" href="/">All builds</a></li></ul>
    </aside>
    <main class="main" id="top">
      <section class="hero">${rain}<div class="hero-glow" aria-hidden="true"></div>
        <p class="eyebrow">${esc(h.hero.eyebrow)} <span class="status-tag status-poe2">PoE 2 only</span></p>
        <h1>${esc(h.hero.title)}</h1>
        <p class="lede">${h.hero.lede}</p>
        <div class="meta-row">${h.hero.pills.map((x) => `<span class="pill">${esc(x)}</span>`).join("")}</div>
        <p><a class="btn btn-gold" href="/poe2/${poe2Featured.slug}">Open the launch build: ${esc(poe2Featured.hero.title)}</a></p>
      </section>
      <section class="section" id="plan"><h2>The plan</h2>
        <div class="rot"><ol class="rot-steps">${h.plan.map(([when, what, why], i) => `<li><span class="rot-n">${i + 1}</span><div><strong>${esc(when)} · ${esc(what)}</strong><br>${esc(why)}</div></li>`).join("")}</ol></div>
      </section>
      <section class="section" id="builds"><h2>Builds</h2>
        <div class="build-grid poe2-grid">${poe2Builds.map(poe2Card).join("\n")}</div>
      </section>
      ${h.sections.map((s) => `<section class="section" id="${esc(s.id)}"><h2>${esc(s.title)}</h2>${s.html}</section>`).join("\n")}
      <footer class="footer">Personal reference for GreySky · Path of Exile 2 area. Progress is saved only in this browser. Not affiliated with Grinding Gear Games. <a href="/">PoE 1 builds</a></footer>
    </main>
  </div>
  <script>
    // Before Dec 10 /poe2 was the sword guide itself: send its old anchors (/poe2#pending, /poe2#act-3, ...) to that page.
    (function () {
      var h = decodeURIComponent(location.hash.slice(1));
      if (!h || document.getElementById(h)) return;
      if (h === "reference") { location.replace("#shortlist"); return; }
      location.replace("/poe2/${esc(h.legacyHashTarget)}#" + encodeURIComponent(h));
    })();
  </script>
  <script src="/app.js"></script>
</body>
</html>`;
}

fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(path.join(OUT, "builds"), { recursive: true });
fs.mkdirSync(path.join(OUT, "poe2"), { recursive: true });
fs.writeFileSync(path.join(OUT, "index.html"), homePage());
for (const b of builds) fs.writeFileSync(path.join(OUT, "builds", `${b.slug}.html`), buildPage(b));
fs.writeFileSync(path.join(OUT, "poe2.html"), poe2HubPage(poe2Hub));
for (const p of poe2Builds) fs.writeFileSync(path.join(OUT, "poe2", `${p.slug}.html`), poe2Page(p));
for (const f of ["styles.css", "app.js", "viewer.js", "poe2tree.js"]) fs.copyFileSync(path.join(ROOT, f), path.join(OUT, f));
for (const d of ["data", "assets"]) if (fs.existsSync(path.join(ROOT, d))) fs.cpSync(path.join(ROOT, d), path.join(OUT, d), { recursive: true, filter: (p) => !p.endsWith(".raw.json") && !/[\\/]assets[\\/]art([\\/]|$)/.test(p) });
console.log(`Built PoE 2 hub + ${poe2Builds.length} PoE 2 builds: ${poe2Builds.map((p) => p.slug).join(", ")}. Built home + ${builds.length} builds: ${builds.map((b) => b.slug).join(", ")} (featured: ${featured.slug})`);
