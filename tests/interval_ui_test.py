"""0.57 step 2: UI checks for the lean Intervals & Aural Gym tab (register IV4, IV5, IV6, IV11, L143, L144). The builder's own self-checks.
Run: python3 tests/interval_ui_test.py <repo dir>

  a  the pill "Learn why ..." and "(d5)" show only for A4; every other interval gets the quiet pill only when another spelling can be written
  b  the "Same sound, other spelling" strip draws for every start pad x interval x direction (17 x 12 x 3) without errors: one stave per
     available spelling, a plain line (the engine's reason, no stave) for a spelling that would need three accidentals, "Very rare" and the
     reason only when a double sign is needed from this start AND the spelling is rated rare (never for d7), no stave scrolls sideways
  c  Together plays two notes at once; Play it again repeats it; "Hear both" plays this page's spelling and then each other spelling
  d  the fold-out is closed except for A4; the pill opens it and moves focus to its summary; Enter on the summary toggles it;
     its three steps never say key / key signature / circle / fifths; the nickname shows only in step 2 for A4 and nowhere else on the tab
  e  "Where this leads" is closed by default, has 5 numbered lines; steps with a target are links that navigate, steps without are plain text
  f  phone (390 px): no sideways scroll and every button, link, summary and tick label is at least 44 px tall, in every state of the tab
  g  focus ring: a 2 px solid outline on keyboard focus (picker cell, pill, summary, trail link, Gym chip)
  h  picker: 12 cells in size order, role=option, one selected; the small numeral marks exactly the intervals above the level;
     arrow keys, Home and End move focus; Enter selects and focus stays on the cell
  i  no page errors and no console errors
  j  Gym: 12 unique chips at Level 7, none says Tritone, A4 chip reads A4; one tally in the card head; the Ear Lab's tally keeps its size
  k  no sideways scroll at 390, 768, 1100, 1280, 1440 px
  l  every CSS rule of the 0.57 block starts with #kp-intervals (nothing can leak into another room)
"""
import sys, asyncio, json, re, pathlib
REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'harness'))
import cjg
from playwright.async_api import async_playwright

N = [0]; FAILS = []
def ck(c, m):
    N[0] += 1
    if not c: FAILS.append(m)

OPEN = "KS.tab='intervals';location.hash='keys';room('keys');renderKeysRoom()"

async def page(b, w, errs, h=900):
    pg = await b.new_page(viewport={'width': w, 'height': h})
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' else None)
    await pg.route('**/*', cjg.make_route(REPO))
    await pg.goto('http://app/index.html'); await pg.wait_for_timeout(900)
    await pg.evaluate('()=>{' + OPEN + '}'); await pg.wait_for_timeout(300)
    return pg

