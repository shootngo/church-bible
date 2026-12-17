import csv, re, json
BK=['GEN','EXO','LEV','NUM','DEU','JOS','JDG','RUT','1SA','2SA','1KI','2KI','1CH','2CH','EZR','NEH','EST','JOB','PSA','PRO','ECC','SNG','ISA','JER','LAM','EZK','DAN','HOS','JOL','AMO','OBA','JON','MIC','NAM','HAB','ZEP','HAG','ZEC','MAL',
    'MAT','MRK','LUK','JHN','ACT','ROM','1CO','2CO','GAL','EPH','PHP','COL','1TH','2TH','1TI','2TI','TIT','PHM','HEB','JAS','1PE','2PE','1JN','2JN','3JN','JUD','REV']
BI={b:i for i,b in enumerate(BK)}; BI['1JHN']=BI['1JN']
rows=list(csv.reader(open('/home/user/data/topics/naves.csv',encoding='utf-8-sig')))[1:]
def refs(s):
    out=[];book=None;ch=None
    for part in re.split(r';',s):
        part=part.strip()
        m=re.match(r'^([1-3]?[A-Z]{2,4})\s+(.*)$',part)
        if m and m.group(1) in BI: book=BI[m.group(1)]; part=m.group(2)
        elif m: continue
        if book is None: continue
        m=re.match(r'^(\d+)(?::([\d,\-\s]+))?',part)
        if not m: continue
        ch=int(m.group(1))
        if not m.group(2): out.append(f'{book}.{ch}'); continue
        for v in m.group(2).split(','):
            v=v.strip()
            if not v: continue
            if '-' in v:
                a,b=v.split('-')[:2]
                if a.isdigit() and b.isdigit(): out.append(f'{book}.{ch}.{a}-{b}')
            elif v.isdigit(): out.append(f'{book}.{ch}.{v}')
    return out
def title(s):
    s=s.strip().lower()
    return re.sub(r"(^|[\s\-(,])([a-z])",lambda m:m.group(1)+m.group(2).upper(),s).replace(' Of ',' of ').replace(' The ',' the ').replace(' And ',' and ').replace(' To ',' to ').replace(' In ',' in ')
T=[]
for sec,subj,entry in rows:
    subs=[];see=[]
    for line in entry.split('\n'):
        l=line.strip()
        if not l: continue
        l=l.lstrip('-').strip()
        m=re.match(r'^See\s+(.+)$',l,re.I)
        if m:
            for x in re.split(r';',m.group(1)):
                x=x.strip().rstrip('.')
                if x and x.upper()==x: see.append(title(x))
            continue
        # split label and refs: refs start at first book code followed by digit
        m=re.search(r'\b([1-3]?[A-Z]{2,4})\s+\d',l)
        while m and m.group(1) not in BI:
            m=re.search(r'\b([1-3]?[A-Z]{2,4})\s+\d',l[m.end():]) and None
        if m:
            lab=l[:m.start()].strip(' ,:;'); rs=refs(l[m.start():])
        else:
            lab=l; rs=[]
        lab=lab[0].upper()+lab[1:].lower() if lab and lab.isupper() else lab
        if rs or lab: subs.append([lab,rs])
    if not subs and not see: continue
    T.append([title(subj),subs,see])
json.dump({'src':"Topics: Nave's Topical Bible (Orville J. Nave, 1896, public domain), from the BibleData collection by Brady Stephenson (CC BY 4.0).",'t':T},open('/home/user/site/topics.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(T),'topics', sum(len(r) for t in T for _,r in t[1]),'refs')
for t in T:
    if t[0] in ('Money','Debt','Tithes','Riches','Aaron'): print(t[0],[ (a,len(b),b[:3]) for a,b in t[1]][:5],t[2])
