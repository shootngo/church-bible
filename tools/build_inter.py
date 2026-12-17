import re, json, html, os
exec(open('/home/user/build/build_orig.py').read().split('# (strong id')[0])  # D, BK, BI, imports
src=open('/home/user/build/build_orig.py').read()
exec(src[src.index('def norm(s)'):src.index('words=[];idx={}')])  # lex
rx=re.compile(r'^([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)[^#\t]*#\d+=?([A-Za-z()]*)')
books=[{} for _ in BK]; used=set(); cnt=0
for f in ['t1.txt','t2.txt','t3.txt','t4.txt','t5.txt','t6.txt']:
    for line in open(D+f,encoding='utf-8'):
        m=rx.match(line)
        if not m: continue
        b=BI.get(m.group(1)); c=int(m.group(2)); v=int(m.group(3)); typ=m.group(4)
        if b is None or v==0: continue
        p=line.rstrip('\n').split('\t')
        if b<39:
            if typ.startswith('K'): continue  # ketiv: skip, keep qere/leningrad
            o=p[1].replace('/','').replace('\\','').replace('׃','').strip()
            tr=p[2].replace('/','').strip()
            g=re.sub(r'\s+',' ',p[3].replace('/',' ')).strip()
            mm=re.search(r'\{(H\d{4}[A-Za-z]?)\}',p[4]) or re.search(r'(H\d{4}[A-Za-z]?)',p[4])
        else:
            if 'N' not in typ and 'K' not in typ: continue
            om=re.match(r'^(.*?)\s*\((.*?)\)\s*$',p[1]); o,tr=(om.group(1),om.group(2)) if om else (p[1],'')
            g=p[2].strip()
            mm=re.match(r'(G\d{4}[A-Za-z]?)',p[3])
        if not o: continue
        k=mm.group(1).upper() if mm else ''
        if k and k not in lex and k[:5] in lex: k=k[:5]
        if k not in lex: k=''
        if k: used.add(k)
        books[b].setdefault(f'{c}.{v}',[]).append([o,tr,g,k]); cnt+=1
tot=0
for i,bk in enumerate(books):
    s=json.dumps(bk,ensure_ascii=False,separators=(',',':')); tot+=len(s.encode())
    open(f'/home/user/site/il/{i}.json','w').write(s)
L={k:[lex[k]['o'],lex[k]['tr'],lex[k]['g'],lex[k]['m']] for k in used}
json.dump({'src':"Hebrew (TAHOT) and Greek (TAGNT) word-by-word text, English glosses and brief lexicon from STEPBible.org (Tyndale House, Cambridge), CC BY 4.0.",'l':L},open('/home/user/site/lex.json','w'),ensure_ascii=False,separators=(',',':'))
print(cnt,'words',tot//1024,'KB books',os.path.getsize('/home/user/site/lex.json')//1024,'KB lex',len(L))
print(books[0]['1.1']); print(books[39]['1.1']); print(books[42]['3.16'])
