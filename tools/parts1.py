# -*- coding: utf-8 -*-
def g(name, c, new=False): return {"name": name, "color": c, "new": bool(new)}
def card(slot, nlink, gems, unlinked=False): return {"slot": slot, "nlink": nlink, "unlinked": bool(unlinked), "gems": gems}
def setup(kicker, cards, note=None): return {"type": "setup", "kicker": kicker, "cards": cards, "note": note}
_counter = {}
def route(act, steps):
    out = []
    for s in steps:
        _counter.setdefault(act, 0)
        if isinstance(s, tuple):
            sid, text, opt = s
            out.append({"id": sid, "text": text, "optional": True})
        else:
            _counter[act] += 1
            out.append({"id": f"a{act}s{_counter[act]}", "n": _counter[act], "text": s})
    return {"type": "route", "steps": out}
def cp(cid, label, items, rule, checks):
    return {"type": "checkpoint", "id": cid, "label": label, "items": [list(x) for x in items], "rule": rule, "checks": [list(x) for x in checks]}
def act(n, title, meta, intro, blocks, is_open=False):
    return {"n": n, "title": title, "meta": meta, "intro": intro, "blocks": blocks}
