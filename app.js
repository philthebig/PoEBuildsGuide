// Keys are namespaced per build: <body data-storage-key="..."> is set from builds/<slug>.json.
const NS = (document.body && document.body.dataset.storageKey) || "poe-guide-home";
const STORAGE_KEY = `${NS}-checklist`;
const ACTS_KEY = `${NS}-acts`;
const ACT_COUNT = () => document.querySelectorAll(".act-block").length || 10;

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

function loadState() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
  } catch {
    return {};
  }
}

function saveState(state) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
}

function loadActs() {
  try {
    const raw = JSON.parse(localStorage.getItem(ACTS_KEY) || "{}");
    const current = Number(raw.current) || 1;
    const completed = Array.isArray(raw.completed) ? raw.completed.map(Number) : [];
    return { current: Math.min(ACT_COUNT(), Math.max(1, current)), completed };
  } catch {
    return { current: 1, completed: [] };
  }
}

function saveActs(state) {
  localStorage.setItem(ACTS_KEY, JSON.stringify(state));
}

function allBoxes() {
  return $$(".checklist input[type=checkbox], .route input[type=checkbox], .act-done-row input[type=checkbox]");
}

function updateProgress() {
  const boxes = allBoxes();
  const done = boxes.filter((el) => el.checked).length;
  const chip = $("#progress-chip");
  if (chip) {
    chip.innerHTML = `<strong>${done}</strong> / ${boxes.length} steps done`;
  }
}

function applyState() {
  const state = loadState();
  allBoxes().forEach((el) => {
    el.checked = Boolean(state[el.id]);
    el.closest("li")?.classList.toggle("done", el.checked);
  });
  updateProgress();
  syncActsFromBoxes();
  renderActs();
}

function actRequiredBoxes(n) {
  return $$(`#act-${n} .route input[type=checkbox]`).filter((el) => !el.hasAttribute("data-optional"));
}

function isActComplete(n, acts) {
  if (acts.completed.includes(n)) return true;
  const doneBox = $(`#actdone-${n}`);
  if (doneBox?.checked) return true;
  const required = actRequiredBoxes(n);
  return required.length > 0 && required.every((el) => el.checked);
}

function syncActsFromBoxes() {
  const acts = loadActs();
  const completed = [];
  for (let n = 1; n <= ACT_COUNT(); n++) {
    if (isActComplete(n, { completed: acts.completed, current: acts.current })) completed.push(n);
  }
  acts.completed = completed;
  saveActs(acts);
}

function renderActs() {
  const acts = loadActs();
  for (let n = 1; n <= ACT_COUNT(); n++) {
    const el = $(`#act-${n}`);
    if (!el) continue;
    const done = isActComplete(n, acts);
    el.classList.toggle("is-done", done);
    el.classList.toggle("is-current", acts.current === n);
    if (acts.current === n) el.open = true;
    else if (done) el.open = false;
    const btn = $(`.act-jump [data-goto-act="${n}"]`);
    if (btn) {
      btn.classList.toggle("is-current", acts.current === n);
      btn.classList.toggle("is-done", done);
    }
    const doneBox = $(`#actdone-${n}`);
    if (doneBox && done && !doneBox.checked && actRequiredBoxes(n).every((b) => b.checked)) {
      doneBox.checked = true;
      const state = loadState();
      state[doneBox.id] = true;
      saveState(state);
    }
  }
}

function gotoAct(n, scroll) {
  const acts = loadActs();
  acts.current = n;
  saveActs(acts);
  renderActs();
  if (scroll) {
    const el = $(`#act-${n}`);
    el?.scrollIntoView({ behavior: "smooth", block: "start" });
  }
}

function actFromHash() {
  const h = location.hash || "";
  if (h === "#checkpoints") return 3;
  // Any anchor inside an act (checkpoint cards, steps) maps to that act.
  if (h.length > 1) {
    const target = document.getElementById(decodeURIComponent(h.slice(1)));
    const block = target?.closest?.(".act-block");
    if (block) return Number(block.dataset.act) || null;
  }
  const m = h.match(/^#act-(\d+)/);
  if (m) {
    const n = Number(m[1]);
    if (n >= 1 && n <= ACT_COUNT()) return n;
  }
  return null;
}

function initActs() {
  const hashed = actFromHash();
  if (hashed) {
    const acts = loadActs();
    acts.current = hashed;
    saveActs(acts);
  }
  renderActs();
  if (hashed && location.hash.length > 1) {
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target) setTimeout(() => target.scrollIntoView({ block: "start" }), 0);
  }
  $$("[data-goto-act]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const n = Number(btn.getAttribute("data-goto-act"));
      if (!n) return;
      gotoAct(n, true);
      history.replaceState(null, "", `#act-${n}`);
    });
  });
  window.addEventListener("hashchange", () => {
    const n = actFromHash();
    if (n) gotoAct(n, true);
  });
}

