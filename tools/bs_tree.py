import json,re,html
T=json.load(open('/workspace/pob/tree.json'))['nodes']
X=open('/workspace/ziz.xml').read()
def spec_nodes():
    out=[]
    for m in re.finditer(r'<Spec ([^>]*)>',X):
        a=m.group(1)
        title=re.sub(r'\^\w','',html.unescape(re.search(r'title="([^"]*)"',a).group(1)))
        nodes=[n for n in re.search(r'nodes="([^"]*)"',a).group(1).split(',') if n]
        out.append((title,nodes,a))
    return out
def info(n):
    d=T.get(n,{})
    return d
def classify(nodes):
    nots,keys,asc,mast=[],[],[],[]
    for n in nodes:
        d=info(n)
        if not d: continue
        nm=d.get('name','?')
        if d.get('ascendancyName'): asc.append((nm,d.get('isNotable',False)))
        elif d.get('isKeystone'): keys.append(nm)
        elif d.get('isNotable'): nots.append(nm)
        elif d.get('isMastery'): mast.append(nm)
    return nots,keys,asc,mast
if __name__=='__main__':
    prev=set()
    for title,nodes,a in spec_nodes():
        nots,keys,asc,mast=classify(nodes)
        s=set(nodes)
        new=[info(n).get('name') for n in nodes if n not in prev and info(n)]
        newn=[info(n).get('name') for n in nodes if n not in prev and info(n).get('isNotable') and not info(n).get('ascendancyName')]
        newa=[(info(n).get('name'),'N' if info(n).get('isNotable') else 'm') for n in nodes if n not in prev and info(n).get('ascendancyName')]
        newk=[info(n).get('name') for n in nodes if n not in prev and info(n).get('isKeystone')]
        print('##',title,len(nodes),'| keystones',newk,'| notables+',newn,'| asc+',newa)
        masx=re.findall(r'masteryEffects="([^"]*)"',a)
        prev=s
    for n in T:
        d=T[n]
        if d.get('ascendancyName')=='Juggernaut' and d.get('isNotable'): print(d['name'],'|',d.get('stats'))
