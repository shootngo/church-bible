import json, re
T='/home/user/data/theo/'
vs=json.load(open(T+'verses.json'))
order=[]
for x in vs:
    b=x['fields']['osisRef'].split('.')[0]
    if b not in order: order.append(b)
OI={b.lower():i for i,b in enumerate(order)}
people=json.load(open(T+'people.json'))
recs=[q for q in people if q['fields']['personLookup']!='god_1324' and not re.match(r'^(god|holy)',q['fields']['personLookup'])]
EP={}
for i,q in enumerate(recs):
    for r in q['fields'].get('eastons',[]) or []: EP.setdefault(r,i)
PO={l:i for i,l in enumerate(json.load(open('/home/user/build/place_order.json')))}
EL={}
for q in json.load(open(T+'places.json')):
    l=q['fields'].get('placeLookup')
    if l in PO:
        for r in q['fields'].get('eastons',[]) or []: EL.setdefault(r,PO[l])
E=json.load(open(T+'easton.json'))
def conv(t):
    def rl(m):
        lab,href=m.group(1),m.group(2)
        mm=re.search(r'#([1-3]?[A-Za-z]+)\.(\d+)(?:\.(\d+))?',href)
        if not mm or mm.group(1).lower() not in OI: return lab
        b=OI[mm.group(1).lower()]; c=mm.group(2); v=mm.group(3) or '1'
        return '{{'+f'{b}.{c}.{v}|{lab}'+'}}'
    t=re.sub(r'\[([^\]]+)\]\(([^)]*)\)',rl,t)
    t=re.sub(r'\*\*([^*]+)\*\*',r'\1',t)
    t=t.replace('_','')
    return t.strip()
heads={};out=[]
for e in sorted(E,key=lambda e:e['fields']['index']):
    f=e['fields']; txt=f.get('dictText')
    if not txt: continue
    h=f['termLabel'].strip()
    pi=EP.get(e['id'],-1); pci=EL.get(e['id'],-1)
    if h not in heads: heads[h]=len(out); out.append([h,[]])
    out[heads[h]][1].append([conv(txt),pi,pci])
json.dump({'src':"Easton's Bible Dictionary (M. G. Easton, 1897, public domain), as prepared in Theographic Bible Metadata by Robert Rouse (CC BY-SA 4.0).",'e':out},open('/home/user/site/easton.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),'headwords',sum(len(x[1]) for x in out),'parts',sum(1 for x in out for p in x[1] if p[1]>=0),'person-linked',sum(1 for x in out for p in x[1] if p[2]>=0),'place-linked')
for x in out:
    if x[0] in ('Grace','Moab','Abraham','Sanctification'): print(x[0],[(p[0][:160],p[1],p[2]) for p in x[1]][:3])
