"""Ear Lab 0.49 ladder UI: self-checks (the builder's own; Fable verifies against the mock-ups).
Run: python3 tests/ladder_ui_test.py <repo dir>

  U1  the last-10 window (D10): Shown, Skipped and Nearly are not in it; the suggestion rule (8 of the last 10, next rung shown at the Stage, crosses a Stage with "Rung 5 starts Stage 5"),
      and the dot (EAR.reached) is earned once and stays
  U2  earLenLive (the palette's live lengths): every rung and metre, every legal bar of the engine is reachable length by length; the chosen length moves to the longest live shorter one
  E2E answering with the engine's own right answer through the UI marks right at every melody rung 4 to 12 (both settings at rung 9) and every rhythm rung 1 to 13 (0.52: internal 11-13 are places 1, 3, 6)
  V   the new views at 1366 and 390: 11 px floor, 44 px phone targets, no sideways scroll (.el-ltab, .el-ny, .el-len, .el-undo1, .el-mut, half rungs, .el-tile.tup, .grp.set buttons)
"""
import sys, asyncio, json, pathlib, re
REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'harness'))
import cjg
from playwright.async_api import async_playwright

N = [0]; FAILS = []
INFO = {}
def check(c, m):
    N[0] += 1
    if not c: FAILS.append(m)

PRE = "(()=>{S.level=6;document.querySelectorAll('#lvl button').forEach(b=>b.classList.toggle('on',+b.dataset.l===6));location.hash='ear';EAR.all=false;EAR.st={};room('ear')})()"
STUB = "window.earPlayKeep=window.earPlay;window.earPlay=()=>{}"

UNIT = """()=>{const o={};
 // U1 the window
 let rd={};['ok','ok','shown','skipped','nearly','ok','ok','ok','ok','ok','ok','miss','miss'].forEach(k=>ladRdPush(rd,'mel',4,k));
 o.win=rd.mel[4].join('');            // shown, skipped, nearly never enter
 o.rdy=[ladRdState({mel:{4:[1,1,1,1,1,1,1,1,0,0]}},'mel',4,[4,5]).ready,ladRdState({mel:{4:[1,1,1,1,1,1,1,0,0,0]}},'mel',4,[4,5]).ready,ladRdState({mel:{4:[1,1,1,1,1,1,1,1,1,1]}},'mel',4,[4]).ready];
 // the suggestion row: crosses a Stage and says so; not shown when not ready; shown once
 EAR.drill='mel';EAR.lvl.mel=4;EAR.rd={mel:{4:[1,1,1,1,1,1,1,1,0,1]}};EAR.reached={};EAR.sugSeen={};EAR.sugNow=false;EAR.done=true;
 earUiMarked('ok');o.now1=EAR.sugNow;o.html=earSugHTML('mel',4);o.reached=(EAR.reached.mel||[]).slice();
 EAR.sugNow=false;earUiMarked('ok');o.now2=EAR.sugNow;     // not again until the count has dropped and climbed back
 EAR.rd={mel:{4:[1,1,1,1,1,1,0,0,1,1]}};earUiMarked('miss');EAR.sugNow=false;o.html2=earSugHTML('mel',4);o.reachedKept=(EAR.reached.mel||[]).includes(4);
 EAR.rd={mel:{5:[1,1,1,1,1,1,1,1,1,1]},rhy:{}};EAR.drill='mel';EAR.lvl.mel=5;EAR.sugNow=true;EAR.sugSeen={};o.cross=earSugHTML('mel',5);   // 0.50: internal 5 -> 6 is rung 6 -> rung 9, Level 2 -> Level 3 (EARSLOT, re-tag 8)
 EAR.rd={};EAR.reached={};EAR.done=false;EAR.sugNow=false;
 return o}"""

LENLIVE = """()=>{const bad=[];let n=0;
 for(let l=4;l<=12;l++)for(let i=0;i<24;i++){const q=ladGenMel(l,Math.random);if(!q.cells&&l<4)continue;
  const T=ladTruthEntries(q,'mel');
  // every note of the right answer is live when it is its turn (the palette never forbids the true answer)
  for(let j=0;j<T.length;j++){const e=T[j],ents=T.slice(0,j);n++;if(!earLenLive(q,ents,'mel',e.t,e.s===null)){bad.push({l,j,t:e.t,rest:e.s===null,metre:q.metre});break}}
  // the chosen length moves to the longest live length shorter than it, else the shortest live one
  const P=ladPalette(q,[],'mel');if(!P.done){const live=earLiveSet(P,false),L=[...live].sort((a,b)=>a-b);n++;
   const big=earLenPick(live,99999),small=earLenPick(live,1);if(big!==L[L.length-1]||small!==L[0])bad.push({l,pick:[big,small,L]})}}
 return{n,bad:bad.slice(0,5),nbad:bad.length}}"""

