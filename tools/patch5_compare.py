# -*- coding: utf-8 -*-
# 12 Nov 2026: Boneshatter Juggernaut becomes the backup. Idempotent. Run after es_data.py:
#   python3 es_data.py && python3 bs_data.py && python3 patch5_compare.py
import json,re,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import bs_data
B='/workspace/poe-guide-330/builds/'
def load(n): return json.load(open(B+n+'.json',encoding='utf-8'))
def save(n,d): json.dump(d,open(B+n+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def rep_all(s,pairs):
    for a,b in pairs:
        if a in s: s=s.replace(a,b)
    return s
# ---- Earthshatter
ES_PAIRS=[
 ("Penance Brand is the alternative. 3.30 audit: green, about 85%.","Boneshatter Juggernaut is the backup and Penance Brand an alternative (12 Nov head-to-head: Earthshatter stays the main, about 60% confidence). 3.30 audit: green, about 85%."),
 ("Penance Brand is the alternative if you later want a higher Uber ceiling.","Boneshatter Juggernaut is the backup (the head-to-head is below) and Penance Brand the alternative if you later want a higher Uber ceiling."),
 ("Penance Brand Elementalist is now the backup.","Boneshatter Juggernaut is now the backup (see “Earthshatter vs Boneshatter Juggernaut”) and Penance Brand Elementalist the alternative."),
 ("Penance Brand Elementalist (backup)","Penance Brand Elementalist (alternative)"),
]
d=load('earthshatter-berserker')
s=json.dumps(d,ensure_ascii=False); s=rep_all(s,[(json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1]) for a,b in ES_PAIRS]); d=json.loads(s)
for sec in d['before']+d['after']:
    sec['html']=rep_all(sec['html'],ES_PAIRS)
# comparison section (after the guide comparison)
cmp_html=f'''<p>{bs_data.T9} {bs_data.T0} On 12 November 2026 I compared this build with <a href="/builds/boneshatter-juggernaut">Boneshatter Juggernaut</a> (Zizaran, Maxroll, 3.29 guide with a 3.30-aware PoB) for a smooth launch night. <strong>Earthshatter Berserker stays the main, at about 60% confidence.</strong> Boneshatter Juggernaut is now the backup and has its own full page.</p>
{bs_data.vs_tbl}
<h3>Why this stays the main</h3>
<ul>
<li><strong>3.30 community signal:</strong> Tyty’s list has “Zerker slams” at #1 and “Boneshatter Jugg or Glad” at #13.</li>
<li><strong>No lottery gem:</strong> Earthshatter is a normal gem from Nessa’s vendor list (level 12). Boneshatter of Complex Trauma comes only from the lab Divine Font (random options, one craft per lab) or the market.</li>
<li><strong>No silent self-damage failure:</strong> Boneshatter breaks on a wrong altar or map mod. Earthshatter doesn’t need to hit you.</li>
</ul>
<h3>Why the other one is the backup</h3>
<ul>
<li><strong>Defence and cost:</strong> Maxroll calls it “one of the tankiest league starters” and “cheap”; its PoB’s stored Endgame stats show 90% physical reduction and 71K effective hit pool (under that PoB’s config). 6% of poe.ninja’s 3.29 Boneshatter Juggernauts wore Mageblood, against 19% of Earthshatter Berserkers.</li>
<li><strong>Its PoB is 3.30-aware</strong> (Ziz’s “3.30 CHANGES” note); this page’s PoB isn’t. Both guides’ text is 3.29.</li>
<li><strong>The decision point is the Normal Lab in Act 4</strong>: until then both builds use the same Sunder gems.</li>
</ul>'''
if not any(x['id']=='vsbs' for x in d['before']):
    i=[x['id'] for x in d['before']].index('guide')
    d['before'].insert(i+1,{"id":"vsbs","title":"Earthshatter vs Boneshatter Juggernaut (12 Nov 2026)","html":cmp_html})
else:
    for x in d['before']:
        if x['id']=='vsbs': x['html']=cmp_html
save('earthshatter-berserker',d)
# ---- Penance
d=load('penance-brand-elementalist')
d['status']="Alternative"; d['order']=3
d['hero']['eyebrow']=d['hero']['eyebrow'].replace("Backup build","Alternative build")
d['hero']['lede']=d['hero']['lede'].replace("The backup guide for GreySky (your main since 12 November 2026 is Earthshatter Berserker)","The alternative guide for GreySky (your main since 12 November 2026 is Earthshatter Berserker; the backup is Boneshatter Juggernaut)")
d['statusNote']=d['statusNote'].replace("This is the alternative if he wants a higher Uber ceiling.","Boneshatter Juggernaut is the backup; this is the alternative if he wants a higher Uber ceiling.")
save('penance-brand-elementalist',d)
# ---- Toxic Rain
d=load('toxic-rain-pathfinder'); d['order']=4; save('toxic-rain-pathfinder',d)
# ---- generator sources (so a re-run of es_data.py keeps the text)
for f in ['es_data.py','es_gchoice.py']:
    p='/workspace/poe-guide-330/tools/'+f; t=open(p,encoding='utf-8').read()
    t2=rep_all(t,ES_PAIRS)
    if t2!=t: open(p,'w',encoding='utf-8').write(t2)
print('patch5 ok')
