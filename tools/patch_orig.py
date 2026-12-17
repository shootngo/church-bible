p='/home/user/site/index.html';s=open(p).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
rep(".pn{",""".ow{text-decoration:underline solid;text-decoration-thickness:2px;text-underline-offset:5px;text-decoration-color:#0c8599;cursor:pointer}
.owbtn{display:flex;align-items:baseline;gap:10px;width:100%;text-align:left;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:0 0 8px;color:inherit;font-size:17px}
.owbtn .og{font-size:22px}.owbtn small{color:var(--muted)}
.ohead{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin:4px 0 10px}.ohead .og{font-size:34px;line-height:1.2}.ohead .ot{font-size:22px;font-weight:700}
.oref{display:inline-block;margin:0 6px 8px 0;padding:6px 10px;border:1px solid var(--line);border-radius:999px;background:var(--panel);color:var(--accent);font-weight:700;font-size:15px}
#dorig details{margin:10px 0}#dorig summary{font-weight:700;cursor:pointer;color:var(--accent)}#dorig .ofull{font-size:15px;line-height:1.5;margin-top:6px}
.pn{""")
rep('<div id="vnotes"></div><div id="vxref"></div>','<div id="vnotes"></div><div id="vorig"></div><div id="vxref"></div>')
rep("  showXref(b,c,v);","  showXref(b,c,v);showOrigV(b,c,v);")
rep("$('#text').innerHTML=h;markNames();","$('#text').innerHTML=h;markNames();markOrig();")
rep('<dialog id="dperson"','<dialog id="dorig" aria-label="Hebrew or Greek word"><div class="dh"><h3 id="oname" style="flex:1">Word</h3><button class="x" data-close aria-label="Close"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><div class="db" id="obody"></div></dialog>\n<dialog id="dperson"')
rep("""      <div class="set"><h3>People in the Bible</h3>""","""      <div class="set"><h3>Hebrew and Greek words</h3>
        <label class="row"><input type="checkbox" id="origw" style="width:24px;height:24px"> Underline key Hebrew and Greek words I can tap</label>
        <p class="small">A solid blue-green line marks about 40 important words, like chesed (loving kindness), shalom (peace), agape (love) and charis (grace). Tap one to see the original word, what it means and where else it's used. Tapping a verse also lists them. Word tags and meanings: STEPBible.org (Tyndale House, Cambridge), CC BY 4.0.</p>
      </div>
      <div class="set"><h3>People in the Bible</h3>""")