E2E_MEL = """([l,mod,N])=>{const bad=[];let n=0;EAR.mod=mod;
 for(let i=0;i<N;i++){EAR.drill='mel';EAR.lvl.mel=l;EAR.q=null;EAR.done=false;EAR.res=null;earNew();const q=EAR.q;let stuck=null;
  const parts=q.l===11?['mel','bass']:['mel'];
  for(const part of parts){if(q.l===11&&EAR.part!==part)document.querySelector(`[data-earpart="${part}"]`).click();
   const T=ladTruthEntries(q,part);
   for(let j=0;j<T.length;j++){const e=T[j],idx=j+1;
    if(e.s===null){const b=document.querySelector(`[data-rest="${e.t}"]`);if(!b||b.getAttribute('aria-disabled')==='true'){stuck='rest '+e.t;break}b.click();continue}
    const lb=document.querySelector(`[data-len="${e.t}"]`);if(!lb||lb.getAttribute('aria-disabled')==='true'){stuck='length '+e.t+' not live at note '+j;break}
    if(lb.getAttribute('aria-checked')!=='true')lb.click();
    let nm=e.s;if(part==='mel'&&q.l===9&&mod==='move'&&q.readings&&idx>q.pivot)nm=q.readings.move[idx];
    const rb=document.querySelector(`[data-earsol="${nm}"]`);if(!rb){stuck='no row '+nm;break}rb.click();
    if(part==='mel'&&q.l===9&&mod==='move'&&q.readings&&idx===q.pivot){const m=document.querySelector('[data-earmut]');if(!m||m.disabled){stuck='no mutation button';break}m.click()}}
   if(stuck)break}
  if(stuck){bad.push({stuck,a:q.a.join(' ')});continue}
  if(!earFull(q)){bad.push({stuck:'not full',a:q.a.join(' ')});continue}
  earCheck();n++;if(EAR.res.kind!=='ok')bad.push({kind:EAR.res.kind,a:q.a.join(' ')});
  // Fable's verification: a right answer has no cross in its headline (Move do: the answer's line is not re-read through the student's mutation)
  else if(document.querySelector('#earResult .el-answer .pt.bad'))bad.push({headline:document.querySelector('#earResult .el-answer').textContent,a:q.a.join(' ')})}
 return{l,mod,n,nbad:bad.length,bad:bad.slice(0,3)}}"""

E2E_RHY = """([l,N])=>{const bad=[];let n=0;
 for(let i=0;i<N;i++){EAR.drill='rhy';EAR.lvl.rhy=l;EAR.q=null;EAR.done=false;EAR.res=null;earNew();const q=EAR.q;let stuck=null;
  for(const k of q.a){const b=document.querySelector(`.el-tile[data-earcell="${k}"]`);if(!b||b.disabled){stuck=k+(b?' disabled':' missing');break}b.click()}
  if(!stuck&&q.drums){const T=ladDrumOns(q.drums);for(const key of['kick','snare'])for(const t of T[key]){const b=document.querySelector(`[data-eardrum="${key}:${t}"]`);if(!b){stuck='drum '+key+t;break}b.click()}}
  if(stuck){bad.push({stuck,metre:q.metre,a:q.a.join(' ')});continue}
  earCheck();n++;if(EAR.res.kind!=='ok')bad.push({kind:EAR.res.kind,a:q.a.join(' ')});
  // Fable's verification: the time names at the reveal sit under their own bar (as many names in the answer's first bar as it has cells)
  else{const ss=[...document.querySelectorAll('#earCmpW .el-sys')],sv=(ss[1]||ss[0]).querySelector('svg'),want=earRhyBarsOf(q,q.a)[0].cells.length;if(sv&&sv.querySelectorAll('.melname').length!==want)bad.push({names:sv.querySelectorAll('.melname').length,want,a:q.a.join(' ')})}}
 return{l,n,nbad:bad.length,bad:bad.slice(0,3)}}"""

# a melody scene: write the first part of the right answer, optionally spoil one note, optionally check
SCENE = """([l,mod,frac,spoil,chk,wantS])=>{EAR.mod=mod;const want=wantS?new Function('q','return '+wantS):null;let q;
 for(let t=0;t<300;t++){EAR.drill='mel';EAR.lvl.mel=l;EAR.q=null;EAR.done=false;EAR.res=null;earNew();q=EAR.q;if(!want||want(q))break}
 const parts=q.l===11?['mel','bass']:['mel'];
 for(const part of parts){if(q.l===11&&EAR.part!==part)document.querySelector(`[data-earpart="${part}"]`).click();
  const T=ladTruthEntries(q,part),n=Math.floor(T.length*frac);
  for(let j=0;j<n;j++){const e=T[j],idx=j+1;if(e.s===null){document.querySelector(`[data-rest="${e.t}"]`).click();continue}
   const lb=document.querySelector(`[data-len="${e.t}"]`);if(lb.getAttribute('aria-checked')!=='true')lb.click();
   let nm=e.s;if(q.l===9&&mod==='move'&&q.readings&&idx>q.pivot)nm=q.readings.move[idx];
   if(spoil&&j===spoil&&part==='mel')nm=[...document.querySelectorAll('[data-earsol]')].map(x=>x.dataset.earsol).find(x=>x!==nm&&!/[a-z]{2}/.test(x))||nm;
   document.querySelector(`[data-earsol="${nm}"]`).click();
   if(q.l===9&&mod==='move'&&q.readings&&idx===q.pivot&&frac>.45)document.querySelector('[data-earmut]').click()}}
 if(chk)earCheck();return{l:q.l}}"""

