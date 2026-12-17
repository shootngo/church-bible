import re, json, html, sys
D='/home/user/data/step/'
BK=['Gen','Exo','Lev','Num','Deu','Jos','Jdg','Rut','1Sa','2Sa','1Ki','2Ki','1Ch','2Ch','Ezr','Neh','Est','Job','Psa','Pro','Ecc','Sng','Isa','Jer','Lam','Ezk','Dan','Hos','Jol','Amo','Oba','Jon','Mic','Nam','Hab','Zep','Hag','Zec','Mal',
    'Mat','Mrk','Luk','Jhn','Act','Rom','1Co','2Co','Gal','Eph','Php','Col','1Th','2Th','1Ti','2Ti','Tit','Phm','Heb','Jas','1Pe','2Pe','1Jn','2Jn','3Jn','Jud','Rev']
BI={b:i for i,b in enumerate(BK)}
# (strong id, exact?, english terms)
W=[
('H2617A',1,['loving kindnesses','loving kindness','lovingkindnesses','lovingkindness','steadfast love','unfailing love','faithful love','kindness','mercies','mercy','goodness','favour','favor']),
('H7965',0,['peaceably','peaceable','peace','welfare','prosperity','safely','well']),
('H7307',0,['Spirit','spirit','spirits','wind','winds','breath','mind']),
('H5315',0,['souls','soul','lives','life','persons','person','creatures','creature','appetite','desire','heart','mind','body','himself','herself','themselves','yourselves','yourself','myself']),
('H0530',0,['faithfulness','faithfully','faithful','faith','truth','steadfast','stability','steady']),
('H6666',0,['righteousness','righteous','justice','just']),
('H3519',0,['glorious','glory','honour','honor','riches','wealth','abundance']),
('H8451',0,['instruction','teaching','laws','law']),
('H1288',0,['blessings','blessing','blessest','blesseth','blessed','blesses','bless','kneel','kneeled','knelt']),
('H6918',0,['Holy One','holy','saints','saint']),
('H0160',0,['love','loved']),
('H2580',0,['favour','favor','grace','gracious','charm','pleasant','precious']),
('H3444',0,['salvation','deliverance','saving','victory','help','health','welfare']),
('H1285',0,['covenant','league','confederacy','treaty']),
('H4899',0,['anointed','Messiah']),
('H1350A',1,['kinsman-redeemer','near kinsman','redeemer','redeemed','redeems','redeem','avenger','kinsman','relative','ransomed']),
('H0543',0,['Amen','amen']),
('H5542',0,['Selah']),
('G0026',1,['love feasts','feasts of charity','love','charity','beloved']),
('G0025',1,['loveth','lovest','loving','loved','loves','love','beloved']),
('G5368',1,['loveth','lovest','loved','loves','love','kissed','kiss']),
('G5485',1,['grace','favour','favor','thanks','thank','gracious','pleasure','benefit','gift']),
('G4102',1,['faithfulness','faith','belief','assurance','fidelity']),
('G4100',1,['believeth','believing','believers','believed','believes','believe','trusted','trust','committed','entrusted']),
('G3056',1,['Word','words','word','sayings','saying','message','account','speech','matter','report']),
('G4151',1,['Holy Spirit','Holy Ghost','Spirit','spirit','spirits','Ghost','ghost','wind','breath']),
('G1577',1,['assemblies','assembly','churches','church','congregation']),
('G1343',1,['righteousness']),
('G4991',1,['salvation','saved','deliverance','saving','health']),
('G3341',1,['repentance']),
('G3340',1,['repenteth','repented','repents','repent']),
('G2842',1,['fellowship','communion','sharing','partnership','contribution','distribution','communication','participation']),
('G1680',1,['hope']),
('G1391',1,['glories','glorious','glory','honour','honor','praise','dignities']),
('G1515',1,['peace']),
('G2098',1,['Good News','good news','gospel','Gospel']),
('G3875',1,['Counselor','Comforter','Advocate','Helper']),
('G5590',1,['souls','soul','lives','life','mind','heartily','heart']),
('G4561',1,['fleshly','flesh','carnal','body','human']),
('G0859',1,['forgiveness','remission','release','deliverance','liberty','freedom']),
('G0281',1,['most certainly','Verily','verily','Amen','amen','truly']),
]
def norm(s):  # H2617A / H2617a / {H2617A} -> H2617A
    return s.strip('{}').upper()
