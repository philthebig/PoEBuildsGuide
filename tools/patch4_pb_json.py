# 12 Nov 2026: Penance Brand becomes the backup. Edits builds/penance-brand-elementalist.json directly
# (pb_data.py is stale: it writes to ../../poe-guide-330-site and still contains the Heist text removed by hand).
import json
F='/workspace/poe-guide-330/builds/penance-brand-elementalist.json'
d=json.load(open(F,encoding='utf8'))
def rs(o,old,new):
    n=0
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,str):
                if old in v: o[k]=v.replace(old,new,1); n+=1
            else: n+=rs(v,old,new)
    elif isinstance(o,list):
        for i,v in enumerate(o):
            if isinstance(v,str):
                if old in v: o[i]=v.replace(old,new,1); n+=1
            else: n+=rs(v,old,new)
    return n
pairs=[
('Phil’s pick for Covens of Umbra (approved 11 Nov 2026). 3.30 audit: green, about 85%.','Phil’s main since 12 Nov 2026 is Earthshatter Berserker. This is the alternative if he wants a higher Uber ceiling later. 3.30 audit: green, about 85%.'),
('League start reference · Main build','League start reference · Backup build'),
('A personal guide for GreySky: softcore, limited playtime, one character that should go all the way to Ubers.','The backup guide for GreySky (your main since 12 November 2026 is Earthshatter Berserker): softcore, limited playtime, one character that should go all the way to Ubers, with a higher Uber ceiling than Earthshatter.'),
('<p>The backup if this goes red on launch day is Earthshatter Berserker. It was also untouched by the notes and was the tankiest documented league-start-to-Ubers option in the audit.</p>','<p>Your main is now Earthshatter Berserker (chosen 12 November 2026 for a smoother first night, since most of your playtime is launch night and the days after). This page is the alternative: switch if you keep playing and want the higher Uber ceiling, or if Earthshatter goes red on launch day.</p>'),
]
for o,n in pairs:
    hit=rs(d,o,n)
    if not hit and n not in json.dumps(d,ensure_ascii=False): raise SystemExit('MISS '+o[:60])
d['status']='Backup 3.30'; d['featured']=False; d['order']=2
json.dump(d,open(F,'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('pb ok')
