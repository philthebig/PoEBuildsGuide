import json,re
from bs4 import BeautifulSoup, NavigableString
src=open('/workspace/poe-guide-330-backup-toxicrain-202611110803/index.html',encoding='utf-8').read()
S=BeautifulSoup(src,'html.parser')
def inner(el): return ''.join(str(c) for c in el.contents).strip()
def parse_setup(div):
    kicker=div.find('p',class_='link-setup-kicker').get_text().replace('Link setup · ','',1)
    cards=[]
    for a in div.find_all('article',class_='link-card'):
        gems=[]
        for li in a.find_all('li',class_='gem'):
            cl=li['class']; col=[c for c in cl if c in('r','g','b','w')][0]
            nm=li.find('span',class_='name'); nw=nm.find('span',class_='new')
            if nw: nw.extract()
            gems.append({"name":nm.get_text().strip(),"color":col,"new":'is-new' in cl})
        cards.append({"slot":a.find('span',class_='slot').get_text(),"nlink":a.find('span',class_='nlink').get_text(),"unlinked":'unlinked' in a['class'],"gems":gems})
    note=div.find('p',class_='link-note')
    return {"type":"setup","kicker":kicker,"cards":cards,"note":inner(note) if note else None}
def parse_route(ol):
    steps=[]
    for li in ol.find_all('li',recursive=False):
        inp=li.find('input'); n=li.find('span',class_='n').get_text(); t=inner(li.find('span',class_='t'))
        st={"id":inp['id'],"text":t}
        if inp.has_attr('data-optional'): st["optional"]=True
        else: st["n"]=int(n)
        steps.append(st)
    return {"type":"route","steps":steps}
def parse_cp(a):
    items=[]
    for p in a.find_all('p',recursive=False):
        if 'cp-kicker' in (p.get('class') or []) or 'cp-rule' in (p.get('class') or []): continue
        st=p.find('strong'); k=st.get_text().rstrip(':'); st.extract()
        items.append([k,inner(p)])
    return {"type":"checkpoint","id":a['id'],"label":a.find('p',class_='cp-kicker').get_text().replace('Gear checkpoint · ',''),"items":items,
            "rule":inner(a.find('p',class_='cp-rule')),"checks":[[i['id'],inner(i.find_next_sibling('span'))] for i in a.find_all('input')]}
acts=[]
for d in S.find_all('details',class_='act-block'):
    n=int(d['data-act']); summ=d.find('summary'); meta=summ.find('span',class_='act-meta'); metat=meta.get_text(); meta.extract()
    title=summ.get_text().strip(); title=re.sub(r'^Act \d+ — ','',title)
    body=d.find('div',class_='act-body')
    intro=None; blocks=[]
    for el in body.children:
        if isinstance(el,NavigableString): continue
        cl=el.get('class') or []
        if el.name=='p' and 'act-done-row' in cl: continue
        if el.name=='p' and intro is None and not blocks: intro=inner(el); continue
        if el.name=='ol' and 'route' in cl: blocks.append(parse_route(el))
        elif el.name=='div' and 'link-setup' in cl: blocks.append(parse_setup(el))
        elif el.name=='article' and 'cp-card' in cl: blocks.append(parse_cp(el))
        else: blocks.append({"type":"html","html":str(el)})
    acts.append({"n":n,"title":title,"meta":metat,"intro":intro or "","blocks":blocks})
# leveling section intro (paragraphs + callout before regex) and regex
lev=S.find('section',id='leveling')
intro_html=[]
for el in lev.children:
    if isinstance(el,NavigableString): continue
    if el.name=='h2': continue
    if el.get('id')=='vendor-regex' : break
    intro_html.append(str(el))
rx=lev.find('div',id='vendor-regex')
regex={"note":inner(rx.find('p',class_='note')),"rows":[[r.find('span').get_text(),r.find('code').get_text()] for r in rx.find_all('div',class_='copy-row')]}
def sec(i):
    s=S.find('section',id=i); h=s.find('h2'); t=h.get_text(); h.extract(); return {"id":i,"title":t,"html":inner(s)}
before=[sec(i) for i in ['start','why','changes']]
after=[sec(i) for i in ['labs','gems','gear','atlas','session','backup','sources']]
fast=S.find('section',id='fast')
hero=S.find('section',class_='hero')
callout=S.find('div',class_='callout warn')
data={"slug":"toxic-rain-pathfinder","name":"Toxic Rain Pathfinder","class":"Ranger","ascendancy":"Pathfinder","status":"Archived","statusNote":"Superseded on 11 Nov 2026: Phil wants a build that scales to Ubers. Kept for reference.",
 "featured":False,"order":2,"storageKey":"poe-tr-pf-330","pob":"https://pobb.in/NlUa8ZnB3YGK",
 "summary":"Bow DoT mapper from PathofEvening’s 3.29 guide. Untouched by 3.30 notes, but rejected as the main pick because it tops out around comfortable 2-stone content for this player.",
 "guideCredit":"PathofEvening (PoE Vault, 3.29)",
 "hero":{"eyebrow":"Path of Exile 1 · Archived build","title":hero.find('h1').get_text(),"lede":inner(hero.find('p',class_='lede')),"pills":[p.get_text() for p in hero.find_all('span',class_='pill')]},
 "callouts":[{"kind":"warn","title":"Archived — not the main 3.30 pick","html":"Phil switched to <a href=\"/builds/penance-brand-elementalist\">Penance Brand Ignite Elementalist</a> on 11 November 2026 because he wants a build that goes all the way to Uber bosses. This page is kept exactly as written on 10 November 2026 for reference."},
             {"kind":"warn","title":callout.find('p',class_='lead').get_text(),"html":inner(callout.find_all('p')[1])}],
 "before":before,
 "leveling":{"introHtml":"\n".join(intro_html),"regex":regex,"acts":acts},
 "fastExtra":[],
 "after":after,
 "fastOverride":inner(fast.find('ul'))}
# drop launch section (shared now) -- keep
open('../poe-guide-330-site/builds/toxic-rain-pathfinder.json','w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,indent=1))
print(len(acts),[len(a['blocks']) for a in acts], regex['rows'][:2])