lex={}
def strip(t):
    t=re.sub(r'<re>.*?</re>','',t,flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>','',t)).strip()
for f,lang in (('tbesh.txt','H'),('tbesg.txt','G')):
    for line in open(D+f,encoding='utf-8'):
        p=line.rstrip('\n').split('\t')
        if len(p)<8 or not re.match(r'^[HG]\d{4}',p[0]):continue
        k=norm(p[0]); base=k[:5]
        if k in lex: continue
        segs=[x.strip() for x in re.split(r'<br\s*/?>',p[7],flags=re.I)]
        full=strip(re.sub(r'<br\s*/?>',' ; ',p[7],flags=re.I))
        full=re.sub(r'\[in LXX[^\]]*\]','',full)
        full=re.sub(r'(\s*;\s*)+','; ',full).strip(' ;:')
        if lang=='H':
            mean=''
            if 'Selah' in p[6]:
                mean=next((strip(x) for x in segs if 'musical' in x),'')
            if not mean:
                for x in segs:
                    t=strip(x)
                    if not t or t.startswith(':') or t.startswith('§'): continue
                    mean=re.sub(r'^\d+[a-z0-9]*\)\s*','',t); break
        else:
            mean=p[6].split(':')[0].strip()
        lex[k]=dict(o=p[3].strip(),tr=p[4].strip(),g=p[6].split(':')[0].strip(),m=mean[:160],f=full[:700])
        lex.setdefault(base,lex[k])
words=[];idx={}
for i,(sid,ex,terms) in enumerate(W):
    L=lex.get(sid) or lex.get(sid[:5])
    assert L,sid
    words.append([sid[0],L['o'],L['tr'],L['g'],L['m'],terms,0,L['f']]); idx[sid]=i
occ={}
rx=re.compile(r'^([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)[^#\t]*#')
for f in ['t1.txt','t2.txt','t3.txt','t4.txt','t5.txt','t6.txt']:
    for line in open(D+f,encoding='utf-8'):
        m=rx.match(line)
        if not m: continue
        b=BI.get(m.group(1)); c=int(m.group(2)); v=int(m.group(3))
        if b is None or v==0: continue
        p=line.split('\t')
        if b<39:
            ids=re.findall(r'H\d{4}[A-Za-z]?',p[4]) if len(p)>4 else []
        else:
            ids=re.findall(r'G\d{4}[A-Za-z]?',p[3].split('=')[0]) if len(p)>3 else []
        for sidr in ids:
            s=sidr.upper()
            hit=None
            if s in idx and W[idx[s]][1]: hit=idx[s]
            elif s[:5] in idx and not W[idx[s[:5]]][1]: hit=idx[s[:5]]
            elif s[:5] in idx and (s[0]=='G' or len(s)==5): hit=idx[s[:5]]
            if hit is None: continue
            k=f'{b}.{c}'
            occ.setdefault(k,{}).setdefault(str(v),[]).append(hit)
            words[hit][6]+=1
out={'src':'Hebrew and Greek word tags and short meanings from STEPBible.org (Tyndale House, Cambridge), CC BY 4.0. Greek meanings from Abbott-Smith via STEPBible; Hebrew from the brief Strong\'s/BDB lexicon via STEPBible.','w':words,'o':occ}
json.dump(out,open('/home/user/site/orig.json','w'),ensure_ascii=False,separators=(',',':'))
for w in words: print(w[0],w[2],'|',w[3],'|',w[4][:70],'|',w[6],'|',w[7][:90])
print(sum(len(x) for x in occ.values()),'verses')