function initChecklists() {
  const root = document;
  root.addEventListener("change", (ev) => {
    const el = ev.target;
    if (!(el instanceof HTMLInputElement) || el.type !== "checkbox") return;
    if (!el.closest(".checklist, .route, .act-done-row")) return;
    const state = loadState();
    state[el.id] = el.checked;
    saveState(state);
    el.closest("li")?.classList.toggle("done", el.checked);
    if (el.id && el.id.startsWith("actdone-")) {
      const n = Number(el.id.replace("actdone-", ""));
      const acts = loadActs();
      const set = new Set(acts.completed);
      if (el.checked) set.add(n);
      else set.delete(n);
      acts.completed = [...set].sort((a, b) => a - b);
      if (el.checked && acts.current === n && n < ACT_COUNT()) acts.current = n + 1;
      saveActs(acts);
    }
    updateProgress();
    syncActsFromBoxes();
    renderActs();
  });
  applyState();
}

function initReset() {
  const btn = $("#reset-progress");
  if (!btn) return;
  btn.addEventListener("click", () => {
    if (!confirm("Clear all checked steps on this device?")) return;
    localStorage.removeItem(STORAGE_KEY);
    localStorage.removeItem(ACTS_KEY);
    applyState();
    renderActs();
  });
}

async function copyText(text, button) {
  try {
    await navigator.clipboard.writeText(text);
    if (button) {
      const prev = button.textContent;
      button.textContent = "Copied";
      setTimeout(() => {
        button.textContent = prev;
      }, 1400);
    }
  } catch {
    const ta = document.createElement("textarea");
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    ta.remove();
    if (button) {
      const prev = button.textContent;
      button.textContent = "Copied";
      setTimeout(() => {
        button.textContent = prev;
      }, 1400);
    }
  }
}

function initCopy() {
  $$("[data-copy]").forEach((btn) => {
    btn.addEventListener("click", () => copyText(btn.getAttribute("data-copy") || "", btn));
  });
}

function initTabs() {
  const tabs = $$(".tabs button");
  if (!tabs.length) return;
  tabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      const id = tab.getAttribute("aria-controls");
      tabs.forEach((t) => t.setAttribute("aria-selected", String(t === tab)));
      $$(".gem-panel").forEach((panel) => {
        panel.hidden = panel.id !== id;
      });
    });
  });
}

function initNav() {
  const links = $$('.toc a[href^="#"]');
  const sections = links
    .map((a) => document.querySelector(a.getAttribute("href") || ""))
    .filter(Boolean);

  const io = new IntersectionObserver(
    (entries) => {
      const visible = entries
        .filter((e) => e.isIntersecting)
        .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
      if (!visible) return;
      links.forEach((a) => a.classList.toggle("active", a.getAttribute("href") === `#${visible.target.id}`));
    },
    { rootMargin: "-20% 0px -65% 0px", threshold: [0.1, 0.25, 0.5] }
  );
  sections.forEach((sec) => io.observe(sec));

  const sidebar = $("#sidebar");
  const overlay = $("#overlay");
  const menu = $("#menu-btn");
  const closeNav = () => {
    sidebar?.classList.remove("open");
    overlay?.classList.remove("show");
    menu?.setAttribute("aria-expanded", "false");
  };
  menu?.addEventListener("click", () => {
    const open = !sidebar.classList.contains("open");
    sidebar.classList.toggle("open", open);
    overlay?.classList.toggle("show", open);
    menu.setAttribute("aria-expanded", String(open));
  });
  overlay?.addEventListener("click", closeNav);
  links.forEach((a) => a.addEventListener("click", closeNav));
}

function initSwitcher() {
  const sel = $("#build-switch");
  if (!sel) return;
  sel.addEventListener("change", () => {
    if (sel.value) location.href = sel.value;
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initSwitcher();
  if (!document.querySelector(".act-block") && !document.querySelector(".checklist")) return;
  initChecklists();
  initActs();
  initReset();
  initCopy();
  initTabs();
  initNav();
});
