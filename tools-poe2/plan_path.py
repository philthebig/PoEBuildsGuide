"""Greedy passive path for a PoE 2 plan: connect each target notable to the already-allocated set by the
shortest path (official GGG export). Usage: python3 plan_path.py <data.json> <plan.json> -> prints checkpoint node lists."""
import json, re, sys
from collections import deque
d = json.load(open(sys.argv[1])); N = d["nodes"]; plan = json.load(open(sys.argv[2]))
adj = {}
for k, n in N.items():
    if n.get("ascendancyId") or n.get("isMultipleChoiceOption"): continue
    for o in n.get("out", []) + n.get("in", []):
        if o in N and not N[o].get("ascendancyId") and not N[o].get("isMultipleChoiceOption"):
            adj.setdefault(k, set()).add(o); adj.setdefault(o, set()).add(k)
starts = {k for k, n in N.items() if "classStartIndex" in n}
def connect(alloc, target):
    prev = {}; q = deque(alloc); seen = set(alloc)
    while q:
        k = q.popleft()
        if k == target: break
        for o in adj.get(k, ()):
            if o in seen or (o in starts): continue
            seen.add(o); prev[o] = k; q.append(o)
    path = []; k = target
    while k not in alloc: path.append(k); k = prev[k]
    return path[::-1]
alloc = [plan["start"]]; out = []
for cp in plan["checkpoints"]:
    for t in cp["targets"]:
        if t in alloc: continue
        alloc += connect(set(alloc), t)
    pts = len(alloc) - 1
    out.append({"id": cp["id"], "label": cp["label"], "points": pts, "nodes": list(alloc), "targets": cp["targets"]})
    print(f'{cp["id"]}: {pts} points (budget {cp.get("budget")}) :: ' + ", ".join(N[t]["name"] for t in cp["targets"]), file=sys.stderr)
json.dump(out, sys.stdout)
