p='/home/user/site/index.html';s=open(p).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
rep('<div id="vnotes"></div></div></dialog>','<div id="vnotes"></div><div id="vxref"></div></div></dialog>')
rep("dialog::backdrop{background:rgba(0,0,0,.45)}",r"""dialog::backdrop{background:rgba(0,0,0,.45)}
.xr{display:block;width:100%;text-align:left;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:8px 12px;margin:0 0 8px;color:inherit}
.xr b{display:block;color:var(--accent)}.xr span{font-family:var(--bfont);font-size:15px}
#xback{position:absolute;left:12px;bottom:76px;z-index:6;display:none;box-shadow:0 4px 16px rgba(0,0,0,.25)}
#xback.show{display:inline-flex}""")
rep('<div id="tts" role="region"','<button class="btn pri" id="xback"></button>\n    <div id="tts" role="region"')
rep("  const vn=notes.filter(n=>nCovers(n,b,c,v));","  showXref(b,c,v);\n  const vn=notes.filter(n=>nCovers(n,b,c,v));")
rep("/* ---------- people and family trees ---------- */",r"""/* ---------- cross-references ---------- */
let XR=null,xrLoading=null;var xBack=null;
function getXref(){if(XR)return Promise.resolve(XR);if(xrLoading)return xrLoading;
  xrLoading=(async()=>{let d=await idbGet('xref1');if(!d||!d.x){const r=await fetch('xref.json');if(!r.ok)throw new Error('HTTP '+r.status);d=await r.json();idbPut('xref1',d)}return XR=d})();
  xrLoading.catch(()=>{xrLoading=null});return xrLoading}
function xLabel(t){const [a,e]=t.split('-');const [b,c,v]=a.split('.').map(Number);return {b,c,v,lbl:refStr(b,c,v)+(e?(e.includes(':')?'-'+e:'-'+e):'')}}
function showXref(b,c,v){const el=$('#vxref');el.innerHTML='<span class="lbl">Related verses</span><p class="small">Loading…</p>';
  getXref().then(d=>{if(selV!==v||pos.b!==b||pos.c!==c)return;const L=(d.x[b+'.'+c]||{})[v]||[];
    el.innerHTML=L.length?'<span class="lbl">Related verses</span>'+L.map(t=>{const x=xLabel(t);return '<button class="xr" data-xgo="'+x.b+'.'+x.c+'.'+x.v+'"><b>'+esc(x.lbl)+'</b><span>'+esc(verseText(x.b,x.c,x.v).replace(/\n/g,' ').slice(0,110))+'…</span></button>'}).join('')+'<p class="psrc">Cross references from OpenBible.info (CC-BY), most helpful first.</p>':''})
  .catch(()=>{el.innerHTML='<p class="small">Related verses need the internet the first time.</p>'})}
document.addEventListener('click',e=>{const x=e.target.closest('[data-xgo]');if(x){const from={b:pos.b,c:pos.c,v:selV||pos.v||1};const [b,c,v]=x.dataset.xgo.split('.').map(Number);$$('dialog[open]').forEach(d=>d.close());go(b,c,v);xBack=from;$('#xback').textContent='Back to '+refStr(from.b,from.c,from.v);$('#xback').classList.add('show');return}});
$('#xback').onclick=()=>{if(!xBack)return;const f=xBack;xBack=null;$('#xback').classList.remove('show');go(f.b,f.c,f.v)};

/* ---------- people and family trees ---------- */""")
rep("  pos={b,c,v:v||1};save('cb.pos',pos);selV=v||null;show('read');renderChapter(v);","  pos={b,c,v:v||1};save('cb.pos',pos);selV=v||null;show('read');renderChapter(v);xBack=null;$('#xback').classList.remove('show');")
open(p,'w').write(s);print('ok')
