"""Compact the official PoE 2 tree export (grindinggear/poe2-skilltree-export data.json) for the site viewer,
and attach act checkpoints from a plan. Usage:
  python3 tools-poe2/make_tree.py <data.json> <plan.json> <slug>
Writes data/poe2-tree.json (main tree, shared) and data/poe2-plan-<slug>.json."""
import json, re, sys, subprocess, os
src, planf, slug = sys.argv[1:4]
d = json.load(open(src)); N = d["nodes"]
clean = lambda t: re.sub(r"\[([^\]|]+)\|([^\]]+)\]", r"\2", re.sub(r"\[([^\]|]+)\]", r"\1", t))
nodes = []
keep = {k for k, n in N.items() if not n.get("ascendancyId") and not n.get("isMultipleChoiceOption") and "x" in n}
for k in keep:
    n = N[k]
    kind = "c" if "classStartIndex" in n else "k" if n.get("isKeystone") else "j" if n.get("isJewelSocket") else "n" if n.get("isNotable") else "s"
    e = sorted({o for o in n.get("out", []) if o in keep and not (kind == "c" and "classStartIndex" in N[o])})
    row = {"i": int(k), "x": round(n["x"]), "y": round(n["y"]), "k": kind, "n": n.get("name", ""), "o": [int(o) for o in e]}
    st = [clean(s) for s in n.get("stats", [])]
    if st: row["s"] = st
    nodes.append(row)
os.makedirs("data", exist_ok=True)
json.dump({"version": "1.0.0 preview (GGG export, Dec 10 2026)", "nodes": nodes}, open("data/poe2-tree.json", "w"), separators=(",", ":"))
out = json.loads(subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "plan_path.py"), src, planf], capture_output=True, text=True, check=True).stdout)
plan = json.load(open(planf))
json.dump({"start": int(plan["start"]), "note": plan.get("note", ""), "checkpoints": [
    {"id": c["id"], "label": c["label"], "points": c["points"], "nodes": [int(x) for x in c["nodes"]], "targets": [int(x) for x in c["targets"]], "budget": cp.get("budget")}
    for c, cp in zip(out, plan["checkpoints"])]}, open(f"data/poe2-plan-{slug}.json", "w"), separators=(",", ":"))
print(len(nodes), "nodes;", os.path.getsize("data/poe2-tree.json") // 1024, "KB tree;", [c["points"] for c in out], "points")
