F='/home/user/site/index.html'
s=open(F).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:90]); s=s.replace(a,b)

# ---------- CSS ----------
rep("""#dlook{position:fixed;left:50%;transform:translateX(-50%);bottom:84px;z-index:30;display:none;box-shadow:0 4px 16px rgba(0,0,0,.3)}#dlook.show{display:inline-flex}""",
"""#wmenu{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(80px + var(--sab,0px));z-index:30;display:none;flex-direction:column;gap:6px;align-items:center;background:var(--bar);color:var(--barink);border-radius:16px;padding:8px;box-shadow:0 6px 22px rgba(0,0,0,.35);max-width:calc(100vw - 16px)}
#wmenu.show{display:flex}#wmenu .wword{font-weight:700;font-size:15px;opacity:.9;max-width:80vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#wmenu .wrow{display:flex;flex-wrap:wrap;gap:6px;justify-content:center}
#wmenu .wrow button{background:color-mix(in srgb,var(--barink) 14%,transparent);color:var(--barink);border:0;border-radius:10px;padding:9px 11px;font-weight:700;font-size:15px;min-height:42px}
#wmenu .wrow button:disabled{opacity:.4}
#wmenu .wsw button{width:42px;height:42px;padding:0;border:2px solid color-mix(in srgb,var(--barink) 50%,transparent)}
.ilw{display:flex;flex-wrap:wrap;gap:8px}
.ilw button{display:flex;flex-direction:column;align-items:center;min-width:64px;padding:8px 10px;border:1px solid var(--line);border-radius:12px;background:var(--panel);color:var(--ink);text-align:center}
.ilw button.hit{border:2px solid var(--accent);background:color-mix(in srgb,var(--accent) 12%,var(--bg))}
.ilw .io{font-size:24px;line-height:1.3;font-family:'SBL Hebrew','Ezra SIL','Noto Serif Hebrew','Times New Roman',serif}.ilw .it{font-size:13px;color:var(--muted)}.ilw .ig{font-size:15px;font-weight:700}
.ilw.he{direction:rtl}.ilw.he button{direction:ltr}
.ilmean{margin:12px 0;padding:10px 12px;border-left:4px solid var(--accent);background:var(--panel);border-radius:0 10px 10px 0}
.latv{font-style:italic;line-height:1.6;margin:6px 0}
.latx{font-size:14px;color:var(--muted)}
.phs{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.ph{position:relative;width:120px;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:var(--panel)}
.ph img,.ph svg{display:block;width:100%;height:auto}.ph svg{position:absolute;left:0;top:0;height:100%}
.ph .phb{display:flex;flex-direction:column;gap:4px;padding:6px}
.ph .phb button{font-size:14px;padding:6px;min-height:36px}
.nph{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}.nph .ph{width:96px;cursor:pointer}
#dphoto{width:100%;max-width:100%;height:100%;max-height:100%;border-radius:0;margin:0}
#dphoto .db{padding:8px}
#phwrap{position:relative;margin:0 auto;max-width:1000px}
#phwrap img{display:block;width:100%;height:auto;user-select:none;-webkit-user-select:none;pointer-events:none}
#phcv{position:absolute;left:0;top:0;width:100%;height:100%;touch-action:pan-y}#phcv.draw{touch-action:none}
.phbar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:8px}
.phbar .sw button{width:38px;height:38px}""")

# ---------- HTML ----------
rep("""    <button class="btn pri" id="dlook"></button>""",
"""    <div id="wmenu" role="toolbar" aria-label="Word menu"><div class="wword" id="wword"></div>
      <div class="wrow" id="wmain"><button data-w="note">Add note</button><button data-w="hl">Highlight</button><button data-w="look">Look up</button><button data-w="orig">Hebrew/Greek</button><button data-w="lat">Latin</button><button data-w="fam">Family line</button></div>
      <div class="wrow wsw hide" id="wsw"><button data-wc="y" aria-label="Yellow" style="background:#f7d84a"></button><button data-wc="g" aria-label="Green" style="background:#7ed37e"></button><button data-wc="b" aria-label="Blue" style="background:#7fb6ff"></button><button data-wc="p" aria-label="Pink" style="background:#f59ac2"></button><button data-wc="o" aria-label="Orange" style="background:#ffb066"></button><button data-wc="" style="width:auto;padding:0 10px;background:transparent;color:var(--barink)">Clear</button></div></div>""")
