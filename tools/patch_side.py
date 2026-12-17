p='/home/user/site/index.html';s=open(p).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
rep("@media(max-width:640px){.phead{display:none}.v.prow{grid-template-columns:minmax(0,1fr);gap:6px}.prow .c2{padding-left:.8em;border-left:3px solid var(--line)}.tr2{display:inline}}",
""".ptop{position:sticky;top:-24px;z-index:3;background:var(--bg);padding-top:6px;margin:0 -4px 4px;padding-left:4px;padding-right:4px}
.pmode{display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-family:var(--ui);font-size:14px;color:var(--muted);margin-bottom:6px}
.pmode button{font:inherit;font-weight:700;color:var(--accent);background:none;border:1px solid var(--line);border-radius:999px;padding:6px 12px}
.pstk{display:none}
#text.stack .phead{display:none}#text.stack .pstk{display:inline}
#text.stack .v.prow{grid-template-columns:minmax(0,1fr);gap:6px}#text.stack .prow .c2{padding-left:.8em;border-left:3px solid var(--line)}#text.stack .tr2{display:inline}
@media(max-width:700px){#text.side:not(.stack) .v.prow{gap:10px;padding:8px 0}#text.side:not(.stack) .phead{gap:10px}#text.side:not(.stack){font-size:.92em}}
#sidebtn .i{width:24px}""")
rep("""    h+='<div class="phead"><span>'+TR[set.tr].n+'</span><span>'+TR[other()].n+'</span></div>';""",
"""    h+='<div class="ptop"><div class="pmode"><span class="pstk">'+TR[set.tr].n+' on top, '+TR[other()].n+' under it.</span><button data-pmode="1">'+(pStack()?'Put them in columns':'Put one under the other')+'</button><button data-side-off="1">Back to one Bible</button></div><div class="phead"><span>'+TR[set.tr].n+'</span><span>'+TR[other()].n+'</span></div></div>';""")
rep("""  $('#text').classList.toggle('side',!!O);""","""  $('#text').classList.toggle('side',!!O);$('#text').classList.toggle('stack',!!O&&pStack());$('#sidebtn').classList.toggle('on',!!O);""")
rep("""      <button class="ib" id="splitbtn" ""","""      <button class="ib" id="sidebtn" aria-label="Show King James and World English side by side" title="Both Bibles side by side"><svg class="i" viewBox="0 0 24 24"><rect x="2.5" y="4" width="8" height="16" rx="1.5"/><rect x="13.5" y="4" width="8" height="16" rx="1.5"/><path d="M4.5 8h4M4.5 11h4M4.5 14h4M15.5 8h4M15.5 11h4M15.5 14h4"/></svg></button>
      <button class="ib" id="splitbtn" """)
rep("""/* ---------- verse sheet ---------- */""","""/* parallel view */
function pStack(){return set.pmode==='stack'||(set.pmode!=='cols'&&innerWidth<480)}
function pRerender(){const top=$('#text .v[data-v]');let fv=null;const R=$('#reader').getBoundingClientRect().top;for(const el of $$('#text .v[data-v]')){if(el.getBoundingClientRect().bottom>R+40){fv=el;break}}
  renderChapter();if(fv){const el=$('#text .v[data-v="'+fv.dataset.v+'"]');if(el)el.scrollIntoView({block:'start'});$('#reader').scrollTop-=70}}
$('#sidebtn').onclick=()=>setTr(set.tr,!set.side);
document.addEventListener('click',e=>{if(e.target.closest('[data-pmode]')){set.pmode=pStack()?'cols':'stack';saveSet();pRerender();return}
  if(e.target.closest('[data-side-off]')){setTr(set.tr,false)}});
addEventListener('resize',()=>{if(set.side&&$('#text').classList.contains('side'))$('#text').classList.toggle('stack',pStack())});

/* ---------- verse sheet ---------- */""")
open(p,'w').write(s);print('ok')