SMALL = """()=>{const out=[];[...document.querySelectorAll('#earMain *')].forEach(e=>{if(!e.offsetParent&&!(e instanceof SVGElement))return;
 const t=[...e.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).length;if(!t)return;const cs=getComputedStyle(e),fs=parseFloat(cs.fontSize),r=e.getBoundingClientRect();
 if(r.width&&fs<10.95&&cs.visibility!=='hidden'&&cs.display!=='none'&&!(e instanceof SVGElement))out.push((e.className||e.tagName)+':'+e.textContent.trim().slice(0,16)+':'+fs)});
 document.querySelectorAll('#earMain svg text').forEach(t=>{const sv=t.closest('svg');if(!sv.getBoundingClientRect().width)return;const r=t.getBoundingClientRect(),fs=parseFloat(getComputedStyle(t).fontSize);
  const vb=sv.viewBox&&sv.viewBox.baseVal,sc=vb&&vb.width?sv.getBoundingClientRect().width/vb.width:1;if(fs*sc<10.9&&r.width)out.push('svg text '+t.textContent.slice(0,10)+':'+(fs*sc).toFixed(1))});return out}"""
TARGETS = """()=>{const bad=[];document.querySelectorAll('#earMain button').forEach(b=>{if(!b.offsetParent)return;const r=b.getBoundingClientRect();if(r.width<1||b.closest('.el-foot'))return;
 if(r.height<43.5||r.width<43.5)bad.push((b.className||b.tagName)+':'+b.textContent.trim().slice(0,14)+':'+Math.round(r.width)+'x'+Math.round(r.height))});return bad}"""
COUNT = "(s)=>document.querySelectorAll('#earMain '+s).length"
OVER = "document.documentElement.scrollWidth-innerWidth"

SEMI = "ladEntriesToLine(q,ladTruthEntries(q,'mel'),'mel').some(x=>x.dur===105)"
ONEBAR = "()=>earMelSystems(EAR.q,'mel').every(s=>s.filter(b=>b.bi>0).length===1)"
BARS = "()=>({sys:earMelSystems(EAR.q,'mel').map(s=>s.filter(b=>b.bi>0).length),map:[...document.querySelectorAll('#earMain .el-sysmap button')].length,many:!!document.querySelector('#earMain .el-sysmap.many')})"
RESTKEYS = "()=>{const g=t=>{const b=document.querySelector(`[data-rest=\"${t}\"]`);return b?b.innerHTML:null};return{r16:g(105),r8:g(210)}}"
DOUBLE = "()=>[...document.querySelectorAll('#earMain .el-len')].filter(b=>b.offsetParent&&getComputedStyle(b).borderLeftStyle==='double').map(b=>b.dataset.rest||b.dataset.len)"
KEY2 = "()=>{const b=document.querySelector('#earMain [data-earsol]');b.focus();const lens=[...document.querySelectorAll('#earMain .el-len:not(.rest)')].filter(x=>x.getAttribute('aria-disabled')!=='true');if(lens.length<2)return{err:'fewer than two live lengths'};EAR.len=+lens[lens.length-1].dataset.len;const before=EAR.len;b.dispatchEvent(new KeyboardEvent('keydown',{key:'1',bubbles:true}));return{before,after:EAR.len,first:+lens[0].dataset.len,focused:document.activeElement===b}}"