async def main():
    # ---- l: static scope check
    src = (REPO / 'index.html').read_text()
    a = src.find('0.57 step 2 (IV11, L144): Intervals & Aural Gym, the lean pass'); z = src.find('</style></head>')
    ck(a > 0 and z > a, 'l: the 0.57 CSS block was not found')
    css = re.sub(r'/\*.*?\*/', '', src[src.find('*/', a) + 2:z], flags=re.S)
    css = re.sub(r'url\("[^"]*"\)', 'url()', css)
    flat = re.sub(r'@media[^{]*\{((?:[^{}]*\{[^{}]*\})*)\s*\}', r'\1', css)
    sels = [s.strip() for s in re.findall(r'([^{}]+)\{[^{}]*\}', flat)]
    ck(len(sels) > 100, f'l: only {len(sels)} rules parsed')
    for s in sels:
        tops = re.split(r',(?![^()]*\))', s)   # commas inside :is(...) belong to one selector
        for t in tops:
            ck(t.strip().startswith('#kp-intervals'), f'l: rule not scoped to the tab: {t.strip()[:80]}')
    ck('gradient' not in css and 'blur(' not in css and 'text-shadow' not in css, 'l: gradient, blur or glow in the tab CSS')

    async with async_playwright() as p:
        b = await cjg.launch(p); errs = []
        pg = await page(b, 1280, errs)

        # ---- a
        A = await pg.evaluate("""()=>{const o=[];for(const st of PADS.flat())for(const iv of IVS){KS.iv={start:st,k:iv.k,dir:'up'};renderIntervals();const p=document.querySelector('#ivPill button');
          o.push({st,k:iv.k,pill:p?p.textContent:null,quiet:p?p.classList.contains('quiet'):null,also:document.getElementById('ivAlso').textContent.trim(),name:document.getElementById('ivName').textContent,code:document.getElementById('ivCode').textContent,
            avail:ivAlt(iv,st,'up').some(x=>!x.unavailable),head:document.querySelector('#kp-intervals .ivname').textContent.replace(/\\s+/g,' ').trim()})}return{o,pill:IVEXPL.pill,other:IVEXPL.other}}""")
        for r in A['o']:
            w = f"{r['st']} {r['k']}"
            if r['k'] == 'A4':
                ck(r['pill'] == A['pill'] and r['quiet'] is False, f"a: {w}: the A4 pill reads '{r['pill']}'")
                ck(r['also'] == '(d5)' and r['head'] == 'augmented 4th (A4) (d5)', f"a: {w}: heading '{r['head']}'")
            else:
                ck(r['also'] == '' and '(d5)' not in r['head'], f"a: {w}: another code shows beside the name: '{r['head']}'")
                ck(r['pill'] != A['pill'], f"a: {w}: the A4 pill shows on another interval")
                ck((r['pill'] == A['other'] and r['quiet']) if r['avail'] else r['pill'] is None, f"a: {w}: quiet pill '{r['pill']}' but available alternative = {r['avail']}")
            ck(r['code'] == f"({r['k']})", f"a: {w}: code '{r['code']}'")

        # ---- b
        B = await pg.evaluate("""()=>{const o=[];const orig=window.play;window.play=()=>{};for(const st of PADS.flat())for(const iv of IVS)for(const dir of ['up','down','harm']){let err=null;KS.iv={start:st,k:iv.k,dir};try{renderIntervals()}catch(e){err=String(e)}
          const A=ivAlt(iv,st,dir),box=document.getElementById('ivSame'),figs=[...box.querySelectorAll('figure')];
          o.push({st,k:iv.k,dir,err,alts:A.map(x=>({k:x.k,n:x.n,un:x.unavailable,dbl:x.dbl,how:x.how,reason:x.reason||'',rr:(x.alt&&x.alt.reason)||'',when:x.when})),
            figs:figs.map(f=>({n:f.querySelector('b').textContent,sp:f.querySelector('.sp').textContent,tag:(f.querySelector('.tag')||{}).textContent||'',when:f.querySelector('.when').textContent,svg:!!f.querySelector('svg')})),
            notes:[...box.querySelectorAll('.ivnote')].map(e=>e.textContent),only:!!document.getElementById('ivOnly'),hear:(box.querySelector('[data-ivhear]')||{}).textContent||'',
            scroll:[...document.querySelectorAll('#kp-intervals .staff')].filter(e=>e.scrollWidth>e.clientWidth+1||/scroll/.test(e.textContent)).length,
            start:pretty(st),stave:!!document.querySelector('#ivStaff svg'),lit:document.querySelectorAll('#ivKb .kbw .lit').length})}window.play=orig;return o}""")
        ck(len(B) == 17 * 12 * 3, f'b: {len(B)} states, expected {17 * 12 * 3}')
        n_un = n_rare = n_only = 0
        for r in B:
            w = f"{r['st']} {r['k']} {r['dir']}"
            ck(r['err'] is None, f"b: {w}: render threw {r['err']}")
            ok = [x for x in r['alts'] if not x['un']]; un = [x for x in r['alts'] if x['un']]
            ck(len(r['figs']) == 1 + len(ok), f"b: {w}: {len(r['figs'])} staves for {len(ok)} available alternatives")
            ck(all(f['svg'] for f in r['figs']) and r['stave'], f"b: {w}: a stave is missing")
            ck(r['scroll'] == 0, f"b: {w}: {r['scroll']} stave(s) scroll sideways")
            ck(r['lit'] == 2, f"b: {w}: {r['lit']} keys marked on the keyboard")
            ck([f['n'] for f in r['figs'][1:]] == [x['n'] for x in ok], f"b: {w}: strip names {[f['n'] for f in r['figs']]}")
            for f, x in zip(r['figs'][1:], ok):
                ck(f['when'] == x['when'] or x['when'][:30] in f['when'], f"b: {w}: {x['k']} lacks its 'when' sentence")
                rare = x['dbl'] and x['how'] == 'rare'
                ck((f['tag'] == 'Very rare') == rare, f"b: {w}: {x['k']} tag '{f['tag']}' but dbl={x['dbl']} how={x['how']}")
                key = x['rr'].split('needs ')[1][:40] if 'needs ' in (x['rr'] or '') else None  # the accidental named in the reason (unique per alternative)
                shown = bool(key) and any(key in n for n in r['notes'])
                ck(shown == bool(rare), f"b: {w}: {x['k']} 'why so rare' shown={shown}, expected {rare}")
                if x['k'] == 'd7':
                    ck(f['tag'] == '' and 'rare' not in ' '.join(r['notes']).lower(), f"b: {w}: d7 is labelled rare")
                ck(f['sp'].startswith(r['start'].replace('𝄪', ' double sharp').replace('𝄫', ' double flat') + ' to '), f"b: {w}: label '{f['sp']}' does not start from {r['start']}")
                n_rare += rare
            for x in un:
                n_un += 1
                ck(any(x['reason'] in n for n in r['notes']), f"b: {w}: unavailable {x['k']} lacks the plain line: {r['notes']}")
                ck('three or more sharps or flats' in x['reason'], f"b: {w}: engine reason '{x['reason']}'")
            if not ok:
                n_only += 1
                ck(r['only'] and r['hear'] == '' and len(r['notes']) == 1, f"b: {w}: no available alternative should give one plain line and no Hear button: {r['notes']}")
            else:
                ck(not r['only'] and 'they sound the same' in r['hear'], f"b: {w}: Hear button '{r['hear']}'")
                ck(r['hear'].startswith({1: 'Hear both', 2: 'Hear all three', 3: 'Hear all four'}[len(ok)]), f"b: {w}: Hear button '{r['hear']}' for {len(ok)} alternatives")
        ck(n_un > 0 and n_rare > 0 and n_only > 0, f'b: branches not exercised: unavailable {n_un}, rare {n_rare}, no alternative {n_only}')

        # ---- c
        C = await pg.evaluate("""async()=>{KS.iv={start:'D',k:'P5',dir:'up'};renderIntervals();const calls=[],orig=window.play;window.play=function(m,g){calls.push([m.slice(),g])};
          document.querySelector('[data-kivd="harm"]').click();const n1=calls.length;document.querySelector('[data-ivagain]').click();const n2=calls.length;
          const pressed=document.querySelector('[data-kivd="harm"]').getAttribute('aria-pressed'),labels=[...document.querySelectorAll('#ivDir button')].map(b=>b.textContent);
          KS.iv={start:'C',k:'A4',dir:'up'};renderIntervals();calls.length=0;document.querySelector('[data-ivhear]').click();await new Promise(r=>setTimeout(r,2500));const hear=calls.map(c=>c.slice());
          KS.iv={start:'C',k:'P5',dir:'harm'};renderIntervals();calls.length=0;document.querySelector('[data-ivhear]').click();await new Promise(r=>setTimeout(r,3400));const hear3=calls.map(c=>c.slice());
          window.play=orig;return{calls:calls.slice(0,0),n1,n2,pressed,labels,hear,hear3,defs:document.getElementById('ivDefs').textContent}}""")
        ck(C['labels'] == ['Up', 'Down', 'Together'], f"c: Play it buttons {C['labels']}")
        ck(C['n1'] == 1 and C['n2'] == 2 and C['pressed'] == 'true', f"c: Together click / Play it again: {C}")
        ck(len(C['hear']) == 2 and C['hear'][0][0] == [60, 66] and C['hear'][1][0] == [60, 66] and C['hear'][0][1] > 0, f"c: Hear both (A4 from C) played {C['hear']}")
        ck(len(C['hear3']) == 3 and all(c[0] == [60, 67] and c[1] == 0 for c in C['hear3']), f"c: Hear all three (P5 together) played {C['hear3']}")
        ck('Melodic means' in C['defs'] and 'Harmonic means' in C['defs'], f"c: definitions '{C['defs']}'")
        T = await pg.evaluate("""()=>{KS.iv={start:'D',k:'P5',dir:'up'};renderIntervals();const calls=[],orig=window.play;window.play=function(m,g){calls.push([m.slice(),g])};document.querySelector('[data-kivd="harm"]').click();window.play=orig;return calls}""")
        ck(len(T) == 1 and len(T[0][0]) == 2 and T[0][1] == 0, f"c: Together must sound two notes at once: {T}")

        # ---- d
        D = await pg.evaluate("""()=>{const o=[];const orig=window.play;window.play=()=>{};for(const st of ['C','F#','Db','G#'])for(const iv of IVS)for(const dir of ['up','down']){KS.iv={start:st,k:iv.k,dir};renderIntervals();
          const li=[...document.querySelectorAll('#ivWhyBody .ivsteps>li')];o.push({st,k:iv.k,dir,open:document.getElementById('ivWhy').open,leads:document.getElementById('ivLeads').open,steps:li.map(e=>e.textContent),
            tt:[...document.querySelectorAll('#kp-intervals *')].filter(e=>!e.children.length&&/tritone/i.test(e.textContent)).map(e=>{const l=e.closest('.ivsteps>li');return l?[...l.parentNode.children].indexOf(l):-1}),
            kb:document.querySelectorAll('#ivWhyBody .ivkb.kbs rect').length,letters:[...document.querySelectorAll('#ivWhyBody .ivletters tr')].map(r=>r.querySelectorAll('i').length),num:iv.num,semis:iv.s,
            nums:[...document.querySelectorAll('#ivWhyBody .ivkb.kbs text')].map(t=>t.textContent)})}window.play=orig;return o}""")
        for r in D:
            w = f"{r['st']} {r['k']} {r['dir']}"
            ck(r['open'] == (r['k'] == 'A4'), f"d: {w}: fold-out open={r['open']}")
            ck(r['leads'] is False, f"d: {w}: the trail is open by default")
            ck(len(r['steps']) == 3, f"d: {w}: {len(r['steps'])} steps")
            ck(not re.search(r'\bkey\b(?!board)|key signature|circle|fifths', ' '.join(r['steps']), re.I), f"d: {w}: a step mentions key/circle: {' '.join(r['steps'])[:200]}")
            ck(r['tt'] == ([1] if r['k'] == 'A4' else []), f"d: {w}: the nickname appears at {r['tt']} (expected only step 2 of A4)")
            ck(r['letters'] and r['letters'][0] == r['num'], f"d: {w}: step 1 shows {r['letters']} letters for a {r['num']}")
            ck(r['kb'] >= r['semis'] + 1 and str(r['semis']) in r['nums'], f"d: {w}: step 2 keyboard has {r['kb']} keys, numbers {r['nums']}")
        P = await pg.evaluate("""async()=>{KS.iv={start:'C',k:'m3',dir:'up'};renderIntervals();const w=document.getElementById('ivWhy'),o={before:w.open};document.querySelector('#ivPill button').click();await new Promise(r=>setTimeout(r,60));
          o.after=w.open;o.focus=document.activeElement===w.querySelector('summary');document.querySelector('[data-kis="E"]').click();await new Promise(r=>setTimeout(r,60));o.kept=document.getElementById('ivWhy').open;
          document.querySelector('[data-kiv="M2"]').click();await new Promise(r=>setTimeout(r,60));o.reset=document.getElementById('ivWhy').open;return o}""")
        ck(P['before'] is False and P['after'] is True and P['focus'], f"d: the pill should open the fold-out and focus its summary: {P}")
        ck(P['kept'] is True and P['reset'] is False, f"d: an opened fold-out stays open on a new start note and closes for a new interval: {P}")
        await pg.evaluate("()=>{KS.iv={start:'C',k:'M3',dir:'up'};renderIntervals();document.querySelector('#ivWhy summary').focus()}")
        await pg.keyboard.press('Enter'); await pg.wait_for_timeout(80)
        o1 = await pg.evaluate("()=>document.getElementById('ivWhy').open")
        await pg.keyboard.press('Enter'); await pg.wait_for_timeout(80)
        o2 = await pg.evaluate("()=>document.getElementById('ivWhy').open")
        ck(o1 is True and o2 is False, f'd: Enter on the summary should open then close the fold-out: {o1}, {o2}')

        # ---- e
        E = await pg.evaluate("""()=>{KS.iv={start:'C',k:'M3',dir:'up'};renderIntervals();const li=[...document.querySelectorAll('#ivTrail>li')];
          return{open:document.getElementById('ivLeads').open,rows:li.map((e,i)=>({a:!!e.querySelector('a'),go:(e.querySelector('a')||{dataset:{}}).dataset.ivgo||null,label:(e.querySelector('a,b')||{}).textContent,plain:e.querySelector('span').textContent,
            t:IVTRAIL[i].target,l:IVTRAIL[i].label,p:IVTRAIL[i].plain})),summary:document.querySelector('#ivLeads summary').textContent}}""")
        ck(E['open'] is False and E['summary'] == 'Where this leads' and len(E['rows']) == 5, f"e: trail {E['open']} {E['summary']} {len(E['rows'])}")
        for i, r in enumerate(E['rows']):
            ck(r['label'] == r['l'] and r['plain'] == r['p'], f"e: step {i + 1} text differs from IVTRAIL")
            ck(r['a'] == (r['t'] is not None), f"e: step {i + 1}: link={r['a']} target={r['t']}")
            if r['t'] is not None:
                await pg.evaluate('()=>{' + OPEN + ";document.getElementById('ivLeads').open=true}")
                await pg.evaluate("(i)=>document.querySelectorAll('#ivTrail>li')[i].querySelector('a').click()", i); await pg.wait_for_timeout(250)
                g = await pg.evaluate("()=>({room:ROOM,tab:KS.tab,hash:location.hash,shown:!document.getElementById('room-'+ROOM).hidden})")
                ck(g['room'] == r['t']['room'] and g['shown'] and g['hash'] == '#' + r['t']['room'], f"e: step {i + 1} went to {g}, expected {r['t']}")
                if r['t'].get('tab'):
                    ck(g['tab'] == r['t']['tab'], f"e: step {i + 1} opened tab {g['tab']}, expected {r['t']['tab']}")
        await pg.evaluate('()=>{' + OPEN + '}')

        # ---- g, h
        H = {}
        for lv in (1, 3, 7):
            H[lv] = await pg.evaluate("""(lv)=>{lvlSet(lv);KS.iv={start:'C',k:'M3',dir:'up'};""" + OPEN + """;const c=[...document.querySelectorAll('#ivList .ivc')];
              return{box:document.getElementById('ivList').getAttribute('role'),ks:c.map(e=>e.dataset.kiv),roles:c.map(e=>e.getAttribute('role')),sel:c.filter(e=>e.getAttribute('aria-selected')==='true').map(e=>e.dataset.kiv),
               sup:c.filter(e=>e.querySelector('sup')).map(e=>e.dataset.kiv+':'+e.querySelector('sup').textContent),want:IVS.filter(x=>x.l>lv).map(x=>x.k+':'+x.l),order:IVS.slice().sort((a,b)=>a.s-b.s).map(x=>x.k),
               hint:document.getElementById('ivHint').textContent,tops:new Set(c.map(e=>Math.round(e.getBoundingClientRect().top))).size,bands:document.querySelectorAll('#kp-intervals .lvband').length}}""", lv)
            r = H[lv]
            ck(r['box'] == 'listbox' and r['ks'] == r['order'] and len(r['ks']) == 12, f"h: L{lv} picker order {r['ks']}")
            ck(set(r['roles']) == {'option'} and r['sel'] == ['M3'], f"h: L{lv} roles/selected {r['sel']}")
            ck(r['sup'] == r['want'], f"h: L{lv} numerals {r['sup']}, expected {r['want']}")
            ck(('later level' in r['hint']) == bool(r['want']) and r['hint'].startswith('Smallest to largest.'), f"h: L{lv} hint '{r['hint']}'")
            ck(r['tops'] == 1 and r['bands'] == 0, f"h: L{lv} the 12 cells should sit on one row with no level bands (rows {r['tops']}, bands {r['bands']})")
        await pg.evaluate("()=>{lvlSet(1);" + OPEN + ";window.__p=window.play;window.play=()=>{};document.querySelector('#ivList [data-kiv=\"M3\"]').focus()}")
        seq = []
        for key in ('ArrowRight', 'ArrowRight', 'ArrowLeft', 'End', 'Home', 'ArrowLeft', 'ArrowDown'):
            await pg.keyboard.press(key); seq.append(await pg.evaluate("()=>document.activeElement.dataset.kiv||null"))
        ck(seq == ['P4', 'A4', 'P4', 'P8', 'm2', 'P8', 'm2'], f'h: arrow keys moved focus {seq}')
        fr = await pg.evaluate("()=>{const c=getComputedStyle(document.activeElement);return[c.outlineStyle,c.outlineWidth,c.outlineColor]}")
        ck(fr[0] == 'solid' and fr[1] == '2px' and fr[2] == 'rgb(240, 212, 138)', f'g: focus ring on a picker cell {fr}')
        await pg.keyboard.press('ArrowRight'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(80)
        k = await pg.evaluate("()=>({k:KS.iv.k,f:document.activeElement.dataset.kiv||null,sel:document.activeElement.getAttribute('aria-selected')})")
        ck(k == {'k': 'M2', 'f': 'M2', 'sel': 'true'}, f'h: Enter should select M2 and keep focus on it: {k}')
        # Tab from the picker reaches the Play it buttons; Space presses one
        for _ in range(11): await pg.keyboard.press('Tab')
        await pg.keyboard.press('Tab'); await pg.keyboard.press('Space'); await pg.wait_for_timeout(80)
        k = await pg.evaluate("()=>({dir:KS.iv.dir,f:document.activeElement.dataset.kivd||null})")
        ck(k['dir'] == 'down' and k['f'] == 'down', f'h: Tab then Space should press Down and keep focus there: {k}')
        for sel in ('#ivPill button', '#ivWhy summary', '#ivLeads summary', '#ivTrail a', '#ivGym [data-kgq]', '[data-ivagain]', '[data-kis="D"]'):
            await pg.evaluate("(s)=>{document.getElementById('ivLeads').open=true;document.querySelector('[data-kis=\"C\"]').focus()}", sel)
            await pg.keyboard.press('Tab')
            fr = await pg.evaluate("(s)=>{const e=document.querySelector(s);e.focus();const c=getComputedStyle(e);return[c.outlineStyle,c.outlineWidth,c.outlineColor,e.matches(':focus-visible')]}", sel)
            ck(fr[0] == 'solid' and fr[1] == '2px' and fr[2] == 'rgb(240, 212, 138)' and fr[3], f'g: focus ring on {sel}: {fr}')
        await pg.evaluate("()=>{window.play=window.__p}")

        # ---- j
        J = await pg.evaluate("""()=>{lvlSet(7);""" + OPEN + """;const G=KS.gym;G.mode='name';const orig=window.play;window.play=()=>{};document.querySelector('#ivGym [data-kgq="new"]').click();
          const chips=[...document.querySelectorAll('#ivGym [data-kga]')].map(b=>b.textContent.trim());G.q={iv:IVS.find(x=>x.k==='A4'),dir:'up',m0:60,m1:66,ans:null};renderGymUI();
          document.querySelector('#ivGym [data-kga="A4"]').focus();document.querySelector('#ivGym [data-kga="A4"]').click();const fb=document.querySelector('#ivGym .ok').textContent,foc=document.activeElement.dataset.kga||null;
          const st=JSON.parse(localStorage.getItem('cjg_kgym')||'{}');
          const o={chips,fb,foc,tally:document.querySelectorAll('#ivGym .el-tally').length,inHead:!!document.querySelector('#ivGym .ivg-head .el-tally'),tl:document.querySelector('#ivGym .el-tally').getAttribute('aria-label'),
           fs:parseFloat(getComputedStyle(document.querySelector('#ivGym .el-score b')).fontSize),tabs:[...document.querySelectorAll('#ivGym [data-kgm]')].map(b=>b.textContent+'|'+b.getAttribute('aria-selected')),saved:st.name&&st.name.n,
           right:document.querySelector('#ivGym .chip.right').dataset.kga,cards:[...document.querySelectorAll('#kp-intervals *')].filter(e=>{const c=getComputedStyle(e);return c.borderTopWidth==='1px'&&c.borderRadius==='12px'&&c.backgroundColor!=='rgba(0, 0, 0, 0)'}).map(e=>e.id||e.className)};
          document.querySelector('#ivGym [data-kgm="sing"]').click();o.sing=[...document.querySelectorAll('#ivGym [data-kgv],#ivGym [data-kgq]')].map(b=>b.textContent.trim());o.mode=G.mode;
          document.querySelector('#ivGym [data-kgm="name"]').click();window.play=orig;G.q=null;renderGymUI();return o}""")
        ck(J['chips'] == ['m2', 'M2', 'm3', 'M3', 'P4', 'A4', 'P5', 'm6', 'M6', 'm7', 'M7', 'P8'], f"j: chips {J['chips']}")
        ck(not any('ritone' in c for c in J['chips']) and J['right'] == 'A4', f"j: chips {J['chips']} right {J['right']}")
        ck(J['fb'].count('augmented 4th') == 1 and J['fb'].count('also written d5') == 1 and 'fa' in J['fb'] and 'ritone' not in J['fb'], f"j: A4 feedback '{J['fb']}'")
        ck(J['foc'] == 'A4', f"j: focus after answering is on {J['foc']}")
        ck(J['tally'] == 1 and J['inHead'] and J['tl'].startswith('Score 1 of 1'), f"j: tally {J['tally']} {J['inHead']} {J['tl']}")
        ck(J['saved'] == 1, f"j: the score was not saved to localStorage (cjg_kgym): {J['saved']}")
        ck(J['fs'] == 24, f"j: Gym tally numeral {J['fs']} px, expected 24")
        ck(J['tabs'] == ['Hear it, name it|true', 'Sing it back|false'], f"j: Gym tabs {J['tabs']}")
        ck(J['cards'] == ['ivGym'], f"j: only the Aural gym should be a card: {J['cards']}")
        ck(J['mode'] == 'sing' and J['sing'] == ['Higher voice', 'Lower voice', 'Start'], f"j: Sing it back controls {J['sing']}")
        M = await pg.evaluate("""async()=>{const G=KS.gym;const orig=window.play;window.play=()=>{};const gum=navigator.mediaDevices&&navigator.mediaDevices.getUserMedia;if(navigator.mediaDevices)navigator.mediaDevices.getUserMedia=()=>Promise.reject(new Error('denied'));
          document.querySelector('#ivGym [data-kgm="sing"]').click();document.querySelector('#ivGym [data-kgq="snew"]').click();const task=(document.querySelector('#ivGym .singtask')||{}).textContent||'';await new Promise(r=>setTimeout(r,1300));
          const msg=(document.querySelector('#ivGym .iss')||{}).textContent||'';document.querySelector('#ivGym [data-kgq="shint"]').click();const n=G.st.sing.n;if(navigator.mediaDevices)navigator.mediaDevices.getUserMedia=gum;
          G.st.sing={n:0,ok:0,streak:0,best:0};G.st.name={n:0,ok:0,streak:0,best:0};try{localStorage.removeItem('cjg_kgym')}catch(e){}document.querySelector('#ivGym [data-kgm="name"]').click();window.play=orig;return{task,msg,n,fail:MICFAIL}}""")
        ck(M['task'].startswith('Sing ') and M['msg'].replace('!', '').strip() == M['fail'] and M['n'] >= 1, f"j: Sing it back without a microphone: {M}")
        await pg.evaluate("()=>{EAR.st.cad={n:12,ok:9,streak:4,best:5,shown:0,skipped:0};location.hash='ear';room('ear')}"); await pg.wait_for_timeout(400)
        ef = await pg.evaluate("()=>{const e=document.querySelector('#earMain .el-tally b');return e?parseFloat(getComputedStyle(e).fontSize):null}")
        ck(ef in (None, 52.0), f'j: the Ear Lab tally numeral is {ef} px (52 expected: the restyle must stay inside this tab)')
        await pg.close()

        # ---- k, f
        STATES = [("A4", "lvlSet(1);KS.iv={start:'C',k:'A4',dir:'up'}"), ("Db P5 open", "KS.iv={start:'Db',k:'P5',dir:'harm'};IVUI.why=true;IVUI.leads=true"),
                  ("C P5 answered", "lvlSet(7);KS.iv={start:'C',k:'P5',dir:'down'};IVUI.why=true;KS.gym.mode='name';KS.gym.q={iv:IVS[7],dir:'down',m0:60,m1:52,ans:'M6'}"),
                  ("F# M6 sing", "KS.iv={start:'F#',k:'M6',dir:'down'};IVUI.leads=true;KS.gym.mode='sing';KS.gym.q={iv:IVS[3],dir:'up',m0:60,m1:64,ans:null}")]
        for w in (390, 768, 1100, 1280, 1440):
            pg = await page(b, w, errs)
            for name, js in STATES:
                r = await pg.evaluate("(js)=>{IVUI.why=null;IVUI.leads=null;KS.gym.q=null;KS.gym.mode='name';eval(js);IVUI.k=KS.iv.k;" + OPEN + """;const d=document.documentElement,W=d.clientWidth;
                  const out=[...document.querySelectorAll('#kp-intervals *')].filter(e=>{const b=e.getBoundingClientRect();return b.width>0&&b.right>W+1&&!e.closest('svg')}).slice(0,4).map(e=>e.tagName+'.'+e.className);
                  const small=[...document.querySelectorAll('#kp-intervals button,#kp-intervals a,#kp-intervals summary,#kp-intervals label')].filter(e=>e.getClientRects().length).map(e=>[e.tagName+':'+e.textContent.trim().slice(0,24),Math.round(e.getBoundingClientRect().height*10)/10]).filter(x=>x[1]<44);
                  return{over:d.scrollWidth-d.clientWidth,out,small,n:document.querySelectorAll('#kp-intervals button').length}}""", js)
                await pg.wait_for_timeout(120)
                ck(r['over'] <= 0 and not r['out'], f"k: {w}px {name}: sideways scroll {r['over']} px, {r['out']}")
                if w == 390:
                    ck(not r['small'] and r['n'] > 30, f"f: 390px {name}: controls under 44 px: {r['small'][:8]}")
            if w == 390:
                kb = await pg.evaluate("()=>({w:getComputedStyle(document.querySelector('#ivKb .kbw')).display,p:getComputedStyle(document.querySelector('#ivKb .kbp')).display,cols:new Set([...document.querySelectorAll('#ivList .ivc')].map(e=>Math.round(e.getBoundingClientRect().left))).size})")
                ck(kb['w'] == 'none' and kb['p'] == 'block' and kb['cols'] == 4, f'f: phone keyboard and 4-across picker: {kb}')
            await pg.close()
        ck(not errs, f'i: errors: {errs[:4]}')
        await b.close()
    by = {}
    for f in FAILS: by[f.split(':')[0]] = by.get(f.split(':')[0], 0) + 1
    print(json.dumps({'checks': N[0], 'failures': len(FAILS), 'by_check': by, 'first': FAILS[:40]}, ensure_ascii=False, indent=1))
    sys.exit(1 if FAILS else 0)

asyncio.run(main())
