p='/home/user/site/index.html';s=open(p).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
rep(".ow{",""".pl{text-decoration:underline dashed;text-decoration-thickness:2px;text-underline-offset:5px;text-decoration-color:#c2410c;cursor:pointer}
#dplace{width:min(760px,100%)}
.mapbox{position:relative;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:light-dark(#cfe3f0,#16303f);height:min(48dvh,380px);touch-action:none}
.mapbox svg{display:block;width:100%;height:100%}
.mapbox .mz{position:absolute;right:8px;top:8px;display:flex;flex-direction:column;gap:6px}
.mapbox .mz button{width:44px;height:44px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font-size:24px;font-weight:700}
.mapbox .mz button.wide{font-size:13px;height:44px}
.msea{fill:light-dark(#cfe3f0,#16303f)}.mlake{fill:light-dark(#9cc7e4,#24506a)}.mriv{fill:none;stroke:light-dark(#6fa8d6,#3f7ea6);stroke-width:1.4}
.mland{stroke:light-dark(#8a8172,#6b665c);stroke-width:1}
.mc0{fill:light-dark(#efe6d2,#3a362d)}.mc1{fill:light-dark(#e6dcc3,#35322a)}.mc2{fill:light-dark(#f2ead9,#403b31)}.mc3{fill:light-dark(#e2d6bc,#312e27)}.mc4{fill:light-dark(#ece2ca,#3c3830)}.mc5{fill:light-dark(#e8e0cc,#37342c)}.mc6{fill:light-dark(#f0e7d4,#3e3a31)}
.mlab{fill:light-dark(#6b6253,#b3aa98);font-family:var(--ui);font-weight:700;text-anchor:middle;paint-order:stroke;stroke:light-dark(#f5efe2,#2b2822);stroke-width:3px}
.mpin{fill:#c2410c;stroke:#fff;stroke-width:2}.mpl{fill:light-dark(#1f1a14,#fff);font-family:var(--ui);font-weight:800;paint-order:stroke;stroke:light-dark(#fff,#000);stroke-width:4px}
.mdot{fill:light-dark(#5c4a3a,#d8c8b0);stroke:light-dark(#fff,#222);stroke-width:1.5}.mdl{fill:light-dark(#3b3229,#e0d4c0);font-family:var(--ui);font-weight:600;paint-order:stroke;stroke:light-dark(#fff,#1d1b17);stroke-width:3px}
.conf{display:inline-block;padding:2px 10px;border-radius:999px;font-weight:700;font-size:15px}.conf.k{background:#d3f9d8;color:#1b5e20}.conf.l{background:#e7f5ff;color:#174a7a}.conf.p{background:#fff3bf;color:#7a5200}.conf.u{background:#ffe3e3;color:#8a1c1c}
.ow{""")
rep('<dialog id="dorig"','<dialog id="dplace" aria-label="Place"><div class="dh"><h3 id="plname" style="flex:1">Place</h3><button class="x" data-close aria-label="Close"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><div class="db" id="plbody"></div></dialog>\n<dialog id="dorig"')
rep("""      <div class="set"><h3>Hebrew and Greek words</h3>""","""      <div class="set"><h3>Places and maps</h3>
        <label class="row"><input type="checkbox" id="placesw" style="width:24px;height:24px"> Underline places I can tap to see on a map</label>
        <p class="small">A dashed orange line marks a place. Tap it to see where it is today, which country it's in, how sure scholars are, and a map with a pin. The map works without internet once it has loaded. Places: Theographic Bible Metadata (CC BY-SA 4.0) and OpenBible.info Bible Geocoding Data (CC BY 4.0). Map: Natural Earth (public domain). Short notes: Easton's Bible Dictionary (1897, public domain).</p>
      </div>
      <div class="set"><h3>Hebrew and Greek words</h3>""")