# N1 (Fable's sign-off): one bar to a system: the bar map names the bar, the reveal labels say "bar n"
MAPTXT = "()=>[...document.querySelectorAll('#earMain .el-sysmap button')].map(b=>({t:b.childNodes[0].textContent,a:b.getAttribute('aria-label')}))"
LABELS = "()=>[...document.querySelectorAll('#earMel svg text:not(.melsol)')].map(t=>t.textContent)"
# N2 (Fable's sign-off): rung 11, the bass's marks count from the bass's own do. The expectation is worked out here from the MIDI notes, not from earBassOff.
BASS11 = """(n)=>{const o={items:0,off:{},bad:[],sent:0,rows:0,ladSet:[]};const dm=q=>q.doMidi||ladDo(q.key.do);
 const write=(q,part,spoilAt)=>{const T=ladTruthEntries(q,part),entered=[];for(let j=0;j<T.length;j++){const e=T[j];let nm=e.s;
   const lb=document.querySelector(`[data-len="${e.t}"]`);if(lb.getAttribute('aria-checked')!=='true')lb.click();
   if(spoilAt===j)nm=[...document.querySelectorAll('[data-earsol]')].map(x=>x.dataset.earsol).find(x=>x!==nm&&!/[a-z]{2}/.test(x))||nm;
   document.querySelector(`[data-earsol="${nm}"]`).click();entered.push(nm)}return entered};
 for(let it=0;it<n;it++){const mode=it%2?'min':'maj';let q;
  for(let t=0;t<600;t++){EAR.drill='mel';EAR.lvl.mel=11;EAR.q=null;EAR.done=false;EAR.res=null;earNew();q=EAR.q;if(q.mode===mode)break}
  if(q.mode!==mode)continue;o.items++;
  if(EAR.part!=='mel')document.querySelector('[data-earpart="mel"]').click();
  const melEntered=write(q,'mel',-1);
  document.querySelector('[data-earpart="bass"]').click();
  const rowsNow=()=>[...document.querySelectorAll('#earMain .earlad [data-earsol]')].map(b=>({s:b.dataset.earsol,t:b.querySelector('b').textContent,a:b.getAttribute('aria-label')}));
  let R=rowsNow();const L=Object.fromEntries(R.map(r=>[r.s,r]));o.rows+=R.length;
  const firstS=ladFirst(q,'bass').s,b0=q.bass[0].midi,dob=b0+(mode==='min'?3:0),oct=(dm(q)-dob)/12;
  o.off[oct]=(o.off[oct]||0)+1;
  if(!Number.isInteger(oct)||oct<0||oct>2)o.bad.push('the bass home note is not a whole number of octaves below the melody do: '+oct);
  if(!L[firstS]||L[firstS].t!==(mode==='min'?'l,':'d'))o.bad.push(`first bass note ${firstS} shows ${L[firstS]&&L[firstS].t}, expected ${mode==='min'?'l,':'d'} (${mode}, ${oct} octaves)`);
  const ln=document.querySelector('#earMain .el-lnote'),want=oct===0?'':oct===1?'one octave':'two octaves';
  if(oct===0?!!ln:!(ln&&ln.textContent.includes(want+' below the melody')&&ln.textContent.startsWith('In the bass, d is the do')))o.bad.push(`the line above the ladder for ${oct} octaves reads ${ln&&ln.textContent}`);
  R.forEach(r=>{const low=(r.t.match(/,/g)||[]).length>0,high=(r.t.match(/'/g)||[]).length>0;if(/ low/.test(r.a)!==low||/ high/.test(r.a)!==high)o.bad.push(`aria "${r.a}" disagrees with the drawn name ${r.t}`)});
  const bassEntered=write(q,'bass',Math.min(1,ladTruthEntries(q,'bass').length-1));
  // names under the stave: the melody's (unchanged) and the bass's, each equal to the ladder row's text
  const have=[...document.querySelectorAll('#earMel text.melsol')].map(t=>t.textContent).sort().join('|');
  const expect=[ladFirst(q,'mel').s,...melEntered,...[firstS,...bassEntered].map(x=>L[x]?L[x].t:'?'+x)].sort().join('|');
  const sub=(a,b)=>{const m={};b.forEach(x=>m[x]=(m[x]||0)+1);return a.every(x=>m[x]-->0)};   // a phone draws one system, the desk all of them
  if(innerWidth>=761?have!==expect:!(have&&sub(have.split('|'),expect.split('|'))))o.bad.push(`stave names at entry ${have} vs ${expect}`);
  if(earFull(q)){earCheck();const tx=(document.querySelector('#earMain .el-teach')||{}).textContent||'';
   const m=/Bass, (?:bar(?: \\(US: measure\\))? \\d+|the upbeat): the \\w+ note is (\\S+): you wrote (\\S+?)\\./.exec(tx);
   if(m){o.sent++;const set=new Set(rowsNow().map(r=>r.t));if(!set.has(m[1])||!set.has(m[2]))o.bad.push(`Bass sentence names ${m[1]} / ${m[2]}, not ladder names: ${tx.slice(0,160)}`)}
   // at the reveal the bass names under the staves are still the shown names: each shown name is drawn as often as the answer needs, and an engine name that differs is not drawn unless the melody uses it
   const rv=[...document.querySelectorAll('#earMel text.melsol')].map(t=>t.textContent),eng=[firstS,...ladTruthEntries(q,'bass').map(e=>e.s)],cnt=(a,x)=>a.filter(t=>t===x).length,melN=[ladFirst(q,'mel').s,...ladTruthEntries(q,'mel').map(e=>e.s),...melEntered];
   const need={};eng.forEach(x=>{const t=L[x]?L[x].t:x;need[t]=(need[t]||0)+1});
   if(innerWidth>=761)for(const t in need)if(cnt(rv,t)<need[t])o.bad.push(`at the reveal ${t} is drawn ${cnt(rv,t)} times, the answer needs ${need[t]}`);
   eng.forEach(x=>{if(L[x]&&L[x].t!==x&&!melN.includes(x)&&!Object.keys(need).includes(x)&&cnt(rv,x)>0)o.bad.push(`the engine's name ${x} is drawn at the reveal where ${L[x].t} should be`)})}}
 return o}"""
