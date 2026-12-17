import json, re, collections, math
T='/home/user/data/theo/'; O='/home/user/data/obg/'; N='/home/user/data/ne/'
vs=json.load(open(T+'verses.json')); P=json.load(open(T+'places.json'))
order=[]
for x in vs:
    b=x['fields']['osisRef'].split('.')[0]
    if b not in order: order.append(b)
vref={}
for x in vs:
    b,c,v=x['fields']['osisRef'].split('.'); vref[x['id']]=(order.index(b),int(c),int(v))
A={}
for l in open(O+'ancient.jsonl'):
    a=json.loads(l); A[a['id']]=a
M={}
for l in open(O+'modern.jsonl'):
    m=json.loads(l); M[m['id']]=m
def strip(s): return re.sub(r'<[^>]+>','',s or '').strip()
# ---------- countries for point lookup
C=json.load(open(N+'ne_50m_admin_0_countries.geojson'))['features']
def polys(g):
    if g['type']=='Polygon': return [g['coordinates']]
    if g['type']=='MultiPolygon': return g['coordinates']
    return []
def inring(x,y,r):
    ins=False;n=len(r);j=n-1
    for i in range(n):
        xi,yi=r[i][:2];xj,yj=r[j][:2]
        if (yi>y)!=(yj>y) and x<(xj-xi)*(y-yi)/(yj-yi+1e-12)+xi: ins=not ins
        j=i
    return ins
CP=[(f['properties']['NAME'],polys(f['geometry'])) for f in C]
def country(lon,lat):
    for n,ps in CP:
        for p in ps:
            if inring(lon,lat,p[0]) and not any(inring(lon,lat,h) for h in p[1:]): return n
    # nearest within ~0.3 deg (coastal points)
    best=None;bd=0.09
    for n,ps in CP:
        for p in ps:
            for x,y in p[0][::2]:
                d=(x-lon)**2+(y-lat)**2
                if d<bd: bd=d;best=n
    return best or ''
def conf(ids):
    if not ids: return ('','')
    tts=[max(0,i['score'].get('time_total',0)) for i in ids]; top=tts[0]; tot=sum(tts) or 1
    if top>=800 and top/tot>=.75: return ('Known or very likely','k')
    if top>=300: return ('Likely','l')
    if top>=100: return ('Possible, scholars disagree','p')
    return ('Uncertain','u')
def ident_name(i):
    d=strip(i.get('description'))
    r=(i.get('resolutions') or [{}])[0]
    mb=r.get('modern_basis_id')
    mn=M[mb]['friendly_id'] if mb in M else ''
    if d.startswith('another name for') and mn: d=mn
    return d, mn, r.get('lonlat')