rep("$('#text').innerHTML=h;markNames();markOrig();","$('#text').innerHTML=h;(set.names===false?Promise.resolve():getPeople().then(()=>markNames()).catch(()=>{})).then(markPlaces);markOrig();")
rep("if(pe.closest('.ow,.pn'))continue;","if(pe.closest('.ow,.pn,.pl'))continue;")
rep("/* ---------- Hebrew and Greek words ---------- */",r"""/* ---------- places and maps ---------- */
let PL=null,plLoading=null,MAP=null,mapLoading=null,plHint=null,mv=null;
function getPlaces(){if(PL)return Promise.resolve(PL);if(plLoading)return plLoading;
  plLoading=(async()=>{let d=await idbGet('places1');if(!d||!d.p){const r=await fetch('places.json');if(!r.ok)throw new Error('HTTP '+r.status);d=await r.json();idbPut('places1',d)}return PL=d})();
  plLoading.catch(()=>{plLoading=null});return plLoading}
function getMap(){if(MAP)return Promise.resolve(MAP);if(mapLoading)return mapLoading;
  mapLoading=(async()=>{let d=await idbGet('map1');if(!d||!d.c){const r=await fetch('map.json');if(!r.ok)throw new Error('HTTP '+r.status);d=await r.json();idbPut('map1',d)}return MAP=d})();
  mapLoading.catch(()=>{mapLoading=null});return mapLoading}
function markPlaces(){if(set.placesw===false||!BIBLE)return;if(!PL){getPlaces().then(markPlaces).catch(()=>{});return}
  const b=pos.b,c=pos.c,ch=PL.ch[b+'.'+c];if(!ch)return;const per={};
  Object.keys(ch).forEach(i=>ch[i].forEach(v=>(per[v]=per[v]||[]).push(+i)));
  Object.keys(per).forEach(v=>{const el=$('#text .v[data-v="'+v+'"] .t');if(!el||el.querySelector('.pl'))return;
    const forms=[];per[v].forEach(i=>PL.p[i][12].forEach(f=>forms.push([f,i])));if(!forms.length)return;
    forms.sort((a,b)=>b[0].length-a[0].length);const map={};forms.forEach(([f,i])=>{if(!(f in map))map[f]=i});
    const rx=new RegExp('\\b('+Object.keys(map).map(reEsc).join('|')+')\\b','g');
    el.querySelectorAll('.pn').forEach(pn=>{if(pn.textContent in map)pn.dataset.pl=map[pn.textContent]});
    const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),nodes=[];while(tw.nextNode())nodes.push(tw.currentNode);
    nodes.forEach(nd=>{if(nd.parentElement.closest('.pn,.ow,.pl'))return;const t=nd.nodeValue;rx.lastIndex=0;if(!rx.test(t))return;rx.lastIndex=0;
      const fr=document.createDocumentFragment();let i=0,m;
      while((m=rx.exec(t))){fr.append(t.slice(i,m.index));const sp=document.createElement('span');sp.className='pl';sp.dataset.l=map[m[1]];sp.textContent=m[0];fr.append(sp);i=m.index+m[0].length}
      fr.append(t.slice(i));nd.replaceWith(fr)})})}
$('#text').addEventListener('pointerdown',e=>{const pn=e.target.closest('.pn');plHint=pn&&pn.dataset.pl!==undefined?+pn.dataset.pl:null},true);
$('#text').addEventListener('click',e=>{const pl=e.target.closest('.pl');if(!pl||ms.on)return;e.stopImmediatePropagation();e.preventDefault();
  openPlace(+pl.dataset.l,pos.b,pos.c,+pl.closest('.v').dataset.v)},true);
{const _op=openPerson;openPerson=function(i){const h=plHint;plHint=null;_op(i);if(h===null)return;let n=0;
  const t=setInterval(()=>{if($('#dperson').open&&!$('#pbodyp [data-plopen]')){clearInterval(t);$('#pbodyp').insertAdjacentHTML('afterbegin','<button class="btn" data-plopen="'+h+'" style="margin-bottom:10px">This is also a place: show it on a map</button>')}else if(++n>40)clearInterval(t)},50)}}
document.addEventListener('click',e=>{const a=e.target.closest('[data-plopen]');if(a){$('#dperson').close();openPlace(+a.dataset.plopen,pos.b,pos.c,selV||pos.v||1)}});
const KIND={city:'City or town',region:'Region or land',mountain:'Mountain',river:'River',island:'Island',settlement:'Town',water:'Body of water',landmark:'Landmark',structure:'Building',area:'Area'};
function openPlace(i,b,c,v){Promise.all([getPlaces(),getMap().catch(()=>null)]).then(()=>{const r=PL.p[i];
  $('#plname').textContent=r[0];
  let pid=null;if(PEO&&PEO.ch[b+'.'+c])PEO.ch[b+'.'+c].forEach(([q,...vv])=>{if(vv.includes(v)&&PEO.p[q][0]===r[0])pid=q});
  const zoom=r[1]==='region'?5:r[1]==='island'?6:r[1]==='mountain'?3:2.2;
  const today=r[4]?'<p class="pfact"><b>Today:</b> '+esc(r[4])+(r[5]?', in '+esc(r[5]):'')+'</p>':r[5]?'<p class="pfact"><b>Today it’s in:</b> '+esc(r[5])+'</p>':'';
  $('#plbody').innerHTML=(pid!==null?'<button class="btn" data-pp="'+pid+'" style="margin-bottom:10px">This is also a person: show family</button>':'')+
    '<div class="mapbox" id="pmap"><svg id="msvg" aria-label="Map of '+esc(r[0])+'"></svg><div class="mz"><button data-mz="0.5" aria-label="Zoom in">+</button><button data-mz="2" aria-label="Zoom out">−</button><button class="wide" data-mz="all" aria-label="Show the whole region">All</button></div></div>'+
    '<p class="pfact" style="margin-top:12px"><b>'+esc(KIND[r[1]]||'Place')+'</b> · named in '+r[10]+' verse'+(r[10]===1?'':'s')+'</p>'+today+
    '<p class="pfact"><b>How sure:</b> <span class="conf '+r[7]+'">'+esc(r[6])+'</span></p>'+
    (r[8].length?'<p class="pfact"><b>Other places suggested:</b> '+r[8].map(esc).join('; ')+'</p>':'')+
    (r[9]?'<p class="pnote">'+esc(r[9])+' <span class="small">(Easton’s Bible Dictionary)</span></p>':'')+
    '<span class="lbl">Where it’s named</span><div>'+r[11].map(k=>refBtn(k.split('.').map(Number))).join('')+'</div>'+
    '<p><a href="https://www.openstreetmap.org/?mlat='+r[2]+'&mlon='+r[3]+'#map='+(r[1]==='region'?8:13)+'/'+r[2]+'/'+r[3]+'" target="_blank" rel="noopener">Open a street map (OpenStreetMap)</a></p>'+
    '<p class="psrc">'+esc(PL.src)+' The pin shows the most widely accepted spot; ancient places can be hard to pin down exactly.</p>';
  openDlg($('#dplace'));
  mv={x:r[3]*(MAP?MAP.k:.848),y:-r[2],span:zoom,i,b,c};drawMap()}).catch(()=>toast('The places list needs the internet the first time.',5000))}
function drawMap(){const svg=$('#msvg');if(!svg||!mv)return;if(!MAP){svg.innerHTML='<text x="10" y="30" class="mlab" style="text-anchor:start;font-size:16px">The map needs the internet the first time.</text>';svg.setAttribute('viewBox','0 0 400 60');return}
  const W=svg.clientWidth||600,H=svg.clientHeight||300,sw=mv.span*MAP.k*2,sh=sw*H/W,x0=mv.x-sw/2,y0=mv.y-sh/2,u=sw/W;
  svg.setAttribute('viewBox',x0+' '+y0+' '+sw+' '+sh);
  let h='<rect class="msea" x="'+x0+'" y="'+y0+'" width="'+sw+'" height="'+sh+'"/>';
  h+=MAP.c.map(c=>'<path class="mland mc'+(c[4]%7)+'" vector-effect="non-scaling-stroke" d="'+c[3]+'"/>').join('');
  h+=MAP.l.map(d=>'<path class="mlake" d="'+d+'"/>').join('')+MAP.r.map(d=>'<path class="mriv" vector-effect="non-scaling-stroke" d="'+d+'"/>').join('');
  const fs=14*u;
  h+=MAP.c.filter(c=>c[1]>x0&&c[1]<x0+sw&&c[2]>y0&&c[2]<y0+sh).map(c=>'<text class="mlab" style="font-size:'+fs+'px;stroke-width:'+3*u+'px" x="'+c[1]+'" y="'+c[2]+'">'+esc(c[0])+'</text>').join('');
  const ch=PL.ch[mv.b+'.'+mv.c]||{};
  Object.keys(ch).map(Number).filter(j=>j!==mv.i).slice(0,14).forEach(j=>{const q=PL.p[j],x=q[3]*MAP.k,y=-q[2];if(x<x0||x>x0+sw||y<y0||y>y0+sh)return;
    h+='<circle class="mdot" vector-effect="non-scaling-stroke" cx="'+x+'" cy="'+y+'" r="'+4*u+'"/><text class="mdl" style="font-size:'+13*u+'px;stroke-width:'+3*u+'px" x="'+(x+6*u)+'" y="'+(y+4*u)+'">'+esc(q[0])+'</text>'});
  const r=PL.p[mv.i],px=r[3]*MAP.k,py=-r[2],s=u;
  h+='<path class="mpin" vector-effect="non-scaling-stroke" d="M'+px+' '+py+'c'+(-9*s)+' '+(-12*s)+' '+(-12*s)+' '+(-18*s)+' '+(-12*s)+' '+(-24*s)+'a'+12*s+' '+12*s+' 0 1 1 '+24*s+' 0c0 '+6*s+' '+(-3*s)+' '+12*s+' '+(-12*s)+' '+24*s+'z"/><circle cx="'+px+'" cy="'+(py-24*s)+'" r="'+4.5*s+'" fill="#fff"/>';
  h+='<text class="mpl" style="font-size:'+17*u+'px;stroke-width:'+4*u+'px" x="'+(px+15*u)+'" y="'+(py-20*u)+'">'+esc(r[0])+'</text>';
  svg.innerHTML=h}
document.addEventListener('click',e=>{const z=e.target.closest('[data-mz]');if(!z||!mv)return;const f=z.dataset.mz;
  if(f==='all'){mv.span=mv.span>=20?2.2:24}else mv.span=Math.min(40,Math.max(.25,mv.span*+f));drawMap()});
{let drag=null;document.addEventListener('pointerdown',e=>{const s=e.target.closest('#msvg');if(!s||!mv)return;drag={x:e.clientX,y:e.clientY,mx:mv.x,my:mv.y};s.setPointerCapture?.(e.pointerId)});
 document.addEventListener('pointermove',e=>{if(!drag)return;const s=$('#msvg');const u=mv.span*MAP.k*2/(s.clientWidth||600);mv.x=drag.mx-(e.clientX-drag.x)*u;mv.y=drag.my-(e.clientY-drag.y)*u;drawMap()});
 document.addEventListener('pointerup',()=>{drag=null});document.addEventListener('pointercancel',()=>{drag=null})}
addEventListener('resize',()=>{if($('#dplace').open)drawMap()});
$('#placesw').checked=set.placesw!==false;
$('#placesw').onchange=e=>{set.placesw=e.target.checked;saveSet();if(view==='read'){const sc=$('#reader').scrollTop;renderChapter();$('#reader').scrollTop=sc}};

/* ---------- Hebrew and Greek words ---------- */""")
open(p,'w').write(s);print('ok')
