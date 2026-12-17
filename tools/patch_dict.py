F='/home/user/site/index.html'
s=open(F).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:80]); s=s.replace(a,b)

# CSS
rep(".lbl{display:block;font-weight:700;margin:16px 0 6px}",
""".lbl{display:block;font-weight:700;margin:16px 0 6px}
.dpart{margin:0 0 14px;padding:0 0 12px;border-bottom:1px solid var(--line)}.dpart:last-of-type{border-bottom:0}
.dpart p{margin:0 0 8px;line-height:1.55}.dnum{font-weight:700;color:var(--accent);margin-right:6px}
.dref{background:none;border:0;padding:0;color:var(--accent);font-weight:700;text-decoration:underline;font:inherit;font-weight:700;cursor:pointer}
.dlist{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 4px}
#dlook{position:fixed;left:50%;transform:translateX(-50%);bottom:84px;z-index:30;display:none;box-shadow:0 4px 16px rgba(0,0,0,.3)}#dlook.show{display:inline-flex}
.dwho{border-left:4px solid var(--accent);padding:2px 0 2px 10px;margin:12px 0}""")

# Search page: dictionary button
rep("""      <div id="qres"></div>
    </div></section>""","""      <button class="btn" id="dopen" style="margin-top:4px">Open the Bible dictionary</button>
      <div id="qres"></div>
    </div></section>""")

# floating look-up button next to xback
rep("""    <button class="btn pri" id="xback"></button>""","""    <button class="btn pri" id="xback"></button>
    <button class="btn pri" id="dlook"></button>""")

# dialog
rep("""<dialog id="dplace" aria-label="Place">""","""<dialog id="ddict" aria-label="Bible dictionary"><div class="dh"><h3 id="dname" style="flex:1">Bible dictionary</h3><button class="x" data-close aria-label="Close"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><div class="db" id="dbody"></div></dialog>
<dialog id="dplace" aria-label="Place">""")

# verse sheet section
rep("""<div id="vorig"></div><div id="vxref"></div></div></dialog>""","""<div id="vorig"></div><div id="vdict"></div><div id="vxref"></div></div></dialog>""")
rep("""  showXref(b,c,v);showOrigV(b,c,v);""","""  showXref(b,c,v);showOrigV(b,c,v);showDictV(b,c,v);""")

# search results slot
rep("""out.innerHTML='<div id="qtop"></div>'+(h||""","""out.innerHTML='<div id="qdict"></div><div id="qtop"></div>'+(h||""")
rep("""showTopicHits(q);
}""","""showTopicHits(q);showDictHits(q);
}""")

# settings attribution
rep("""Short notes: Easton's Bible Dictionary (1897, public domain).</p>""","""Short notes: Easton's Bible Dictionary (1897, public domain).</p>
        <p class="small">Bible dictionary: Easton's Bible Dictionary by M. G. Easton (1897, public domain), with the links to people and places from Theographic Bible Metadata (CC BY-SA 4.0). It downloads once, the first time you use it with internet, then works offline.</p>""")

# person card who's-who
rep("""  if(PEO.nt&&PEO.nt[i])h+='<p class="pnote">'+esc(PEO.nt[i])+'</p>';
  h+='<div class="row" style="margin-top:12px;flex-wrap:wrap"><button class="btn pri" data-tree=""",
"""  if(PEO.nt&&PEO.nt[i])h+='<p class="pnote">'+esc(PEO.nt[i])+'</p>';
  h+='<div id="pwho" data-pi="'+i+'"></div>';
  h+='<div class="row" style="margin-top:12px;flex-wrap:wrap"><button class="btn pri" data-tree=""")
rep("""  $('#pbodyp').innerHTML=h;openDlg($('#dperson'))}).catch(""","""  $('#pbodyp').innerHTML=h;openDlg($('#dperson'));whoIs(i)}).catch(""")

# place card read more
rep("""    (r[9]?'<p class="pnote">'+esc(r[9])+' <span class="small">(Easton’s Bible Dictionary)</span></p>':'')+""",
"""    (r[9]?'<p class="pnote">'+esc(r[9])+' <span class="small">(Easton’s Bible Dictionary)</span></p>':'')+'<div id="plwho" data-li="'+i+'"></div>'+""")
rep("""  openDlg($('#dplace'));
  mv={x:""","""  openDlg($('#dplace'));placeMore(i);
  mv={x:""")