rep("""<dialog id="ddict" aria-label="Bible dictionary">""",
"""<dialog id="dil" aria-label="Hebrew and Greek"><div class="dh"><h3 id="ilname" style="flex:1">Word by word</h3><button class="x" data-close aria-label="Close"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><div class="db" id="ilbody"></div></dialog>
<dialog id="dlat" aria-label="Latin"><div class="dh"><h3 id="latname" style="flex:1">Latin</h3><button class="x" data-close aria-label="Close"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><div class="db" id="latbody"></div></dialog>
<dialog id="dphoto" aria-label="Sermon notes page"><div class="dh"><h3 style="flex:1">Write on the page</h3><button class="btn pri" id="phdone">Done</button></div><div class="db">
  <div class="phbar"><div class="sw" id="phcol"><button type="button" data-pc="#1d1a19" class="on" aria-label="Black ink" style="background:#1d1a19"></button><button type="button" data-pc="#1f5fbf" aria-label="Blue ink" style="background:#1f5fbf"></button><button type="button" data-pc="#b3261e" aria-label="Red ink" style="background:#b3261e"></button><button type="button" data-pc="hl" aria-label="Yellow highlighter" style="background:#f7d84a"></button></div>
    <button type="button" class="btn" id="phundo">Undo</button><button type="button" class="btn" id="phzoom">Bigger</button><label class="row small" style="gap:6px"><input type="checkbox" id="phfinger" style="width:22px;height:22px"> Finger draws</label></div>
  <div id="phwrap"><img id="phimg" alt="Photo of the printed sermon notes"><canvas id="phcv" aria-label="Write on the page with your pen"></canvas></div>
  <p class="small">Write with your pen. Your finger scrolls, unless you tick Finger draws.</p></div></dialog>
<dialog id="ddict" aria-label="Bible dictionary">""")
rep("""<div id="vorig"></div><div id="vdict"></div>""","""<div id="vorig"></div><div id="vil"></div><div id="vlat"></div><div id="vdict"></div>""")
# photo button beside pen in note editor
rep("""<svg class="i" viewBox="0 0 24 24"><path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/></svg> Write with pen</button></div>""",
"""<svg class="i" viewBox="0 0 24 24"><path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/></svg> Write with pen</button><button type="button" class="btn" id="nphotob"><svg class="i" viewBox="0 0 24 24"><path d="M4 7h3l2-3h6l2 3h3v13H4z"/><circle cx="12" cy="13" r="4"/></svg> Add photo of printed notes</button><input type="file" id="nphotof" accept="image/*" capture="environment" class="hide"></div>
    <div class="phs" id="nphotos"></div><p class="small hide" id="nphmsg"></p>""")

# ---------- Latin and second column ----------
rep("""const TR={WEB:{n:'World English Bible',f:'web.json',size:4118129},KJV:{n:'King James Version',f:'kjv.json',size:4253520}};""",
"""const TR={WEB:{n:'World English Bible',f:'web.json',size:4118129},KJV:{n:'King James Version',f:'kjv.json',size:4253520},VUL:{n:'Latin Vulgate',f:'vul.json',size:3599616,second:true}};
const TRS={WEB:'WEB',KJV:'KJV',VUL:'Latin'};""")
rep("""const other=()=>set.tr==='KJV'?'WEB':'KJV';""","""const other=()=>{const t=set.tr2;return t&&t!==set.tr&&TR[t]?t:(set.tr==='KJV'?'WEB':'KJV')};""")
rep("""  const need=[id];if(side)need.push(id==='KJV'?'WEB':'KJV');""","""  const need=[id];if(side)need.push(set.tr2&&set.tr2!==id&&TR[set.tr2]?set.tr2:(id==='KJV'?'WEB':'KJV'));""")
rep("""if(!TR[set.tr])set.tr='WEB';""","""if(!TR[set.tr]||TR[set.tr].second)set.tr='WEB';""")
rep("""function trChips(){return '<span class="lbl">Bible version</span><div class="chips" id="ptr">'+Object.keys(TR).map(""","""function trChips(){return '<span class="lbl">Bible version</span><div class="chips" id="ptr">'+Object.keys(TR).filter(k=>!TR[k].second).map(""")
rep("""<button data-side-off="1">Back to one Bible</button></div>""","""<button data-side-off="1">Back to one Bible</button></div><div class="chips" style="margin:6px 0 0">'+Object.keys(TR).filter(k=>k!==set.tr).map(k=>'<button class="chip'+(other()===k?' on':'')+'" data-tr2="'+k+'">Beside it: '+(k==='VUL'?'Latin':TR[k].n)+'</button>').join('')+'</div>""")
rep("""<div class="c2"><span class="tr2">'+other()+' </span>'+fmt(o)+'</div></div>'}""","""<div class="c2"><span class="tr2">'+TRS[other()]+' </span>'+(o?fmt(o):other()==='VUL'&&t?'<span class="latx">(The Latin joins this to the verse before.)</span>':'')+'</div></div>'}""")
rep("""  if(e.target.closest('[data-side-off]')){setTr(set.tr,false)}});""","""  if(e.target.closest('[data-side-off]')){setTr(set.tr,false);return}
  const t2=e.target.closest('[data-tr2]');if(t2){set.tr2=t2.dataset.tr2;saveSet();setTr(set.tr,true)}});""")

