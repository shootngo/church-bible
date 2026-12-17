import json
d=json.load(open('/home/user/data/vul/clem.json'))['books']
k=json.load(open('/home/user/site/kjv.json'))['books']
skip={'Tobit','Judith','Wisdom','Sirach','Baruch','I Maccabees','II Maccabees'}
vg=[x for x in d if x['name'] not in skip]
V=lambda bk,c,v:next((x['text'] for x in bk['chapters'][c-1]['verses'] if x['verse']==v),'') if c-1<len(bk['chapters']) else ''
VC=lambda bk,c:len(bk['chapters'][c-1]['verses'])
out=[];unsure=[]
for bi,(a,kb) in enumerate(zip(vg,k)):
    chs=[]
    for ci,kch in enumerate(kb['c']):
        c=ci+1;n=len(kch);row=[];flag=False
        if a['name']=='Psalms':
            if c<=8 or c>=148: vc=c;base=0
            elif c==9: vc=9;base=None
            elif c==10: row=[V(a,9,21+v) for v in range(1,n+1)];chs.append(row);continue
            elif 11<=c<=113 or 117<=c<=146: vc=c-1;base=None
            elif c==114: row=[V(a,113,v) for v in range(1,n+1)];chs.append(row);continue
            elif c==115: row=[V(a,113,8+v) for v in range(1,n+1)];chs.append(row);continue
            elif c==116: row=[V(a,114,v) if v<=9 else V(a,115,v-9) for v in range(1,n+1)];chs.append(row);continue
            elif c==147: row=[V(a,146,v) if v<=11 else V(a,147,v-11) for v in range(1,n+1)];chs.append(row);continue
            cnt=VC(a,vc) if vc!=9 else 21
            off=cnt-n
            if off<0 or off>2: flag=True;off=0
            row=[V(a,vc,v+off) for v in range(1,n+1)]
            if off: row[0]=' '.join(V(a,vc,x) for x in range(1,off+2))  # keep the title with verse 1
        elif a['name']=='Daniel' and c==3:
            row=[V(a,3,v) if v<=23 else V(a,3,v+67) for v in range(1,n+1)]
        elif a['name']=='Daniel' and c==4:
            row=[V(a,3,97+v) if v<=3 else V(a,4,v-3) for v in range(1,n+1)]
        else:
            cnt=VC(a,c) if c<=len(a['chapters']) else 0
            row=[V(a,c,v) for v in range(1,n+1)]
            if cnt!=n and not (a['name']=='Esther' and c==10):
                flag=True
                if cnt<n and cnt>0:  # put nothing in missing verses; Latin merges them
                    pass
        if flag: unsure.append(f'{bi}.{c}')
        chs.append(row)
    out.append({'n':kb['n'],'c':chs})
json.dump({'v':1,'n':'Latin Vulgate (Clementine)','src':'Clementine Vulgate (public domain), text from the scrollmapper bible_databases project. Lined up with English verse numbers; where the Latin numbers verses differently, the chapter is marked.','x':unsure,'books':out},open('/home/user/site/vul.json','w'),ensure_ascii=False,separators=(',',':'))
import os;print(os.path.getsize('/home/user/site/vul.json'),len(unsure),unsure[:80])
B=out
print(B[18]['c'][22][0]);print(B[18]['c'][9][0]);print(B[18]['c'][2][:2]);print(B[26]['c'][2][23]);print(B[42]['c'][2][15]);print(B[0]['c'][0][0])
empty=sum(1 for b in out for c in b['c'] for v in c if not v);print('empty',empty)