JS=r"""
/* ---------- Bible dictionary (Easton's) ---------- */
let DI=null,diLoading=null,dIdx=null,dByP=null,dByL=null,dHeads=null;
function getDict(){if(DI)return Promise.resolve(DI);if(diLoading)return diLoading;
  diLoading=(async()=>{let d=await idbGet('easton1');if(!d||!d.e){const r=await fetch('easton.json');if(!r.ok)throw new Error('HTTP '+r.status);d=await r.json();idbPut('easton1',d)}
    dIdx={};dByP={};dByL={};dHeads=[];d.e.forEach((e,i)=>{const k=e[0].toLowerCase();if(dIdx[k]===undefined)dIdx[k]=i;dHeads.push(k);
      e[1].forEach((p,j)=>{if(p[1]>=0)(dByP[p[1]]=dByP[p[1]]||[]).push([i,j]);if(p[2]>=0)(dByL[p[2]]=dByL[p[2]]||[]).push([i,j])})});return DI=d})();
  diLoading.catch(()=>{diLoading=null});return diLoading}
const DSTOP=new Set('the and of to in a an that is was for his he it with as be by they on not shall i me my you your thou thee thy ye him them their her she which all from unto but have had are were this so said will one there then when who what at or if no our we us also into out up upon came come even man men things thing let made make day may hath did do any more were'.split(' '));
function dFind(w){if(!DI)return -1;w=String(w||'').toLowerCase().replace(/[’']s$/,'').replace(/[^a-z\- ]/g,'').trim();if(w.length<2)return -1;
  const tries=[w,w.replace(/ies$/,'y'),w.replace(/es$/,''),w.replace(/s$/,''),w.replace(/ed$/,''),w.replace(/ed$/,'e'),w.replace(/ing$/,''),w.replace(/ing$/,'e'),w.replace(/eth$/,''),w.replace(/est$/,'')];
  for(const t of tries)if(t.length>1&&dIdx[t]!==undefined)return dIdx[t];return -1}
function dText(t){return t.split(/\n+/).filter(x=>x.trim()).map(par=>'<p>'+par.split(/(\{\{[\d.]+\|[^}]*\}\})/).map(x=>{const m=x.match(/^\{\{([\d.]+)\|([^}]*)\}\}$/);
  if(!m)return esc(x);const [b,c,v]=m[1].split('.').map(Number);return BIBLE.books[b]&&(BIBLE.books[b].c[c-1]||[])[v-1]!==undefined?'<button class="dref" data-xgo="'+b+'.'+c+'.'+v+'">'+esc(m[2])+'</button>':esc(m[2])}).join('')+'</p>').join('')}
function dPlain(t){return t.replace(/\{\{[\d.]+\|([^}]*)\}\}/g,'$1').replace(/\s+/g,' ')}
function openDict(i,part){getDict().then(d=>{const e=d.e[i];$('#dname').textContent=e[0];
  let h=e[1].map((p,j)=>'<div class="dpart" id="dp'+j+'">'+(e[1].length>1?'<span class="dnum">'+(j+1)+'.</span>':'')+dText(p[0])+
    ((p[1]>=0||p[2]>=0)?'<div class="dlist">'+(p[1]>=0?'<button class="btn" data-pp="'+p[1]+'">Show this person and family</button>':'')+(p[2]>=0?'<button class="btn" data-dplace="'+p[2]+'">Show this place on a map</button>':'')+'</div>':'')+'</div>').join('');
  $('#dbody').innerHTML=h+'<button class="btn" data-dbrowse="1" style="margin-top:6px">Look up another word</button><p class="psrc">'+esc(d.src)+'</p>';openDlg($('#ddict'));
  const tgt=part!=null&&$('#dp'+part);$('#dbody').scrollTop=0;if(tgt&&part>0)tgt.scrollIntoView({block:'start'})})
  .catch(()=>toast('The Bible dictionary needs the internet the first time.',5000))}
function dMatches(q,max){const ql=q.toLowerCase().trim();if(!ql)return [];const out=[],seen=new Set(),add=i=>{if(i>=0&&!seen.has(i)){seen.add(i);out.push(i)}};
  add(dFind(ql));ql.split(/\s+/).forEach(w=>{if(!DSTOP.has(w))add(dFind(w))});
  for(let i=0;i<dHeads.length&&out.length<max;i++)if(dHeads[i].startsWith(ql))add(i);
  return out.slice(0,max)}
function dRow(i){const e=DI.e[i];const p=dPlain(e[1][0][0]);return '<button class="tres" data-dict="'+i+'"><b>'+esc(e[0])+'</b><small>'+(e[1].length>1?e[1].length+' meanings · ':'')+esc(p.slice(0,120))+(p.length>120?'…':'')+'</small></button>'}
function showDictHits(q){getDict().then(()=>{const el=$('#qdict');if(!el)return;const L=dMatches(q,4);
  el.innerHTML=L.length?'<span class="lbl">Bible dictionary</span>'+L.map(dRow).join(''):''}).catch(()=>{})}
function dictBrowse(){getDict().then(()=>{$('#dname').textContent='Bible dictionary';
  $('#dbody').innerHTML='<div class="field"><input type="search" id="dq" placeholder="Type a word, like grace or Bethel" aria-label="Look up a word"></div><div id="dqres"><p class="small">Easton’s Bible Dictionary has about 4,000 words, people and places. Type the start of a word.</p></div><p class="psrc">'+esc(DI.src)+'</p>';
  openDlg($('#ddict'));const q=$('#dq');q.oninput=()=>{const v=q.value.trim();$('#dqres').innerHTML=v?(dMatches(v,40).map(dRow).join('')||'<p class="empty">No entry starts with that.</p>'):''};setTimeout(()=>q.focus(),50)})
  .catch(()=>toast('The Bible dictionary needs the internet the first time.',5000))}
function showDictV(b,c,v){const el=$('#vdict');el.innerHTML='';getDict().then(()=>{if(selV!==v||pos.b!==b||pos.c!==c)return;
  const seen=new Set(),L=[];(verseText(b,c,v).match(/[A-Za-z][A-Za-z’'\-]+/g)||[]).forEach(w=>{const lw=w.toLowerCase();if(lw.length<3||DSTOP.has(lw))return;const i=dFind(lw);if(i>=0&&!seen.has(i)){seen.add(i);L.push(i)}});
  el.innerHTML=L.length?'<span class="lbl">Look up a word</span><div class="dlist">'+L.slice(0,16).map(i=>'<button class="oref" data-dict="'+i+'">'+esc(DI.e[i][0])+'</button>').join('')+'</div>':''}).catch(()=>{})}
function whoIs(i){getDict().then(()=>{const el=$('#pwho');if(!el||+el.dataset.pi!==i)return;const L=dByP[i];if(!L)return;
  const [di,j]=L[0],p=dPlain(DI.e[di][1][j][0]);
  el.innerHTML='<div class="dwho"><b>Who this was</b> <span class="small">(Easton’s Bible Dictionary)</span><p style="margin:6px 0">'+esc(p.slice(0,420))+(p.length>420?'…':'')+'</p><button class="plink" data-dict="'+di+'" data-dpart="'+j+'">Read the whole entry</button></div>'}).catch(()=>{})}
function placeMore(i){getDict().then(()=>{const el=$('#plwho');if(!el||+el.dataset.li!==i)return;const L=dByL[i];if(!L)return;
  el.innerHTML='<p><button class="plink" data-dict="'+L[0][0]+'" data-dpart="'+L[0][1]+'">Read more in the Bible dictionary</button></p>'}).catch(()=>{})}
document.addEventListener('click',e=>{const t=e.target.closest('[data-dict]');if(t){openDict(+t.dataset.dict,t.dataset.dpart!=null?+t.dataset.dpart:null);return}
  const pl=e.target.closest('[data-dplace]');if(pl){openPlace(+pl.dataset.dplace,pos.b,pos.c,selV||pos.v||1);return}
  if(e.target.closest('[data-dbrowse]')){dictBrowse();return}});
$('#dopen').onclick=dictBrowse;
document.addEventListener('click',e=>{if(e.target.closest('#ddict [data-pp],#ddict [data-dplace]'))$('#ddict').close()},true);
/* look up selected words in the Bible text */
let dSel='';
document.addEventListener('selectionchange',()=>{const sel=document.getSelection(),btn=$('#dlook');const t=sel&&sel.toString().trim();
  const inText=sel&&sel.rangeCount&&$('#text').contains(sel.getRangeAt(0).commonAncestorContainer);
  if(!t||!inText||t.length>40||t.split(/\s+/).length>3){btn.classList.remove('show');dSel='';return}
  dSel=t;btn.textContent='Look up “'+t+'”';btn.classList.add('show')});
$('#dlook').addEventListener('pointerdown',e=>e.preventDefault());
$('#dlook').onclick=()=>{const w=dSel;$('#dlook').classList.remove('show');getDict().then(()=>{let i=dFind(w);
  if(i<0)w.split(/\s+/).some(x=>(i=DSTOP.has(x.toLowerCase())?-1:dFind(x))>=0);
  if(i>=0){openDict(i);try{document.getSelection().removeAllRanges()}catch(_){}}else toast('No dictionary entry for “'+w+'”. Try the topic search for ideas.',4000)})
  .catch(()=>toast('The Bible dictionary needs the internet the first time.',5000))};
"""
rep("""/* ---------- places and maps ---------- */""",JS+"""
/* ---------- places and maps ---------- */""")
open(F,'w').write(s);print('ok')