# verse sheet hooks
rep("""showDictV(b,c,v);""","""showDictV(b,c,v);showIlV(b,c,v);showLatV(b,c,v);""")

JS=r"""
/* ---------- every Hebrew and Greek word (STEPBible) ---------- */
const IL={},LEX={d:null,p:null};
function getIl(b){if(IL[b])return Promise.resolve(IL[b]);const k='il1:'+b;
  return idbGet(k).then(d=>d||fetch('il/'+b+'.json').then(r=>{if(!r.ok)throw new Error('HTTP '+r.status);return r.json()}).then(d=>{idbPut(k,d);return d})).then(d=>IL[b]=d)}
function getLex(){if(LEX.d)return Promise.resolve(LEX.d);if(LEX.p)return LEX.p;
  LEX.p=idbGet('lex1').then(d=>d||fetch('lex.json').then(r=>{if(!r.ok)throw new Error('HTTP '+r.status);return r.json()}).then(d=>{idbPut('lex1',d);return d})).then(d=>LEX.d=d);LEX.p.catch(()=>{LEX.p=null});return LEX.p}
const ilClean=g=>String(g||'').replace(/<[^>]*>/g,'').replace(/[\[\]]/g,'').replace(/[.,;:!?]+$/,'').trim();
function ilHits(words,w){if(!w)return new Set();const st=w.toLowerCase().replace(/[^a-z\s-]/g,'').split(/\s+/).filter(x=>x.length>2&&!DSTOP.has(x)).map(x=>x.replace(/(ing|ed|es|s|eth|est)$/,''));const out=new Set();
  if(!st.length)return out;words.forEach((x,i)=>{const g=ilClean(x[2]).toLowerCase();if(st.some(s=>s.length>2&&g.split(/[\s-]+/).some(gw=>gw.startsWith(s)||s.startsWith(gw.replace(/(ing|ed|es|s)$/,''))&&gw.length>2)))out.add(i)});return out}
function openIl(b,c,v,word){Promise.all([getIl(b),getLex()]).then(([d,L])=>{const ws=d[c+'.'+v]||[];const he=b<39;
  $('#ilname').textContent=(he?'Hebrew':'Greek')+', word by word · '+refStr(b,c,v);
  if(!ws.length){$('#ilbody').innerHTML='<p>No word-by-word text for this verse.</p>';openDlg($('#dil'));return}
  const hits=ilHits(ws,word);
  let h='<p class="small">'+(he?'Hebrew reads right to left, so the first word is on the right. ':'')+'Tap a word to see what it means.'+(word&&hits.size?' The words that match “'+esc(word)+'” are outlined.':word?' No word here clearly matches “'+esc(word)+'”, so look through them all.':'')+'</p>';
  h+='<div class="ilw'+(he?' he':'')+'">'+ws.map((x,i)=>'<button data-ilw="'+i+'" class="'+(hits.has(i)?'hit':'')+'"><span class="io" lang="'+(he?'he':'el')+'">'+esc(x[0])+'</span><span class="it">'+esc(x[1])+'</span><span class="ig">'+esc(ilClean(x[2])||'·')+'</span></button>').join('')+'</div><div id="ilm"></div>';
  h+='<p class="small" style="margin-top:12px">English verse: '+esc(verseText(b,c,v).replace(/\n/g,' '))+'</p><p class="psrc">'+esc(L.src)+'</p>';
  $('#ilbody').innerHTML=h;$('#ilbody').dataset.ref=b+'.'+c+'.'+v;openDlg($('#dil'));$('#ilbody').scrollTop=0;
  const first=[...hits][0];if(first!=null)ilShow(first)}).catch(()=>toast('The Hebrew and Greek words need the internet the first time for each book.',5000))}
function ilShow(i){const [b,c,v]=$('#ilbody').dataset.ref.split('.').map(Number);const x=(IL[b][c+'.'+v]||[])[i];if(!x)return;const L=LEX.d.l[x[3]];
  $$('#ilbody .ilw button').forEach((bt,j)=>bt.classList.toggle('on',j===i));
  $('#ilm').innerHTML='<div class="ilmean"><div class="io" style="font-size:28px" lang="'+(b<39?'he':'el')+'">'+esc(x[0])+'</div><b>'+esc(x[1])+'</b> · here: “'+esc(ilClean(x[2]))+'”'+
    (L?'<p style="margin:8px 0 0">Dictionary form <b>'+esc(L[0])+'</b> ('+esc(L[1])+'): '+esc(L[2])+(L[3]&&L[3]!==L[2]?'. '+esc(L[3]):'')+'</p><p class="small">Strong’s number '+esc(x[3].replace(/^([HG])0*/,'$1'))+'</p>':'')+'</div>'}
document.addEventListener('click',e=>{const t=e.target.closest('[data-ilw]');if(t){ilShow(+t.dataset.ilw);return}
  const o=e.target.closest('[data-ilopen]');if(o){const [b,c,v]=o.dataset.ilopen.split('.').map(Number);openIl(b,c,v,null);return}
  const l=e.target.closest('[data-latopen]');if(l){const [b,c,v,e2]=l.dataset.latopen.split('.').map(Number);openLat(b,c,v,e2||v);return}});
function showIlV(b,c,v){$('#vil').innerHTML='<span class="lbl">Original language</span><button class="btn" data-ilopen="'+b+'.'+c+'.'+v+'" style="width:100%">See every '+(b<39?'Hebrew':'Greek')+' word in this verse</button>'}

/* ---------- Latin (Clementine Vulgate) ---------- */
function latText(b,c,v){const L=BIBLES.VUL;return L&&L.books[b]&&(L.books[b].c[c-1]||[])[v-1]||''}
function latUnsure(b,c){const L=BIBLES.VUL;return !!(L&&L.x&&L.x.includes(b+'.'+c))}
function showLatV(b,c,v){const el=$('#vlat');el.innerHTML='';getText('VUL').then(()=>{if(selV!==v||pos.b!==b||pos.c!==c)return;const t=latText(b,c,v);
  el.innerHTML='<span class="lbl">Latin (Vulgate)</span><p class="latv" lang="la">'+(t?esc(t):'<span class="latx">The Latin joins this to the verse before.</span>')+'</p>'+(latUnsure(b,c)?'<p class="latx">The Latin Bible numbers the verses in this chapter a little differently, so this may be a verse off.</p>':'')}).catch(()=>{})}
function openLat(b,c,v,e){getText('VUL').then(()=>{$('#latname').textContent='Latin · '+refStr(b,c,v)+(e>v?'-'+e:'');let h='';
  for(let i=v;i<=e;i++){const t=latText(b,c,i);h+='<p><b>'+i+'</b> <span class="latv" lang="la">'+(t?esc(t):'<span class="latx">(joined to the verse before)</span>')+'</span><br><span class="small">'+esc(verseText(b,c,i).replace(/\n/g,' '))+'</span></p>'}
  if(latUnsure(b,c))h+='<p class="latx">The Latin Bible numbers the verses in this chapter a little differently, so a verse may be off by one.</p>';
  h+='<button class="btn" data-tr2go="1" style="width:100%">Read the whole chapter with Latin beside it</button><p class="psrc">'+esc(BIBLES.VUL.src)+'</p>';
  $('#latbody').innerHTML=h;openDlg($('#dlat'))}).catch(()=>toast('The Latin Bible needs the internet the first time.',5000))}
document.addEventListener('click',e=>{if(e.target.closest('[data-tr2go]')){$('#dlat').close();set.tr2='VUL';saveSet();setTr(set.tr,true)}});

/* ---------- word menu: select words in the Bible text ---------- */
let wSel=null;
function wInfo(){const sel=document.getSelection();if(!sel||!sel.rangeCount)return null;const t=sel.toString().trim();if(!t||t.length>120)return null;
  const r=sel.getRangeAt(0);if(!$('#text').contains(r.commonAncestorContainer))return null;
  const vel=n=>{n=n.nodeType===3?n.parentElement:n;return n&&n.closest&&n.closest('.v[data-v]')};
  let a=vel(r.startContainer),z=vel(r.endContainer);if(!a&&!z)return null;a=a||z;z=z||a;
  const s=+a.dataset.v,e=+z.dataset.v;const pn=(r.startContainer.nodeType===3?r.startContainer.parentElement:r.startContainer).closest('.pn');
  let pid=pn?+pn.dataset.p:null;
  if(pid==null&&PEO&&PEO.ch[pos.b+'.'+pos.c]){const lw=t.toLowerCase().replace(/[^a-z\s-]/g,'').trim();PEO.ch[pos.b+'.'+pos.c].forEach(([q,...vv])=>{if(pid==null&&vv.some(x=>x>=Math.min(s,e)&&x<=Math.max(s,e))&&[PEO.p[q][0],...PEO.p[q][9]].some(f=>f.toLowerCase()===lw))pid=q})}
  return{t,s:Math.min(s,e),e:Math.max(s,e),pid}}
document.addEventListener('selectionchange',()=>{const m=$('#wmenu');const i=wInfo();
  if(!i){if(!m.matches(':hover'))m.classList.remove('show');wSel=null;return}
  wSel=i;$('#wword').textContent='“'+(i.t.length>40?i.t.slice(0,40)+'…':i.t)+'”'+(i.e>i.s?' · verses '+i.s+'-'+i.e:'');
  $('#wmain [data-w="fam"]').disabled=i.pid==null;$('#wmain [data-w="look"]').disabled=i.t.split(/\s+/).length>4;
  $('#wmain').classList.remove('hide');$('#wsw').classList.add('hide');m.classList.add('show')});
$('#wmenu').addEventListener('pointerdown',e=>e.preventDefault());
function wClose(){$('#wmenu').classList.remove('show');try{document.getSelection().removeAllRanges()}catch(_){}}
$('#wmenu').addEventListener('click',e=>{const i=wSel;if(!i)return;const b=pos.b,c=pos.c;
  const sw=e.target.closest('[data-wc]');if(sw){const col=sw.dataset.wc;for(let v=i.s;v<=i.e;v++){const k=key(b,c,v);if(col)hl[k]=col;else delete hl[k];
      const el=$('#text .v[data-v="'+v+'"]');if(el){el.classList.remove('h-y','h-g','h-b','h-p','h-o');if(col)el.classList.add('h-'+col)}}
    save('cb.hl',hl);wClose();toast((col?'Highlighted ':'Cleared ')+refStr(b,c,i.s)+(i.e>i.s?'-'+i.e:''));return}
  const bt=e.target.closest('[data-w]');if(!bt)return;const w=bt.dataset.w;
  if(w==='hl'){$('#wmain').classList.add('hide');$('#wsw').classList.remove('hide');return}
  wClose();
  if(w==='note'){openNote(null,{b,c,v:i.s,e:i.e});setTimeout(()=>{const ta=$('#ntext');if(!ta.value)ta.value='“'+i.t+'” ';ta.focus();ta.setSelectionRange(ta.value.length,ta.value.length)},80)}
  else if(w==='look'){getDict().then(()=>{let k=dFind(i.t);if(k<0)i.t.split(/\s+/).some(x=>(k=DSTOP.has(x.toLowerCase())?-1:dFind(x))>=0);
    if(k>=0)openDict(k);else toast('No dictionary entry for “'+i.t+'”. Try the topic search for ideas.',4000)}).catch(()=>toast('The Bible dictionary needs the internet the first time.',5000))}
  else if(w==='orig')openIl(b,c,i.s,i.t);
  else if(w==='lat')openLat(b,c,i.s,i.e);
  else if(w==='fam'&&i.pid!=null)openPerson(i.pid)});

/* ---------- sermon note photos ---------- */
let nPh=[];
const phKey=id=>'ph:'+id;
function phGet(id){return idbGet(phKey(id))}
function phPut(id,v){return idbPut(phKey(id),v)}
function phShrink(file){return new Promise((res,rej)=>{const url=URL.createObjectURL(file),im=new Image();im.onload=()=>{const M=1800,k=Math.min(1,M/Math.max(im.width,im.height)),w=Math.round(im.width*k),h=Math.round(im.height*k);
  const cv=document.createElement('canvas');cv.width=w;cv.height=h;const x=cv.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,w,h);x.drawImage(im,0,0,w,h);URL.revokeObjectURL(url);res({img:cv.toDataURL('image/jpeg',.82),w,h,ink:[]})};im.onerror=()=>{URL.revokeObjectURL(url);rej(new Error('bad image'))};im.src=url})}
function phInkSvg(p){if(!p.ink||!p.ink.length)return '';return '<svg viewBox="0 0 '+p.w+' '+p.h+'" preserveAspectRatio="none">'+p.ink.map(st=>{const c=st.c==='hl'?'rgba(247,216,74,.45)':st.c,lw=(st.c==='hl'?st.w*4:st.w)*p.w/1000;
  return st.p.length<2?'<circle cx="'+st.p[0][0]+'" cy="'+st.p[0][1]+'" r="'+lw+'" fill="'+c+'"/>':'<path d="M'+st.p.map(q=>q[0]+' '+q[1]).join('L')+'" fill="none" stroke="'+c+'" stroke-width="'+lw+'" stroke-linecap="round" stroke-linejoin="round"/>'}).join('')+'</svg>'}
function phRenderEditor(){const el=$('#nphotos');if(!nPh.length){el.innerHTML='';return}
  Promise.all(nPh.map(id=>phGet(id).then(p=>[id,p]))).then(L=>{el.innerHTML=L.filter(x=>x[1]).map(([id,p])=>'<div class="ph"><div style="position:relative"><img src="'+p.img+'" alt="Photo of printed notes">'+phInkSvg(p)+'</div><div class="phb"><button type="button" class="btn" data-phw="'+id+'">Write on it</button><button type="button" class="btn" data-pht="'+id+'">Turn into text</button><button type="button" class="btn" data-phx="'+id+'">Remove</button></div></div>').join('')})}
$('#nphotob').onclick=()=>$('#nphotof').click();
$('#nphotof').onchange=async e=>{const f=e.target.files&&e.target.files[0];e.target.value='';if(!f)return;
  try{const p=await phShrink(f);const id='p'+Date.now().toString(36)+Math.random().toString(36).slice(2,5);await phPut(id,p);nPh.push(id);phRenderEditor();
    if(nk!=='sermon'){}toast('Photo added. Tap Write on it, or Turn into text.',4000)}catch(_){toast('That photo could not be opened. Try taking it again.',4000)}};
const PHX={id:null,t:0};
$('#nphotos').addEventListener('click',e=>{const w=e.target.closest('[data-phw]'),t=e.target.closest('[data-pht]'),x=e.target.closest('[data-phx]');
  if(w)phOpen(w.dataset.phw);
  else if(t)phOcr(t.dataset.pht,t);
  else if(x){const id=x.dataset.phx;if(PHX.id!==id||Date.now()-PHX.t>4000){PHX.id=id;PHX.t=Date.now();x.textContent='Tap again';return}nPh=nPh.filter(q=>q!==id);phRenderEditor()}});
/* page to write on */
const PG={id:null,p:null,cur:null,col:'#1d1a19',zoom:1,undo:[]};
function phOpen(id){phGet(id).then(p=>{if(!p)return;PG.id=id;PG.p=p;PG.undo=[];PG.zoom=1;$('#phwrap').style.maxWidth='1000px';$('#phzoom').textContent='Bigger';
  $('#phimg').src=p.img;openDlg($('#dphoto'));requestAnimationFrame(phSize)})}
function phSize(){const cv=$('#phcv'),r=$('#phwrap').getBoundingClientRect(),dpr=window.devicePixelRatio||1;if(!PG.p||!r.width)return;cv.width=Math.round(r.width*dpr);cv.height=Math.round(r.width*PG.p.h/PG.p.w*dpr);phDraw()}
function phDraw(){const cv=$('#phcv'),x=cv.getContext('2d'),k=cv.width/PG.p.w;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,cv.width,cv.height);x.lineCap=x.lineJoin='round';
  const all=PG.p.ink.concat(PG.cur?[PG.cur]:[]);[...all.filter(s=>s.c==='hl'),...all.filter(s=>s.c!=='hl')].forEach(st=>{const lw=(st.c==='hl'?st.w*4:st.w)*PG.p.w/1000*k;x.strokeStyle=x.fillStyle=st.c==='hl'?'rgba(247,216,74,.45)':st.c;x.lineWidth=lw;
    if(st.p.length<2){x.beginPath();x.arc(st.p[0][0]*k,st.p[0][1]*k,lw/2,0,7);x.fill();return}x.beginPath();x.moveTo(st.p[0][0]*k,st.p[0][1]*k);st.p.forEach(q=>x.lineTo(q[0]*k,q[1]*k));x.stroke()})}
function phPt(e){const r=$('#phcv').getBoundingClientRect(),k=PG.p.w/r.width;return [Math.round((e.clientX-r.left)*k),Math.round((e.clientY-r.top)*k)]}
(()=>{const cv=$('#phcv');const ok=e=>e.pointerType==='pen'||e.pointerType==='mouse'||$('#phfinger').checked;
  cv.addEventListener('pointerdown',e=>{if(!PG.p||!ok(e))return;e.preventDefault();cv.setPointerCapture(e.pointerId);PG.cur={c:PG.col,w:PG.col==='hl'?4:2.4,p:[phPt(e)]};phDraw()});
  cv.addEventListener('pointermove',e=>{if(!PG.cur)return;e.preventDefault();const ev=e.getCoalescedEvents?e.getCoalescedEvents():[e];ev.forEach(q=>PG.cur.p.push(phPt(q)));phDraw()});
  const up=()=>{if(!PG.cur)return;PG.p.ink.push(PG.cur);PG.undo.push(1);PG.cur=null;phDraw()};cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
  $('#phfinger').onchange=e=>cv.classList.toggle('draw',e.target.checked);
  cv.addEventListener('pointerover',e=>{if(e.pointerType==='pen')cv.classList.add('draw')});cv.addEventListener('pointerleave',e=>{if(e.pointerType==='pen'&&!$('#phfinger').checked)cv.classList.remove('draw')});
  window.addEventListener('resize',()=>{if($('#dphoto').open)phSize()})})();
$('#phcol').addEventListener('click',e=>{const t=e.target.closest('[data-pc]');if(!t)return;PG.col=t.dataset.pc;$$('#phcol button').forEach(x=>x.classList.toggle('on',x===t))});
$('#phundo').onclick=()=>{if(PG.p&&PG.p.ink.length){PG.p.ink.pop();phDraw()}};
$('#phzoom').onclick=()=>{PG.zoom=PG.zoom===1?2:1;$('#phwrap').style.maxWidth=PG.zoom===1?'1000px':'2000px';$('#phwrap').style.width=PG.zoom===1?'':'200%';$('#phzoom').textContent=PG.zoom===1?'Bigger':'Smaller';requestAnimationFrame(phSize)};
$('#phdone').onclick=()=>{if(PG.p)phPut(PG.id,PG.p).then(()=>{phRenderEditor();refreshNotePhotos()});$('#dphoto').close()};
$('#dphoto').addEventListener('close',()=>{if(PG.p)phPut(PG.id,PG.p)});
/* turn a photo into text, on the device (Tesseract OCR) */
let OCR=null;
function ocrLoad(){if(OCR)return OCR;OCR=new Promise((res,rej)=>{if(window.Tesseract)return res();const sc=document.createElement('script');sc.src='ocr/tesseract.min.js';sc.onload=res;sc.onerror=()=>rej(new Error('load'));document.head.append(sc)})
  .then(()=>{const base=new URL('ocr/',location.href).href;return Tesseract.createWorker('eng',1,{workerPath:base+'worker.min.js',corePath:base,langPath:base,gzip:false,workerBlobURL:false,cacheMethod:'none'})});OCR.catch(()=>{OCR=null});return OCR}
function phOcr(id,btn){const msg=$('#nphmsg');msg.classList.remove('hide');msg.textContent='Reading the words in the photo. The first time takes a minute and needs internet.';btn.disabled=true;
  Promise.all([phGet(id),ocrLoad()]).then(([p,w])=>w.recognize(p.img)).then(r=>{const t=(r.data.text||'').replace(/[ \t]+\n/g,'\n').replace(/\n{3,}/g,'\n\n').trim();
    if(!t){msg.textContent='No words could be read. Try a sharper photo in good light, held straight.';return}
    const ta=$('#ntext');ta.value=(ta.value.trim()?ta.value.trim()+'\n\n':'')+t;msg.textContent='The words from the photo are in your note now. Look them over and fix any mistakes; the reader can mix up some letters.';ta.scrollIntoView({block:'nearest'})})
  .catch(()=>{msg.textContent='The photo could not be turned into text here. You can still write on it with the pen.'}).finally(()=>{btn.disabled=false})}
/* show photo pages on note cards */
function refreshNotePhotos(){$$('.nph[data-phs]').forEach(el=>{const ids=el.dataset.phs.split(',').filter(Boolean);
  Promise.all(ids.map(id=>phGet(id).then(p=>[id,p]))).then(L=>{el.innerHTML=L.filter(x=>x[1]).map(([id,p])=>'<div class="ph" data-phview="'+id+'" role="button" aria-label="Open the photo page"><img src="'+p.img+'" alt="Printed notes">'+phInkSvg(p)+'</div>').join('')})})}
document.addEventListener('click',e=>{const v=e.target.closest('[data-phview]');if(v){e.stopPropagation();phOpen(v.dataset.phview)}},true);
"""
rep("""/* ---------- places and maps ---------- */""",JS+"""
/* ---------- places and maps ---------- */""")