out=[];ch=collections.defaultdict(lambda:collections.defaultdict(list))
STOPW={'the','The','Sea','sea','City','Mount','river','River','Valley','valley','land','Land'}
for q in P:
    f=q['fields']
    refs=sorted({vref[r] for r in f.get('verses',[]) if r in vref})
    if not refs: continue
    lat=f.get('latitude');lon=f.get('longitude')
    ob=(f.get('openBibleUri') or '').rsplit('/',1)[-1]
    a=A.get(ob)
    today='';alts=[];cl=('','');kind=(f.get('featureType') or '').lower()
    if a:
        ids=[i for i in a['identifications'] if i['score'].get('time_total',0)>0] or a['identifications'][:1]
        cl=conf(ids)
        if ids:
            d,mn,ll=ident_name(ids[0]); today=d
            if ll and not (cl[1]=='k' and lat):
                lo,la=map(float,ll.split(',')); lon,lat=lo,la
            for i in ids[1:4]:
                d2,_,_=ident_name(i)
                if d2 and d2!=today: alts.append(d2)
        if not kind and a.get('types'): kind=a['types'][0]
    if not lat: continue
    lat=float(lat);lon=float(lon)
    if not cl[0]:
        pr=f.get('precision') or ''
        cl=('Known or very likely','k') if pr=='Precise' else ('Approximate','p') if pr else ('Location as usually shown','l')
    today=re.sub(r' \d+\b','',today); alts=[re.sub(r' \d+\b','',x) for x in alts]
    if kind=='region': today=''
    if today==f['displayTitle']: today=''
    forms=[]
    for n in [f.get('kjvName'),f.get('esvName'),re.sub(r'\s*\(.*\)$','',f['displayTitle'])]+[x.strip() for x in (f.get('aliases') or '').split(',')]:
        if n and n not in forms and n not in STOPW and n[0].isupper(): forms.append(n)
    dt=f.get('dictText') or ''
    if isinstance(dt,list): dt=dt[0] if dt else ''
    note=strip(re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',dt))
    note=re.sub(r'\s+',' ',note)
    cut=None
    for m in re.finditer(r'\.\s+(?=[A-Z“"])',note):
        if m.start()<30: continue
        w=re.search(r'(\S+)$',note[:m.start()]).group(1)
        if re.fullmatch(r'[A-Z1-3][A-Za-z]{0,5}|[A-Z]\.[A-Z]|\d+|[ivx]+',w.strip('(')): continue
        cut=m.start()+1;break
    note=note[:cut] if cut and cut<=320 else note[:260].rsplit(' ',1)[0]+'…'
    if note.count('(')>note.count(')'): note=note[:note.rfind('(')].rstrip(' ,;')+'.'
    ct=country(lon,lat)
    if ct=='Palestine': ct='Gaza Strip' if lon<34.6 else 'West Bank'
    if f['displayTitle']=='Jerusalem' or (ct in ('Israel','West Bank') and 31.74<lat<31.81 and 35.17<lon<35.26): ct='Jerusalem area (Israel and the West Bank; status disputed)'
    i=len(out)
    for b,c,v in refs: ch[f'{b}.{c}'][i].append(v)
    out.append([f['displayTitle'],kind,round(lat,4),round(lon,4),today,ct,cl[0],cl[1],alts,note,len(refs),[f'{a}.{b}.{c}' for a,b,c in refs[:12]],forms,ob])
# ---------- basemap
X0,X1,Y0,Y1=-12,62,8,50
K=math.cos(math.radians(32))
def clip(ring):
    def ce(pts,inside,inter):
        res=[]
        for i in range(len(pts)):
            cur=pts[i];prev=pts[i-1]
            if inside(cur):
                if not inside(prev): res.append(inter(prev,cur))
                res.append(cur)
            elif inside(prev): res.append(inter(prev,cur))
        return res
    def ix(x):
        return lambda p,q:(x,p[1]+(q[1]-p[1])*(x-p[0])/((q[0]-p[0]) or 1e-12))
    def iy(y):
        return lambda p,q:(p[0]+(q[0]-p[0])*(y-p[1])/((q[1]-p[1]) or 1e-12),y)
    pts=[tuple(p[:2]) for p in ring]
    for ins,it in ((lambda p:p[0]>=X0,ix(X0)),(lambda p:p[0]<=X1,ix(X1)),(lambda p:p[1]>=Y0,iy(Y0)),(lambda p:p[1]<=Y1,iy(Y1))):
        if not pts: break
        pts=ce(pts,ins,it)
    return pts
def dp(pts,tol):
    if len(pts)<3: return pts
    a=pts[0];b=pts[-1];dm=0;ix_=0
    for i in range(1,len(pts)-1):
        p=pts[i]
        dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy) or 1e-12
        d=abs(dy*p[0]-dx*p[1]+b[0]*a[1]-b[1]*a[0])/L
        if d>dm: dm=d;ix_=i
    if dm>tol: return dp(pts[:ix_+1],tol)[:-1]+dp(pts[ix_:],tol)
    return [a,b]
def pathd(rings,closed=True,tol=.02):
    s=[]
    for r in rings:
        r=dp(r,tol)
        if len(r)<(3 if closed else 2): continue
        s.append('M'+' '.join(f'{round(x*K,2)} {round(-y,2)}' for x,y in r)+('Z' if closed else ''))
    return ''.join(s).replace('.00 ',' ').replace(' -',' -')
cs=[]
for f in C:
    rings=[]
    for p in polys(f['geometry']):
        r=clip(p[0])
        if len(r)>=3: rings.append(r)
    if not rings: continue
    pr=f['properties']
    lx,ly=pr['LABEL_X'],pr['LABEL_Y']
    cs.append([{'Palestine':'Palestinian territories'}.get(pr['NAME'],pr['NAME']),round(lx*K,2),round(-ly,2),pathd(rings),pr['MAPCOLOR7']])
lk=[]
for f in json.load(open(N+'ne_10m_lakes.geojson'))['features']:
    for p in polys(f['geometry']):
        r=clip(p[0])
        if len(r)>=3:
            xs=[x for x,y in r];ys=[y for x,y in r]
            if (max(xs)-min(xs))*(max(ys)-min(ys))>0.004: lk.append(pathd([r],tol=.005))
rv=[]
for f in json.load(open(N+'ne_50m_rivers_lake_centerlines.geojson'))['features']:
    g=f['geometry'];ls=[g['coordinates']] if g['type']=='LineString' else g['coordinates']
    for l in ls:
        l=[tuple(p[:2]) for p in l if X0<=p[0]<=X1 and Y0<=p[1]<=Y1]
        if len(l)>=2: rv.append(pathd([l],False,.01))
json.dump({'src':'Places: Theographic Bible Metadata (CC BY-SA 4.0) and OpenBible.info Bible Geocoding Data (CC BY 4.0). Map: Natural Earth (public domain).','k':round(K,4),'p':out,'ch':ch},open('/home/user/site/places.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({'k':round(K,4),'c':cs,'l':lk,'r':rv},open('/home/user/site/map.json','w'),separators=(',',':'))
print(len(out),'places;',len(cs),'countries',len(lk),'lakes',len(rv),'rivers')
for row in out:
    if row[0] in ('Bethlehem','Moab','Ur','Emmaus','Ai','Sodom','Capernaum','Mount Sinai','Tarshish','Jerusalem','Nineveh','Rome','Corinth','Babylon','Goshen'):
        print(row[:10])
