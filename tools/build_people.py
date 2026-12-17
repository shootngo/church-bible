import json,re,collections,sys
D='/home/user/data/theo/'
p=json.load(open(D+'people.json'));vs=json.load(open(D+'verses.json'))
order=[]
for x in vs:
    b=x['fields']['osisRef'].split('.')[0]
    if b not in order: order.append(b)
vref={}
for x in vs:
    b,c,v=x['fields']['osisRef'].split('.')
    vref[x['id']]=(order.index(b),int(c),int(v))
SKIP={'god_1324'}
STOP=set('Lord LORD God Son Lamb Word Holy Light Prince Master Branch BRANCH King Judge Sun Star Prophet Wonderful Counsellor Sceptre JESUS Immanuel Emmanuel Messiah Saviour Shiloh Christ Spirit Ghost Father Almighty'.split())
recs=[q for q in p if q['fields']['personLookup'] not in SKIP and not re.match(r'^(god|holy)',q['fields']['personLookup'])]
idx={q['id']:i for i,q in enumerate(recs)}
P=[];ch=collections.defaultdict(lambda:collections.defaultdict(list))
for i,q in enumerate(recs):
    f=q['fields']
    refs=sorted(vref[r] for r in f.get('verses',[]) if r in vref)
    for b,c,v in refs: ch[f'{b}.{c}'][i].append(v)
    al=[]
    if f['personLookup']!='jesus_905':
        for a in (f.get('alsoCalled') or '').split(','):
            a=a.strip()
            if a and a[0].isupper() and a not in STOP and re.fullmatch(r"[A-Z][A-Za-z\-]+",a) and a!=f['name']: al.append(a)
    m=re.match(r"^([A-Z][A-Za-z\-]+)(?: \(([A-Z][A-Za-z\-]+)\))?$",f['displayTitle'])
    if m:
        for a in m.groups():
            if a and a!=f['name'] and a not in al and a not in STOP: al.append(a)
    g={'Male':1,'Female':2}.get(f.get('gender'),0)
    fa=idx.get((f.get('father') or [None])[0]);mo=idx.get((f.get('mother') or [None])[0])
    pa=[idx[x] for x in f.get('partners',[]) if x in idx]
    kids=[idx[x] for x in f.get('children',[]) if x in idx]
    first=refs[0] if refs else None
    key=[f'{a}.{b}.{c}' for a,b,c in refs[:12]]
    P.append([f['name'],f['displayTitle'],g,fa if fa is not None else -1,mo if mo is not None else -1,pa,kids,len(refs),key,al])
NT={}
for i,q in enumerate(recs):
    f=q['fields']
    if f['displayTitle']=='Cainan (son of Arphaxad)': NT[i]='This Cainan is named only in Luke 3:36. Genesis 11:12 goes straight from Arphaxad to Shelah (Salah).'
    if f['personLookup']=='jesus_905': NT[i]='This line follows Matthew 1, through Joseph, Mary\'s husband. Luke 3 gives a different line from David, through Nathan. Bible teachers explain the two lists in different ways. Jesus was born of Mary (Matthew 1:18-25).'
out={'v':1,'nt':NT,'src':'Theographic Bible Metadata by Robert Rouse (CC BY-SA 4.0), github.com/robertrouse/theographic-bible-metadata','p':P,
     'ch':{k:[[pid]+vv for pid,vv in d.items()] for k,d in ch.items()}}
s=json.dumps(out,separators=(',',':'),ensure_ascii=False)
open('/home/user/site/people.json','w').write(s)
print(len(P),len(s))
# sanity
name={i:r[0] for i,r in enumerate(P)}
def line(i):
    o=[]
    while i>=0 and len(o)<120:
        o.append(P[i][1]);i=P[i][3] if P[i][3]>=0 else P[i][4]
    return ' <- '.join(o)
for lk in ['moab_2103','ham_1359','jesus_905','canaan_914','esau_1216','david_994']:
    i=[j for j,q in enumerate(recs) if q['fields']['personLookup']==lk][0];print(lk,P[i][9],P[i][8][:2],'|',line(i))