async def page(b, w, h):
    pg = await b.new_page(viewport={'width': w, 'height': h})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    await pg.route('**/*', cjg.make_route(REPO))
    await pg.goto('http://app/index.html'); await pg.wait_for_timeout(900)
    await pg.evaluate(PRE); await pg.evaluate(STUB)
    return pg, errs

# N3 (Fable's re-check): rung 11 on a phone, the bar map counts the bass too. One note of one part is wrong, in a system after the first.
N3 = """([part,seed])=>{EAR.mod='home';EAR.sysSel=null;let q,sys,at=-1,j0=-1;
 for(let t=0;t<600;t++){EAR.drill='mel';EAR.lvl.mel=11;EAR.q=null;EAR.done=false;EAR.res=null;earNew();q=EAR.q;sys=earMelSystems(q,'mel');if(sys.length<3)continue;
  const sp=earMelSplit(q,ladTruthEntries(q,part).length?earMelTruth(q,part):[],part),first=sys[0].map(b=>b.bi);
  at=-1;sp.forEach((arr,bi)=>{if(at<0&&!first.includes(bi)){const x=arr.find(x=>!x.rest);if(x){at=bi;j0=x.j}}});if(at>=0)break}
 for(const pt of['mel','bass']){if(EAR.part!==pt)document.querySelector(`[data-earpart="${pt}"]`).click();
  const T=ladTruthEntries(q,pt);
  for(let j=0;j<T.length;j++){const e=T[j];if(e.s===null){document.querySelector(`[data-rest="${e.t}"]`).click();continue}
   const lb=document.querySelector(`[data-len="${e.t}"]`);if(lb.getAttribute('aria-checked')!=='true')lb.click();
   let nm=e.s;if(pt===part&&j===j0)nm=[...document.querySelectorAll('[data-earsol]')].map(x=>x.dataset.earsol).find(x=>x!==nm&&!/[a-z]{2}/.test(x))||nm;
   document.querySelector(`[data-earsol="${nm}"]`).click()}}
 earCheck();const bi=sys.findIndex(s=>s.some(b=>b.bi===at));
 return{ok:!!EAR.res&&!EAR.res.mark.ok,bi,nsys:sys.length,map:[...document.querySelectorAll('#earMain .el-sysmap button')].map(b=>({a:b.getAttribute('aria-label'),p:b.getAttribute('aria-pressed'),bad:!!b.querySelector('.bad')}))}}"""

