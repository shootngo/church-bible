import json,collections,re
OS='Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev'.split()
BI={b:i for i,b in enumerate(OS)}
def pr(r):
    b,c,v=r.split('.');return BI[b],int(c),int(v)
D=collections.defaultdict(list);bad=0
for ln in open('/home/user/data/xref/xr.txt',encoding='utf-8'):
    if ln.startswith('From'):continue
    p=ln.rstrip('\n').split('\t')
    if len(p)<3:continue
    try:
        f=pr(p[0]);t=p[1].split('-');a=pr(t[0]);e=pr(t[1]) if len(t)>1 else a;votes=int(p[2])
    except Exception: bad+=1;continue
    if votes<2:continue
    tgt=f'{a[0]}.{a[1]}.{a[2]}'
    if e!=a:
        tgt+=('-'+str(e[2])) if e[:2]==a[:2] else ('-'+f'{e[1]}:{e[2]}')
    D[f].append((votes,tgt))
out=collections.defaultdict(dict);n=0
for (b,c,v),L in D.items():
    L.sort(key=lambda x:-x[0]);L=L[:12];n+=len(L)
    out[f'{b}.{c}'][v]=[t for _,t in L]
s=json.dumps({'src':'Cross references from OpenBible.info (CC-BY), openbible.info/labs/cross-references','x':out},separators=(',',':'))
open('/home/user/site/xref.json','w').write(s);print(len(D),n,len(s),bad)
