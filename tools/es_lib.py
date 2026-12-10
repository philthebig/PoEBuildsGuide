# -*- coding: utf-8 -*-
import json
from html import escape as E
D='/tmp/exile-leveling/common/data/json/'
G=json.load(open(D+'gems.json')); Q=json.load(open(D+'quests.json'))
ATTR={'strength':'r','dexterity':'g','intelligence':'b'}
def gid(name):
    for n in (name, name+' Support'):
        for k,v in G.items():
            if v['name']==n and 'Royale' not in k: return k
    return None
def col(name):
    k=gid(name)
    if not k: raise KeyError(name)
    return ATTR[G[k]['primary_attribute']]
def lvl(name): return G[gid(name)]['required_level']
def sources(name,cls='Marauder'):
    k=gid(name); out=[]
    if not k: return out
    for qid,q in Q.items():
        for rid,r in q['reward_offers'].items():
            for typ in ('quest','vendor'):
                info=r.get(typ,{}).get(k)
                if info and (not info['classes'] or cls in info['classes']):
                    out.append((int(q['act']),q['name'],typ,(r.get('quest_npc') if typ=='quest' else info.get('npc'))))
    return sorted(set(out))
def g(name,new=False,label=None):
    return {"name": label or name, "color": col(name), "new": bool(new)}
def card(slot,nlink,gems,unlinked=False): return {"slot":slot,"nlink":nlink,"unlinked":bool(unlinked),"gems":gems}
def setup(kicker,cards,note=None): return {"type":"setup","kicker":kicker,"cards":cards,"note":note}
_c={}
def route(act,steps):
    out=[]
    for s in steps:
        if isinstance(s,tuple):
            out.append({"id":s[0],"text":s[1],"optional":True})
        else:
            _c[act]=_c.get(act,0)+1
            out.append({"id":f"a{act}s{_c[act]}","n":_c[act],"text":s})
    return {"type":"route","steps":out}
def cp(cid,label,items,rule,checks):
    return {"type":"checkpoint","id":cid,"label":label,"items":[list(x) for x in items],"rule":rule,"checks":[list(x) for x in checks]}
def act(n,title,meta,intro,blocks): return {"n":n,"title":title,"meta":meta,"intro":intro,"blocks":blocks}
def q(text,cite="Official 3.30.0 notes"): return f'<blockquote class="quote">{text}<cite>{cite}</cite></blockquote>'
def tbl(head,rows):
    h=''.join(f'<th>{x}</th>' for x in head); r=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in row)+'</tr>' for row in rows)
    return f'<div class="table-wrap"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'
def a(u,t=None): return f'<a href="{u}" target="_blank" rel="noopener">{t or u}</a>'
def copy(label,s): return f'<div class="copy-row"><span>{E(label)}</span><code>{E(s)}</code><button class="btn" type="button" data-copy="{E(s,quote=True)}">Copy</button></div>'
def checklist(group,items): return '<ul class="checklist" data-group="'+group+'">'+''.join(f'<li><label><input type="checkbox" id="{i}"><span>{t}</span></label></li>' for i,t in items)+'</ul>'
def gtable(rows): return tbl(["Slot (as named in the PoB)","Links"],rows)
