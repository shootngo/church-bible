p='/home/user/site/index.html';s=open(p).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
rep(".ow{",""".tres{display:block;width:100%;text-align:left;background:var(--panel);border:1px solid var(--line);border-left:5px solid var(--accent);border-radius:12px;padding:10px 12px;margin:0 0 8px;color:inherit}
.tres b{font-size:18px}.tres small{display:block;color:var(--muted);font-size:14px;margin-top:2px}
#dtopic{width:min(760px,100%)}.tsub{border-top:1px solid var(--line);padding:10px 0}.tsub h4{margin:0 0 6px;font-size:17px}
.tverse{font-family:var(--bfont);font-size:16px;margin:6px 0 10px;padding-left:10px;border-left:3px solid var(--line)}.tverse b{font-family:var(--ui);font-size:14px;color:var(--accent);display:block}
.ow{""")
rep('<dialog id="dplace"','<dialog id="dtopic" aria-label="Topic"><div class="dh"><h3 id="tpname" style="flex:1">Topic</h3><button class="x" data-close aria-label="Close"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><div class="db" id="tpbody"></div></dialog>\n<dialog id="dplace"')
rep('<input type="search" id="q" placeholder="Words, or a verse like John 3:16"','<input type="search" id="q" placeholder="Words, a topic like finances, or a verse"')
rep("  out.innerHTML=h||'<p class=\"empty\">Nothing found.</p>';\n}","  out.innerHTML='<div id=\"qtop\"></div>'+(h||'<p class=\"empty\">No verses with those exact words.</p>');showTopicHits(q);\n}")
rep("/* ---------- places and maps ---------- */",r"""/* ---------- topics (Nave's) ---------- */
let TP=null,tpLoading=null,tpIdx=null;
function getTopics(){if(TP)return Promise.resolve(TP);if(tpLoading)return tpLoading;
  tpLoading=(async()=>{let d=await idbGet('topics1');if(!d||!d.t){const r=await fetch('topics.json');if(!r.ok)throw new Error('HTTP '+r.status);d=await r.json();idbPut('topics1',d)}
    tpIdx={};d.t.forEach((t,i)=>tpIdx[t[0].toLowerCase()]=i);return TP=d})();
  tpLoading.catch(()=>{tpLoading=null});return tpLoading}
const SYN=[
 [['finance','finances','financial','money','budget','wealth','bills','spending','income','economy','paycheck','savings','saving','cash'],['Money','Riches','Wealth','Debt','Debtor','Creditor','Borrowing','Lending','Interest','Usury','Surety (Guarantee)','Tithes','Giving','Liberality','Frugality','Steward','Wages','Tax','Poor','Rich, The','Covetousness','Commerce','Industry']],
 [['debt','debts','loan','loans','borrow','borrowing','owe','credit','mortgage'],['Debt','Debtor','Creditor','Borrowing','Lending','Interest','Usury','Surety (Guarantee)']],
 [['giving','generous','generosity','donate','donation','tithe','tithing','offering','charity'],['Giving','Liberality','Tithes','Offerings','Alms','Beneficence','Poor']],
 [['work','job','jobs','career','labor','labour','business','employment','boss'],['Industry','Labor','Wages','Idleness','Diligence','Master','Servant','Commerce']],
 [['marriage','married','wife','husband','spouse','divorce','wedding'],['Marriage','Husband','Wife','Divorce','Family']],
 [['worry','anxiety','anxious','stress','fear','afraid','scared'],['Fear','Trust','Peace','Rest','Faith','Afflictions and Adversities']],
 [['grief','grieving','death','dying','loss','mourning','funeral'],['Death','Mourning','Resurrection','Afflictions and Adversities','Comfort','Heaven']],
 [['sick','sickness','illness','healing','health','disease','doctor'],['Sickness','Disease','Physician','Afflictions and Adversities','Prayer']],
 [['anger','angry','temper','rage'],['Anger','Patience','Meekness','Strife']],
 [['forgive','forgiveness','forgiving','grudge'],['Forgiveness','Sin, Forgiveness of','Mercy','Reconciliation']],
 [['kids','children','child','parenting','parents','son','daughter'],['Children','Parents','Instruction','Family','Young Men']],
 [['drinking','alcohol','wine','drunk','beer'],['Drunkenness','Wine','Abstinence, Total','Temperance']],
 [['pride','proud','humble','humility'],['Pride','Humility','Meekness']],
 [['saved','salvation','redeemed','born again'],['Salvation','Redemption','Regeneration','Atonement','Grace of God']],
 [['heaven','afterlife','eternity','eternal life'],['Heaven','Life, Eternal','Resurrection','Immortality']],
 [['hell','judgment','punishment'],['Hell','Judgment','Punishment','Wicked, Punishment of']],
 [['lying','lies','honesty','truth','honest'],['Lying','Honesty','Truth','Integrity','Falsehood']],
 [['friend','friends','friendship','neighbor','neighbour'],['Friendship','Neighbor','Love','Fellowship']],
 [['leader','leaders','leadership','government','king','president'],['Rulers','King','Elder','Government']],
 [['temptation','tempted','lust','addiction'],['Temptation','Lust','Self-control','Self-denial']],
 [['travel','trucking','driving','journey','road'],['Journey','Traveling','Roads']]];
function tpTitle(n){return TP.t[tpIdx[n.toLowerCase()]]}
function showTopicHits(q){getTopics().then(d=>{const el=$('#qtop');if(!el)return;const ql=q.toLowerCase().trim(),stem=ql.replace(/(es|s)$/,'');
  const words=ql.split(/\s+/).filter(w=>w.length>2),sc=new Map(),add=(i,v)=>{if(i!==undefined)sc.set(i,Math.max(sc.get(i)||0,v))};
  SYN.forEach(([ks,ts])=>{if(ks.includes(ql)||ks.includes(stem)||words.some(w=>ks.includes(w)))ts.forEach((t,j)=>add(tpIdx[t.toLowerCase()],55-j*.5))});
  d.t.forEach((t,i)=>{const n=t[0].toLowerCase();if(n===ql||n===stem)add(i,100);else if(stem.length>2&&(n.startsWith(stem)||words.some(w=>new RegExp('\\b'+reEsc(w.replace(/(es|s)$/,''))).test(n))))add(i,60);
    else if(stem.length>3&&t[1].some(s=>s[0].toLowerCase().includes(stem)))add(i,12)});
  const top=[...sc].sort((a,b)=>b[1]-a[1]).slice(0,15);if(!top.length){el.innerHTML='';return}
  el.innerHTML='<span class="lbl">Topics</span>'+top.map(([i])=>{const t=d.t[i],nv=t[1].reduce((a,s)=>a+s[1].length,0);
    return '<button class="tres" data-topic="'+i+'"><b>'+esc(t[0])+'</b><small>'+(t[1].length>1?t[1].length+' parts, ':'')+nv+' places in the Bible'+(t[1][0]&&t[1][0][0]?' · '+esc(t[1].slice(0,2).map(s=>s[0]).join('; ')):'')+'</small></button>'}).join('')+'<span class="lbl">Verses with these words</span>'}).catch(()=>{})}
function tRef(r){const [b,c,v]=r.split('.');const bb=+b,cc=+c;if(v===undefined)return{lbl:BOOKS[bb]+' '+cc,go:bb+'.'+cc+'.1',b:bb,c:cc,v:1,e:0};const [v1,v2]=v.split('-').map(Number);
  return{lbl:refStr(bb,cc,v1)+(v2?'-'+v2:''),go:bb+'.'+cc+'.'+v1,b:bb,c:cc,v:v1,e:v2||v1}}
function openTopic(i){getTopics().then(d=>{const t=d.t[i];$('#tpname').textContent=t[0];
  let h=t[2].length?'<p class="pfact"><b>See also:</b> '+t[2].map(n=>tpIdx[n.toLowerCase()]!==undefined?'<button class="plink" data-topic="'+tpIdx[n.toLowerCase()]+'">'+esc(n)+'</button>':esc(n)).join(', ')+'</p>':'';
  h+=t[1].map((s,k)=>'<div class="tsub">'+(s[0]?'<h4>'+esc(s[0])+'</h4>':'')+'<div>'+s[1].map(r=>{const x=tRef(r);return BIBLE.books[x.b]?'<button class="oref" data-xgo="'+x.go+'">'+esc(x.lbl)+'</button>':''}).join('')+'</div>'+
    (s[1].length?'<button class="btn" data-tread="'+i+'.'+k+'">Read these verses</button><div class="tread"></div>':'')+'</div>').join('');
  $('#tpbody').innerHTML=h+'<p class="psrc">'+esc(d.src)+'</p>';$('#tpbody').scrollTop=0;openDlg($('#dtopic'))})
  .catch(()=>toast('The topics list needs the internet the first time.',5000))}
document.addEventListener('click',e=>{const t=e.target.closest('[data-topic]');if(t){openTopic(+t.dataset.topic);return}
  const r=e.target.closest('[data-tread]');if(r){const [i,k]=r.dataset.tread.split('.').map(Number);const s=TP.t[i][1][k];
    r.nextElementSibling.innerHTML=s[1].slice(0,60).map(q=>{const x=tRef(q);if(!BIBLE.books[x.b])return '';let tx='';const last=x.e||Math.min(x.v+2,(BIBLE.books[x.b].c[x.c-1]||[]).length);
      for(let v=x.v;v<=last&&v<x.v+12;v++)tx+=(last>x.v?v+' ':'')+verseText(x.b,x.c,v).replace(/\n/g,' ')+' ';
      return '<div class="tverse"><b>'+esc(x.lbl)+'</b>'+esc(tx.trim())+(x.e===0||last<(x.e||0)?' …':'')+'</div>'}).join('')+(s[1].length>60?'<p class="small">Showing the first 60.</p>':'');r.remove()}});

/* ---------- places and maps ---------- */""")
open(p,'w').write(s);print('ok')