# remove old single look-up button code
old_start=s.index("/* look up selected words in the Bible text */")
old_end=s.index(".catch(()=>toast('The Bible dictionary needs the internet the first time.',5000))};",old_start)+len(".catch(()=>toast('The Bible dictionary needs the internet the first time.',5000))};")
s=s[:old_start]+s[old_end:]

# note editor: photos load and save
rep("""showNoteDlg();inkOpen(n?.ink,n?.inkH);""","""showNoteDlg();inkOpen(n?.ink,n?.inkH);nPh=(n&&n.photos||[]).slice();$('#nphmsg').classList.add('hide');phRenderEditor();""")
rep("""  const text=$('#ntext').value.trim(),hasInk=ink.strokes.length>0;if(!text&&!hasInk){toast('The note is empty');return}""",
"""  const text=$('#ntext').value.trim(),hasInk=ink.strokes.length>0;if(!text&&!hasInk&&!nPh.length){toast('The note is empty');return}""")
rep("""  if(!editing)notes.push(n);save('cb.notes',notes);save('cb.lastkind',nk);""","""  if(nPh.length)n.photos=nPh.slice();else delete n.photos;
  if(!editing)notes.push(n);save('cb.notes',notes);save('cb.lastkind',nk);""")
open(F,'w').write(s);print('ok')
s=open(F).read()
rep("""inkSvg(n)+(n.ans?'<div class="nans">""","""inkSvg(n)+(n.photos&&n.photos.length?'<div class="nph" data-phs="'+esc(n.photos.join(','))+'"></div>':'')+(n.ans?'<div class="nans">""")
rep("""document.addEventListener('click',e=>{const v=e.target.closest('[data-phview]');""","""new MutationObserver(()=>{if(document.querySelector('.nph[data-phs]:empty'))refreshNotePhotos()}).observe(document.body,{childList:true,subtree:true});
document.addEventListener('click',e=>{const v=e.target.closest('[data-phview]');""")
open(F,'w').write(s);print('ok2')