rep("/* ---------- cross-references ---------- */",r"""/* ---------- Hebrew and Greek words ---------- */
let OR=null,orLoading=null,orAll={};
function getOrig(){if(OR)return Promise.resolve(OR);if(orLoading)return orLoading;
  orLoading=(async()=>{let d=await idbGet('orig1');if(!d||!d.w){const r=await fetch('orig.json');if(!r.ok)throw new Error('HTTP '+r.status);d=await r.json();idbPut('orig1',d)}return OR=d})();
  orLoading.catch(()=>{orLoading=null});return orLoading}
const oName=w=>w[2].replace(/\./g,'').replace(/^'/,'');
const oLang=w=>w[0]==='H'?'Hebrew':'Greek';
function markOrig(){if(set.origw===false||!BIBLE)return;if(!OR){getOrig().then(markOrig).catch(()=>{});return}
  const b=pos.b,c=pos.c,ch=OR.o[b+'.'+c];if(!ch)return;
  Object.keys(ch).forEach(v=>{const el=$('#text .v[data-v="'+v+'"] .t');if(!el||el.querySelector('.ow'))return;
    ch[v].forEach(wi=>{const w=OR.w[wi];const rx=new RegExp('\\b('+w[5].slice().sort((a,b)=>b.length-a.length).map(reEsc).join('|')+')\\b','i');
      const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let nd;
      while((nd=tw.nextNode())){const pe=nd.parentElement;if(pe.closest('.ow,.pn'))continue;const m=rx.exec(nd.nodeValue);if(!m)continue;
        const t=nd.nodeValue,sp=document.createElement('span');sp.className='ow';sp.dataset.o=wi;sp.textContent=m[0];
        const fr=document.createDocumentFragment();fr.append(t.slice(0,m.index),sp,t.slice(m.index+m[0].length));nd.replaceWith(fr);break}})})}
$('#text').addEventListener('click',e=>{const ow=e.target.closest('.ow');if(!ow||ms.on)return;e.stopImmediatePropagation();e.preventDefault();
  const v=+ow.closest('.v').dataset.v;openOrig(+ow.dataset.o,ow.textContent,pos.b,pos.c,v)},true);
function oRefs(wi){if(orAll[wi])return orAll[wi];const a=[];Object.keys(OR.o).forEach(bc=>{const [b,c]=bc.split('.').map(Number);const ch=OR.o[bc];Object.keys(ch).forEach(v=>{if(ch[v].includes(wi))a.push([b,c,+v])})});
  a.sort((x,y)=>x[0]-y[0]||x[1]-y[1]||x[2]-y[2]);return orAll[wi]=a}
function refBtn(r){return '<button class="oref" data-xgo="'+r.join('.')+'">'+esc(refStr(r[0],r[1],r[2]))+'</button>'}
function openOrig(wi,eng,b,c,v){getOrig().then(()=>{const w=OR.w[wi],all=oRefs(wi);
  const pick=all.length<=8?all:[...Array(8)].map((_,i)=>all[Math.floor(i*(all.length-1)/7)]);
  const mean=w[4].replace(/^\d+[a-z0-9]*\)\s*/,'');
  const full=esc((w[7]||'').replace(/__/g,'')).replace(/; (\d+[a-z0-9]*\)|\d+\.|\([a-z]\))/g,'<br>$1');
  $('#oname').textContent=oLang(w)+' word';
  $('#obody').innerHTML='<div class="ohead"><span class="og" lang="'+(w[0]==='H'?'he':'grc')+'" dir="'+(w[0]==='H'?'rtl':'ltr')+'">'+esc(w[1])+'</span><span class="ot">'+esc(oName(w))+'</span></div>'+
    (eng?'<p class="pfact">The '+oLang(w)+' word behind <b>“'+esc(eng)+'”</b> in '+esc(refStr(b,c,v))+'.</p>':'')+
    '<p class="pfact"><b>Say it:</b> '+esc(w[2].replace(/\./g,'-').replace(/^'/,''))+'</p>'+
    '<p class="pfact"><b>Short meaning:</b> '+esc(w[3])+(mean&&mean.toLowerCase()!==w[3].toLowerCase()?'. '+esc(mean):'')+'</p>'+
    '<p class="pfact"><b>Used</b> '+all.length+' times in the Bible ('+(w[0]==='H'?'Old':'New')+' Testament verses).</p>'+
    '<span class="lbl">Some other places</span><div>'+pick.map(refBtn).join('')+'</div>'+
    (all.length>8?'<button class="btn" data-oall="'+wi+'">Show all '+all.length+' places</button><div id="oall"></div>':'')+
    (w[7]?'<details><summary>More from the lexicon</summary><div class="ofull">'+full+'</div></details>':'')+
    '<p class="psrc">Word tags and meaning from STEPBible.org (Tyndale House, Cambridge), CC BY 4.0. '+(w[0]==='G'?'Longer entry: Abbott-Smith Greek lexicon (1922).':'Longer entry: brief lexicon based on Brown-Driver-Briggs.')+' The English word marked can differ a little between the King James and World English.</p>';
  openDlg($('#dorig'))}).catch(()=>toast('The Hebrew and Greek list needs the internet the first time.',5000))}
document.addEventListener('click',e=>{const a=e.target.closest('[data-oall]');if(a){$('#oall').innerHTML=oRefs(+a.dataset.oall).map(refBtn).join('');a.remove();return}
  const o=e.target.closest('[data-ow]');if(o){const [wi,b,c,v]=o.dataset.ow.split('.').map(Number);openOrig(wi,null,b,c,v)}});
function showOrigV(b,c,v){const el=$('#vorig');el.innerHTML='';getOrig().then(d=>{if(selV!==v||pos.b!==b||pos.c!==c)return;const L=((d.o[b+'.'+c]||{})[v]||[]).filter((x,i,a)=>a.indexOf(x)===i);
  el.innerHTML=L.length?'<span class="lbl">Hebrew and Greek words in this verse</span>'+L.map(wi=>{const w=d.w[wi];return '<button class="owbtn" data-ow="'+wi+'.'+b+'.'+c+'.'+v+'"><span class="og">'+esc(w[1])+'</span><b>'+esc(oName(w))+'</b><small>'+esc(w[3])+'</small></button>'}).join(''):''}).catch(()=>{})}
$('#origw').checked=set.origw!==false;
$('#origw').onchange=e=>{set.origw=e.target.checked;saveSet();if(view==='read'){const sc=$('#reader').scrollTop;renderChapter();$('#reader').scrollTop=sc}};

/* ---------- cross-references ---------- */""")
open(p,'w').write(s);print('ok')