async def run(p):
    b = await cjg.launch(p)
    pg, errs = await page(b, 1366, 900)
    # ---- U1
    o = await pg.evaluate(UNIT)
    check(o['win'] == '1111111100' or o['win'] == '11111111' + '00' or o['win'] == '1111111100', f"U1 window {o['win']}")
    check(o['rdy'] == [True, False, False], f"U1 ready {o['rdy']}")
    # 0.50: internal rung 4 is rung 5 and internal 5 is rung 6, both Level 2: the suggestion stays inside the level
    check(o['now1'] is True and 'Ready for rung 6?' in o['html'] and 'starts Level' not in o['html'], f"U1 suggestion row {o['html'][:200]}")
    check(o['reached'] == [4], f"U1 dot earned {o['reached']}")
    check(o['now2'] is False, 'U1 the row shows once per climb')
    check(o['reachedKept'] is True, 'U1 the dot stays once earned')
    # 0.50 ICfix: after internal rung 5 (place 6) the next written rung by place is internal 13 (place 7, natural minor, Level 3)
    check('Rung 7 starts Level 3' in o['cross'] and 'Ready for rung 7?' in o['cross'] and 'data-earlv="13"' in o['cross'], f"U1 a suggestion that crosses a level says so {o['cross'][-300:]}")
    # ---- U2
    o = await pg.evaluate(LENLIVE)
    check(o['nbad'] == 0, f"U2 earLenLive over {o['n']} checks: {o['bad']}")
    # ---- E2E
    for l in range(4, 13):
        for mod in (('home', 'move') if l == 9 else ('home',)):
            r = await pg.evaluate(E2E_MEL, [l, mod, 12])
            check(r['nbad'] == 0 and r['n'] == 12, f"E2E melody rung {l} ({mod}): {r}")
    for l in [*range(1, 11), 11, 12, 13]:   # 0.52 A7: places 1, 3 and 6 (internal 11, 12, 13)
        r = await pg.evaluate(E2E_RHY, [l, 25])
        check(r['nbad'] == 0 and r['n'] == 25, f"E2E rhythm rung {l}: {r}")
    check(not errs, f'page errors {errs[:3]}')
    await pg.close()
    # ---- V: the new views
    VIEWS = [('mel entry r6', 6, 'home', .6, 0, 0, None), ('mel result r6', 6, 'home', 1, 3, 1, None),
             ('mel r7 gauge result', 7, 'home', 1, 5, 1, 'q.aug2&&q.aug2.length'), ('mel r8 entry', 8, 'home', .5, 0, 0, None),
             ('mel r9 move entry', 9, 'move', .7, 0, 0, "q.readings&&q.kind==='M-V'"), ('mel r9 move result', 9, 'move', 1, 0, 1, "q.readings&&q.kind==='M-V'"),
             ('mel r10', 10, 'home', .5, 0, 0, None), ('mel r11', 11, 'home', .5, 0, 0, None), ('mel r12', 12, 'home', .5, 0, 0, None)]
    for w, h in ((1366, 900), (390, 844)):
        pg, errs = await page(b, w, h)
        for tag, l, mod, frac, spoil, chk, want in VIEWS:
            await pg.evaluate(SCENE, [l, mod, frac, spoil, bool(chk), want]); await pg.wait_for_timeout(150)
            t = f'{w}px {tag}'
            check(not await pg.evaluate(SMALL), f'{t}: text under 11 px {(await pg.evaluate(SMALL))[:3]}')
            check(await pg.evaluate(OVER) <= 0, f'{t}: sideways scroll {await pg.evaluate(OVER)}')
            check(await pg.evaluate(COUNT, '.el-ltab') == 7 and await pg.evaluate(COUNT, '.el-lgr button, .el-lgr .el-ny') >= 8 and await pg.evaluate(COUNT, '.el-rungline') == 1, f'{t}: picker and rung line')
            if not chk: check(await pg.evaluate(COUNT, '.el-len') >= (1 if l == 11 else 3), f'{t}: palette cells')
            if mod == 'move' and not chk: check(await pg.evaluate(COUNT, '.el-mut') == 1, f'{t}: mutation button only under Move do')
            if mod == 'home' and l == 9: check(await pg.evaluate(COUNT, '.el-mut') == 0, f'{t}: no mutation button under Keep home do')
            if w < 500:
                tg = await pg.evaluate(TARGETS); check(not tg, f'{t}: targets under 44 px {tg[:5]}')
        # M1 / M2 / S6: semiquavers get a system to themselves when two bars would crowd them
        for tag, metre in (('4/4', "q.metre==='4/4'"), ('3/4', "q.metre==='3/4'")):
            await pg.evaluate(SCENE, [12, 'home', .4, 0, False, metre + '&&' + SEMI]); await pg.wait_for_timeout(150)
            t = f'{w}px r12 semiquavers {tag}'
            bs = await pg.evaluate(BARS)
            # one bar to a system at both widths and in both metres: at 1366 the stave is about 440 px, never wide enough for two bars of semiquavers (Fable's sign-off, Should 2)
            check(all(n == 1 for n in bs['sys']), f'{t}: bars to a system {bs}')
            if w < 500:
                check(bs['map'] == len(bs['sys']) and bs['map'] >= 2, f'{t}: one bar-map button per bar {bs}')
                check(bs['many'] == (bs['map'] > 6), f'{t}: bar map scrolls above six {bs}')
                tg = await pg.evaluate(TARGETS); check(not tg, f'{t}: targets under 44 px {tg[:5]}')
            check(await pg.evaluate(OVER) <= 0, f'{t}: sideways scroll {await pg.evaluate(OVER)}')
            check(not await pg.evaluate(SMALL), f'{t}: text under 11 px')
            rk = await pg.evaluate(RESTKEYS); check(rk['r16'] and rk['r8'] and rk['r16'] != rk['r8'], f'{t}: the semiquaver rest key is not the quaver rest key')
            check(len(await pg.evaluate(DOUBLE)) == 1, f'{t}: the double rule stands before the first rest key only {await pg.evaluate(DOUBLE)}')
            k = await pg.evaluate(KEY2); check('err' not in k and k['before'] != k['first'] and k['after'] == k['first'], f'{t}: digit 1 with focus on a ladder row moves the length from {k.get("before")} to the shortest {k}')
        # a result with semiquavers (one bar a system too)
        await pg.evaluate(SCENE, [12, 'home', 1, 0, True, "q.metre==='4/4'&&" + SEMI]); await pg.wait_for_timeout(150)
        check(await pg.evaluate(OVER) <= 0, f'{w}px r12 semiquaver result: sideways scroll')
        check(not await pg.evaluate(SMALL), f'{w}px r12 semiquaver result: text under 11 px')
        # S4: rung 11 bass ladder names count from the bass's own do, said once; the engine's names unchanged
        await pg.evaluate(SCENE, [11, 'home', 0, 0, False, None]); await pg.evaluate("document.querySelector('[data-earpart=\"bass\"]').click()"); await pg.wait_for_timeout(150)
        sb = await pg.evaluate("()=>({note:document.querySelectorAll('#earMain .el-lnote').length,marks:[...document.querySelectorAll('#earMain .earlad [data-earsol]')].map(b=>b.dataset.earsol+'>'+b.querySelector('b').textContent)})")
        check(sb['note'] == 1, f'{w}px r11 bass: the note about octave marks shows once {sb["note"]}')
        check(all(x.split('>')[0].replace(',', '').replace("'", '') == x.split('>')[1].replace(',', '').replace("'", '') for x in sb['marks']), f'{w}px r11 bass: only the marks change, never the syllable')
        # N2: over 64 rung 11 items (32 major, 32 minor) the bass names come from the bass's own do, on the ladder, under the stave, in the sentence and in the aria words
        bo = await pg.evaluate(BASS11, 64)
        check(bo['items'] >= 60, f'{w}px r11 bass: {bo["items"]} items checked (self-check: at least 60)')
        check(not bo['bad'], f'{w}px r11 bass names: {bo["bad"][:3]}')
        check(len([k for k in bo['off'] if bo['off'][k]]) >= 2, f'{w}px r11 bass: the offset is not one fixed number {bo["off"]} (self-check)')
        check(bo['sent'] >= 20, f'{w}px r11 bass: {bo["sent"]} "Bass, bar n" sentences read (self-check: at least 20)')
        INFO[f'{w}px r11 bass items / offsets (octaves below the melody do) / sentences'] = f'{bo["items"]} / {bo["off"]} / {bo["sent"]}'
        # N1: one bar to a system: the bar map and the reveal labels name the bar
        for cs, want in (('entry', .4), ('result', 1)):
            await pg.evaluate(SCENE, [12, 'home', want, 0, cs == 'result', "q.anac&&" + SEMI]); await pg.wait_for_timeout(150)
            has_up = await pg.evaluate("!!EAR.q.anac")
            check(has_up, f'{w}px r12 semiquavers with an upbeat ({cs}) could be staged (self-check)')
            if w < 500 and cs == 'entry':
                mp = await pg.evaluate(MAPTXT)
                check(mp and mp[0]['t'] == '1' and mp[0]['a'].startswith('Bar 1, with the upbeat') and all(x['t'] != 'up' for x in mp), f'{w}px r12 bar map, one bar a system with the upbeat: first button "1", aria "Bar 1, with the upbeat" {mp[:2]}')
                check(all(re.fullmatch(r'\d+', x['t']) and x['a'].startswith('Bar ' + x['t']) for x in mp), f'{w}px r12 bar map: a number and "Bar n" for every button {mp}')
            if cs == 'result':
                lb = await pg.evaluate(LABELS)
                check(lb and not any(re.search(r'bars \d+$', x, re.I) for x in lb) and any(re.search(r'bar \d+$', x, re.I) for x in lb), f'{w}px r12 reveal labels: "bar n" for one bar, never "bars n" {lb}')
                check(any(re.search(r'upbeat . bar 1$', x, re.I) for x in lb) or w < 500, f'{w}px r12 reveal labels: the first system reads "upbeat · bar 1" {lb}')
        # the picker (0.50 V10): seven level tabs and 21 slots at every learner level; the old chip and tabs are gone
        await pg.evaluate("EAR.drill='mel';EAR.lvl.mel=4;EAR.q=null;EAR.done=false;S.level=4;EAR.all=false;renderEar()")
        check(await pg.evaluate(COUNT, '.el-lg') == 7 and await pg.evaluate(COUNT, '.el-bandmore, .el-bandtab, .el-band, .el-all, .el-rungs') == 0, f'{w}px picker: seven level groups, no band chip at Stage 4')
        check(await pg.evaluate("()=>{const g=document.querySelectorAll('.el-lgr button').length+[...document.querySelectorAll('.el-ny')].reduce((s,e)=>s+(+e.style.getPropertyValue('--n')||1),0);return g}") == 21, f'{w}px picker: 21 slots')
        # rhythm views
        await pg.evaluate("S.level=6;EAR.all=false")
        for l in (4, 7, 8, 9, 10, 11, 12, 13):
            await pg.evaluate("""(l)=>{EAR.drill='rhy';EAR.lvl.rhy=l;EAR.q=null;EAR.done=false;EAR.res=null;earNew()}""", l); await pg.wait_for_timeout(120)
            t = f'{w}px rhythm r{l}'
            check(not await pg.evaluate(SMALL), f'{t}: text under 11 px {(await pg.evaluate(SMALL))[:3]}')
            check(await pg.evaluate(OVER) <= 0, f'{t}: sideways scroll {await pg.evaluate(OVER)}')
            if l >= 7: check(await pg.evaluate(COUNT, '.grp.set .el-seg button') == 2, f'{t}: names setting from rung 7')
            if l < 7: check(await pg.evaluate(COUNT, '.grp.set') == 0, f'{t}: no names setting below rung 7')
            if w < 500:
                tg = await pg.evaluate(TARGETS); check(not tg, f'{t}: targets under 44 px {tg[:5]}')
            await pg.evaluate("earCheck()") if await pg.evaluate("earFull(EAR.q)") else await pg.evaluate("earMark(false,null);renderEar()")
            await pg.wait_for_timeout(120)
            check(not await pg.evaluate(SMALL), f'{t} result: text under 11 px {(await pg.evaluate(SMALL))[:3]}')
            check(await pg.evaluate(OVER) <= 0, f'{t} result: sideways scroll')
        # S1 (phones) and the desktop lanes: rhythm rung 10
        await pg.evaluate("S.level=6;EAR.all=false;EAR.drill='rhy';EAR.lvl.rhy=10;EAR.q=null;EAR.done=false;EAR.res=null;earNew()"); await pg.wait_for_timeout(150)
        nb = await pg.evaluate("EAR.q.barLen.length")
        if w < 500:
            L = await pg.evaluate("()=>({halves:document.querySelectorAll('#earMain .el-half').length,rows:[...document.querySelectorAll('#earMain .el-half')].map(h=>{const r=[...h.querySelectorAll('.el-hrow')].map(x=>x.getBoundingClientRect());const c=h.querySelector('.el-dcell').getBoundingClientRect();return[r.length,r[1].top>=r[0].bottom-1,Math.round(c.width),Math.round(c.height),h.querySelectorAll('.el-dcell').length]})})")
            check(L['halves'] == 2 * nb, f'{w}px rhythm r10: a kick row over a snare row for each half bar {L}')
            check(all(r[0] == 2 and r[1] and r[3] >= 44 and r[2] >= 44 and r[4] == 8 for r in L['rows']), f'{w}px rhythm r10: rows stacked, cells at least 44 px {L["rows"][:2]}')
        else:
            check(await pg.evaluate(COUNT, '.el-half') == 0 and await pg.evaluate(COUNT, '.el-lane') == 2, f'{w}px rhythm r10: desktop lanes unchanged')
        # S2: the 5/4 and 7/8 reveal pairs line 1 of yours over line 1 of the answer
        for metre in ('5/4', '7/8'):
            ok = await pg.evaluate("""(m)=>{let q=null;for(let t=0;t<600;t++){EAR.drill='rhy';EAR.lvl.rhy=9;EAR.q=null;EAR.done=false;EAR.res=null;earNew();if(EAR.q.metre===m){q=EAR.q;break}}
              if(!q)return null;for(const k of q.a){const b=document.querySelector(`.el-tile[data-earcell="${k}"]`);if(!b||b.disabled)return 'tile '+k;b.click()}earCheck();return 'ok'}""", metre)
            if ok != 'ok': check(ok is None, f'{w}px {metre} reveal could not be staged {ok}'); continue
            await pg.wait_for_timeout(150)
            if w >= 500:
                P = await pg.evaluate("()=>{const c=document.querySelector('#earCmpW');const ss=[...c.querySelectorAll('.el-sys')].map(x=>x.getBoundingClientRect());return{paired:c.classList.contains('paired'),n:ss.length,order:ss.every((r,i)=>i===0||r.top>=ss[i-1].top-1),first:[ss[0].top,ss[1].top,ss[0].bottom]}}")
                check(P['paired'] and P['n'] % 2 == 0 and P['first'][1] >= P['first'][2] - 1 and P['first'][1] - P['first'][2] < 60, f'{w}px {metre} reveal: line 1 of yours sits over line 1 of the answer {P}')
            check(await pg.evaluate(OVER) <= 0, f'{w}px {metre} reveal: sideways scroll')
        # S3: the rung 11 sentence names the place
        await pg.evaluate(SCENE, [11, 'home', 1, 3, True, None]); await pg.wait_for_timeout(150)
        tx = await pg.evaluate("()=>{const e=document.querySelector('#earMain .el-teach');return e?e.textContent:''}")
        check(re.search(r'Melody, (bar(?: \(US: measure\))? \d+|the upbeat): the \w+ note is \S+: you wrote', tx) is not None, f'{w}px r11 wrong note: the sentence names the place {tx[:120]}')
        # N3: rung 11, a wrong note in one part only, in a system after the first: that system's button says so and is the open one
        if w < 500:
            for part in ('bass', 'mel'):
                r = await pg.evaluate(N3, [part, 0]); await pg.wait_for_timeout(150)
                check(r['ok'] and r['bi'] > 0, f'{w}px r11 {part} wrong: could be staged outside the first system (self-check) {r}')
                m = r['map']; i = r['bi']
                check(len(m) == r['nsys'] and m[i]['bad'] and 'an error here' in m[i]['a'], f'{w}px r11 {part} wrong: the button for its system has the bad mark and "an error here" {m}')
                check([k for k, x in enumerate(m) if x['p'] == 'true'] == [i], f'{w}px r11 {part} wrong: the reveal opens on that system {m}')
                check(sum(x['bad'] for x in m) == 1 and sum('an error here' in x['a'] for x in m) == 1, f'{w}px r11 {part} wrong: no other button is marked {m}')
        check(not errs, f'{w}px page errors {errs[:3]}')
        await pg.close()
    await b.close()

async def main():
    async with async_playwright() as p:
        await run(p)
    print(json.dumps({'checks': N[0], 'info': INFO, 'failures': FAILS[:30], 'n_failures': len(FAILS)}, indent=1, ensure_ascii=False))
    sys.exit(1 if FAILS else 0)
asyncio.run(main())
