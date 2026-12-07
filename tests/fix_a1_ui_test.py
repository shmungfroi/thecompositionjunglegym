"""Audit 050, batch A1/A2, UI and text rows: R5, R6, R7, R8, R17, R18, R19, R26 (register tests/reports/audit_050/REGISTER_AUDIT_050.md).
Run: python3 tests/fix_a1_ui_test.py <repo dir>      Prints a JSON report; exits 1 on any failure. One browser, one page at a time.

 R5   Level 1: no "you have met" sentence where no Earlier levels band exists (every room, every climb, every live form);
      at most one empty-band note per page in Analysis and in every climb.
 R6   Looper at 390 px and 1440 px: no button inside a chord card; every action for the selected chord is a labelled button at least
      44 px high; ▶ appears only on Play; the seven actions (Shorter, Longer, Invert, Copy, Remove, Move left, Move right) do their job.
 R7   Looper at 390x844 with four chords: Play, the loop cards and the seven chords of the key are all on the first screen, above the
      tab bar and not under the Play bar; order is loop cards, chords of the key, famous loops; the Play bar holds Play, tempo and Loop
      and stays put when the page scrolls; the intro paragraph is behind "How this works"; nothing scrolls sideways.
 R8   Climb 9 function key: neighbouring items do not touch, and each letter is followed by a space.
 R17  Climb 9 and R18 climb 12 point to a room, not a Level.
 R19  Phrase, period and sentence: no HC, IAC or PAC in the Understand table; the written-out wording is there.
 R26  Each famous loop's title attribute equals its full description (16 loops).
"""
import sys, asyncio, json, pathlib
REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'harness'))
import cjg
from playwright.async_api import async_playwright

checks = []


def ck(row, name, ok, detail=''):
    checks.append({'row': row, 'check': name, 'ok': bool(ok), **({'detail': detail} if detail and not ok else {})})


VIS = "e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'}"
R5_SCAN = """()=>{const vis=%s;const room=document.querySelector('.room:not([hidden])');
  const notes=[...room.querySelectorAll('.lvnone')].filter(vis).map(n=>{const lst=n.closest('.lvlst');return{t:n.textContent.trim(),met:!!lst.querySelector('.lvband.met'),ahead:!!lst.querySelector('.lvband.ahead')}});
  const heads=[...room.querySelectorAll('.lvband.new .lvbh .n')].filter(vis).filter(n=>n.textContent.trim()==='0').length;
  return{notes,heads,text:room.innerText}}""" % VIS


async def page(b, w, h):
    ctx = await b.new_context(viewport={'width': w, 'height': h}, has_touch=w < 500)
    await ctx.route('**/*', cjg.make_route(REPO))
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto('http://app/index.html')
    await pg.wait_for_timeout(800)
    return ctx, pg, errs


async def go(pg, h, wait=350):
    await pg.evaluate("(h)=>{location.hash=h}", h)
    await pg.wait_for_timeout(wait)


async def main():
    async with async_playwright() as p:
        b = await cjg.launch(p)

        # ------------------------------------------------ text rows at 1440 ------------------------------------------------
        ctx, pg, errs = await page(b, 1440, 900)
        # R5
        await pg.evaluate("lvlSet(1)")
        n_climbs = await pg.evaluate("CLIMBS.length")
        forms = await pg.evaluate("FORMS.filter(f=>f.live).map(f=>f.k)")
        views = ['seed', 'keys', 'voice', 'climbs', 'forms', 'analysis', 'gym', 'oracle'] + ['climbs/%d' % (i + 1) for i in range(n_climbs)] + ['forms/' + k for k in forms]
        lies, many, seen = [], [], 0
        for v in views:
            await go(pg, v, 600 if v == 'analysis' else 300)
            r = await pg.evaluate(R5_SCAN)
            seen += len(r['notes'])
            for n in r['notes']:
                if 'you have met' in n['t'] and not n['met']:
                    lies.append([v, n['t']])
                if 'Ahead of you' in n['t'] and not n['ahead']:
                    lies.append([v, n['t']])
            if (v == 'analysis' or v.startswith('climbs/')) and (len(r['notes']) > 1 or r['heads'] > 1):
                many.append([v, len(r['notes']), r['heads']])
            if v == 'analysis':
                ck('R5', 'Analysis at Level 1 says where scores start', len(r['notes']) == 1 and r['notes'][0]['t'].startswith('Scores start at Level ') and 'under Ahead of you' in r['notes'][0]['t'], r['notes'])
            if v == 'climbs/2':
                ck('R5', 'climb 2 at Level 1: one note, "This climb starts at Level 3"', len(r['notes']) == 1 and r['notes'][0]['t'] == 'This climb starts at Level 3. Everything is open below, under Ahead of you.', r['notes'])
        ck('R5', 'Level 1: no "you have met" without an Earlier levels band (%d views, %d notes read)' % (len(views), seen), not lies, lies)
        ck('R5', 'Level 1: at most one empty-band note in Analysis and each climb', not many, many)
        # the sentence still shows where it is true
        await pg.evaluate("lvlSet(7)")
        await go(pg, 'climbs/4')
        r = await pg.evaluate(R5_SCAN)
        ck('R5', 'where earlier levels exist the note still says so', all(('you have met' in n['t']) == n['met'] for n in r['notes']), r['notes'])

        # R8, R17
        await pg.evaluate("lvlSet(5)")
        await go(pg, 'climbs/9', 500)
        r = await pg.evaluate("""()=>{const k=[...document.querySelectorAll('.room:not([hidden]) .fnkey')].filter(%s)[0];if(!k)return null;
          const sp=[...k.children].map(s=>s.getBoundingClientRect());let gap=1e9;
          for(let i=1;i<sp.length;i++){const a=sp[i-1],c=sp[i];if(Math.abs(a.top-c.top)<4)gap=Math.min(gap,c.left-a.right)}
          return{n:sp.length,gap,text:k.innerText.replace(/\\s+/g,' ').trim(),raw:[...k.children].map(s=>s.textContent),room:document.querySelector('.room:not([hidden])').innerText}}""" % VIS)
        ck('R8', 'climb 9 function key is drawn', bool(r) and r['n'] == 5, r and r['n'])
        if r:
            ck('R8', 'neighbouring key items are at least 12 px apart', r['gap'] >= 12, r['gap'])
            ck('R8', 'each letter is followed by a space', r['raw'] == ['T tonic', 'PD pre-dominant', 'D dominant', 'MD modal dominant', 'C colour'], r['raw'])
            ck('R17', 'climb 9 points to the Voicing Lab, not a Level', 'in the Voicing Lab, load' in r['room'] and 'Level 2 (Voices)' not in r['room'])
        # R18
        await pg.evaluate("lvlSet(7)")
        await go(pg, 'climbs/12', 500)
        await pg.evaluate("C12.tab='vamp';renderClimb12()")
        t = await pg.evaluate("document.querySelector('.room:not([hidden])').innerText")
        ck('R18', 'climb 12 points to the Keys & Scales Lab, not a Level', 'in the Keys & Scales Lab.' in t and 'Level 1, Keys' not in t)
        # R17/R18 lint on the source: "Level n" is never a place
        import re
        src = (REPO / 'index.html').read_text(encoding='utf-8')
        code = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
        hits = [m.group(0) for m in re.finditer(r'\bin Level \d\b[ ,(]\(?(?:Voices|Keys|Library|Compose)|Level \d \((?:Voices|Keys|Library|Compose)|in Level \d, [A-Z]', code)]
        ck('R17', 'source lint: no "Level n" used as a place', not hits, hits)
        # R19
        await pg.evaluate("lvlSet(5)")
        await go(pg, 'forms/phrase', 600)
        r = await pg.evaluate("""()=>[...document.querySelectorAll('.room:not([hidden]) table.cadtab')].map(t=>t.innerText)""")
        tab = [t for t in r if 'Sentence' in t and 'Period' in t]
        ck('R19', 'phrase/period/sentence table found', len(tab) == 1, len(tab))
        if tab:
            ck('R19', 'no HC, IAC or PAC in the table', not re.search(r'\b(HC|IAC|PAC)\b', tab[0]), tab[0])
            plain = re.sub(r'US: [^;)]*; ', '', re.sub(r' \(US: [^;)]*\)', '', tab[0]))   # the app adds its own first-mention US glosses
            ck('R19', 'written-out cadence wording present', 'imperfect cadence (or perfect, less final), then perfect cadence' in plain, plain)
        # R26
        await go(pg, 'gym')
        r = await pg.evaluate("[...document.querySelectorAll('#famous [data-fam]')].map((b,i)=>[b.getAttribute('title'),FAMOUS[i].why])")
        ck('R26', '16 famous loops', len(r) == 16, len(r))
        ck('R26', 'every title equals the full description', all(a == w for a, w in r), [x for x in r if x[0] != x[1]])
        ck('R26', 'the Pop anthem title keeps its quoted word', any('"axis"' in a for a, _ in r))

        # ------------------------------------------------ R6 at both widths ------------------------------------------------
        async def r6(pg, w):
            await pg.evaluate("lvlSet(5);stopAll();K.k=0;K.mode='maj';P=[];G.sel=-1;addRomans('I V vi IV')")
            await go(pg, 'gym')
            await pg.evaluate("G.sel=-1;renderGym();scrollTo(0,0)")
            r = await pg.evaluate("""()=>({inCard:document.querySelectorAll('#prog button').length,tools:document.querySelectorAll('#ptools button').length,
              hint:(document.querySelector('#ptools')||{}).innerText||'',cards:[...document.querySelectorAll('#prog .pc[data-pi]')].map(c=>[c.getAttribute('role'),c.tabIndex,c.getAttribute('aria-pressed'),c.getAttribute('aria-label')])})""")
            ck('R6', '%d: no buttons inside the chord cards' % w, r['inCard'] == 0, r['inCard'])
            ck('R6', '%d: nothing selected: no actions, a hint instead' % w, r['tools'] == 0 and 'Tap a chord' in r['hint'], r)
            ck('R6', '%d: each card is a labelled button' % w, len(r['cards']) == 4 and all(c[0] == 'button' and c[1] == 0 and c[2] == 'false' and c[3] for c in r['cards']), r['cards'])
            await pg.click('#prog .pc[data-pi="1"]')
            await pg.wait_for_timeout(120)
            await pg.evaluate("stopAll()")
            r = await pg.evaluate("""()=>{const B=[...document.querySelectorAll('#ptools button')];
              return{sel:G.sel,pressed:[...document.querySelectorAll('#prog .pc[data-pi]')].map(c=>c.getAttribute('aria-pressed')),
               labels:B.map(b=>b.innerText.trim()),sizes:B.map(b=>{const r=b.getBoundingClientRect();return[Math.round(r.width),Math.round(r.height)]}),
               who:document.querySelector('#ptools .pwho').innerText.replace(/\\s+/g,' ').trim(),
               overlap:B.some((a,i)=>B.some((c,j)=>{if(j<=i)return false;const x=a.getBoundingClientRect(),y=c.getBoundingClientRect();return x.left<y.right-1&&y.left<x.right-1&&x.top<y.bottom-1&&y.top<x.bottom-1})),
               clipped:B.filter(b=>b.scrollWidth>b.clientWidth+1).map(b=>b.innerText),
               arrows:[...document.querySelectorAll('#room-gym button,#room-gym [role=button],#gDock button')].filter(b=>/[▶►▸⏵]/.test(b.textContent)).map(b=>b.id||b.innerText)}}""")
            ck('R6', '%d: tapping a card selects it' % w, r['sel'] == 1 and r['pressed'] == ['false', 'true', 'false', 'false'], r)
            ck('R6', '%d: the row names the selected chord' % w, r['who'].startswith('V G') and '4 beats' in r['who'], r['who'])
            want = ['Shorter', 'Longer', 'Invert', 'Copy', '← Move left', 'Move right →', 'Remove']
            ck('R6', '%d: the seven labelled actions are there' % w, all(x in r['labels'] for x in want), r['labels'])
            ck('R6', '%d: every action is at least 44 px high and 44 px wide' % w, all(s[0] >= 44 and s[1] >= 44 for s in r['sizes']), list(zip(r['labels'], r['sizes'])))
            ck('R6', '%d: actions do not overlap and no label is clipped' % w, not r['overlap'] and not r['clipped'], r)
            ck('R6', '%d: ▶ appears on Play only' % w, r['arrows'] == ['gPlay'], r['arrows'])
            # behaviour
            st = "()=>({n:P.map(c=>analyse(c,K).num).join(' '),b:P.map(c=>c.beats||4).join(''),inv:P.map(c=>c.inv||0).join(''),sel:G.sel,focus:(document.activeElement&&document.activeElement.dataset.pa)||''})"
            async def act(a):
                await pg.click('#ptools [data-pa="%s"]' % a)
                await pg.wait_for_timeout(60)
                await pg.evaluate("stopAll()")
                return await pg.evaluate(st)
            s = await act('long'); ck('R6', '%d: Longer adds a beat and keeps focus' % w, s['b'] == '4544' and s['focus'] == 'long', s)
            s = await act('short'); s = await act('short'); ck('R6', '%d: Shorter takes a beat off' % w, s['b'] == '4344', s)
            s = await act('inv'); ck('R6', '%d: Invert steps the inversion' % w, s['inv'] == '0100', s)
            s = await act('right'); ck('R6', '%d: Move right moves the chord and the selection' % w, s['n'] == 'I vi V IV' and s['sel'] == 2, s)
            s = await act('left'); s = await act('left'); ck('R6', '%d: Move left moves it back past the start' % w, s['n'] == 'V I vi IV' and s['sel'] == 0, s)
            dis = await pg.evaluate("document.querySelector('#ptools [data-pa=left]').disabled")
            ck('R6', '%d: Move left is disabled on the first chord' % w, dis)
            s = await act('dup'); ck('R6', '%d: Copy adds a copy after it' % w, s['n'] == 'V V I vi IV' and s['b'] == '33444', s)
            s = await act('del'); ck('R6', '%d: Remove takes it out and clears the selection' % w, s['n'] == 'V I vi IV' and s['sel'] == -1, s)
            # keyboard: Enter on a card selects it
            await pg.focus('#prog .pc[data-pi="2"]')
            await pg.keyboard.press('Enter')
            await pg.wait_for_timeout(80)
            await pg.evaluate("stopAll()")
            ck('R6', '%d: Enter on a card selects it' % w, await pg.evaluate("G.sel") == 2)

        await r6(pg, 1440)
        ck('all', '1440: no page errors', not errs, errs[:3])
        await ctx.close()

        # ------------------------------------------------ 390 x 844 ------------------------------------------------
        ctx, pg, errs = await page(b, 390, 844)
        await r6(pg, 390)
        r = await pg.evaluate("""()=>[...document.querySelectorAll('#room-gym button,#room-gym select,#room-gym [role=button],#gDock button,#gDock input[type=range]')].filter(%s)
            .filter(b=>!b.closest('.sylbar')&&!b.closest('.search')).map(b=>{const r=b.getBoundingClientRect();return[b.id||b.innerText.trim().slice(0,24),Math.round(r.height)]}).filter(x=>x[1]<44)""" % VIS)
        ck('R6', '390: no looper control under 44 px high (cards, actions, chords, bar, tools)', not r, r)
        # R7
        await pg.evaluate("stopAll();lvlSet(5);K.k=0;K.mode='maj';P=[];G.sel=-1;addRomans('I V vi IV');renderGym();scrollTo(0,0)")
        await pg.wait_for_timeout(200)
        M = """()=>{const R=e=>{const r=e.getBoundingClientRect();return{t:Math.round(r.top),b:Math.round(r.bottom),l:Math.round(r.left),r:Math.round(r.right),h:Math.round(r.height)}};
          const q=s=>document.querySelector(s);
          return{vh:innerHeight,play:R(q('#gPlay')),bar:R(q('#gDock')),tab:R(q('.tabbar')),tempo:R(q('#gBpm')),loop:R(q('#gLoop')),
           cards:[...document.querySelectorAll('#prog .pc[data-pi]')].map(R),pal:[...document.querySelectorAll('#palD button')].map(R),fam:R(q('#famous')),
           order:['#prog','#palD','#famous'].map(s=>q(s).getBoundingClientRect().top+scrollY),
           dom:!!(q('#prog').compareDocumentPosition(q('#palD'))&4)&&!!(q('#palD').compareDocumentPosition(q('#famous'))&4),
           sub:getComputedStyle(q('#gSub')).display,how:R(q('#gHow')),howExp:q('#gHow').getAttribute('aria-expanded'),
           inBar:['gPlay','gBpm','gLoop'].every(i=>q('#gBar').contains(q('#'+i))),sw:document.documentElement.scrollWidth,
           top:R(q('.top')),stop:getComputedStyle(q('.tstop')).bottom}}"""
        m = await pg.evaluate(M)
        limit = m['bar']['t']
        ck('R7', 'four chords: all four cards on the first screen, above the Play bar', len(m['cards']) == 4 and all(c['t'] >= m['top']['b'] and c['b'] <= limit for c in m['cards']), m['cards'])
        ck('R7', 'four chords: the seven chords of the key on the first screen, above the Play bar', len(m['pal']) == 7 and all(c['t'] >= m['top']['b'] and c['b'] <= limit for c in m['pal']), [m['pal'], limit])
        ck('R7', 'Play is on the first screen, above the tab bar', m['play']['t'] >= m['top']['b'] and m['play']['b'] <= m['tab']['t'] and m['play']['b'] <= m['vh'], m['play'])
        ck('R7', 'the bar holds Play, tempo and Loop', m['inBar'] and all(m['bar']['t'] <= m[k]['t'] and m[k]['b'] <= m['bar']['b'] for k in ('play', 'tempo', 'loop')), m)
        ck('R7', 'the bar sits directly above the tab bar', abs(m['bar']['b'] - m['tab']['t']) <= 1, [m['bar'], m['tab']])
        ck('R7', 'order: loop cards, chords of the key, famous loops (on screen and in the page source)', m['order'][0] < m['order'][1] < m['order'][2] and m['dom'], m['order'])
        ck('R7', 'intro paragraph hidden behind "How this works"', m['sub'] == 'none' and m['how']['h'] >= 44 and m['howExp'] == 'false', [m['sub'], m['how']])
        ck('R7', 'no sideways scroll', m['sw'] <= 390, m['sw'])
        await pg.click('#gHow')
        r = await pg.evaluate("[getComputedStyle(document.querySelector('#gSub')).display,document.querySelector('#gHow').getAttribute('aria-expanded'),document.querySelector('#gSub').getBoundingClientRect().top>document.querySelector('#gHow').getBoundingClientRect().top]")
        ck('R7', '"How this works" opens the paragraph under the link', r == ['block', 'true', True], r)
        await pg.click('#gHow')
        # Play in the bar starts the loop and lights the sounding card; pressing it again stops
        await pg.click('#gPlay')
        await pg.wait_for_timeout(500)
        r = await pg.evaluate("[PLAY.on&&PLAY.src==='gym',document.querySelectorAll('#prog .pc.now').length]")
        await pg.click('#gPlay')
        await pg.wait_for_timeout(150)
        r.append(await pg.evaluate("!!PLAY.on"))
        ck('R7', 'Play in the bar starts the loop, a card lights, and a second press stops it', r == [True, 1, False], r)
        # still true with a chord selected (the action row open)
        await pg.click('#prog .pc[data-pi="0"]')
        await pg.wait_for_timeout(120)
        await pg.evaluate("stopAll();scrollTo(0,0)")
        m2 = await pg.evaluate(M)
        ck('R7', 'with a chord selected the seven chords of the key are still on the first screen', all(c['b'] <= m2['bar']['t'] for c in m2['pal']), [m2['pal'], m2['bar']['t']])
        # the bar stays when the page scrolls
        await pg.evaluate("scrollTo(0,900)")
        await pg.wait_for_timeout(150)
        m3 = await pg.evaluate(M)
        ck('R7', 'the Play bar stays in place when the page scrolls', m3['bar'] == m['bar'] and m3['play']['t'] == m['play']['t'], [m3['bar'], m['bar']])
        end = await pg.evaluate("""()=>{scrollTo(0,document.documentElement.scrollHeight);const c=document.querySelector('#room-gym').getBoundingClientRect(),b=document.querySelector('#gDock').getBoundingClientRect();return[Math.round(c.bottom),Math.round(b.top)]}""")
        last = await pg.evaluate("""()=>{const k=[...document.querySelectorAll('#room-gym button')].filter(%s).filter(b=>!b.closest('#gBar')).pop().getBoundingClientRect();return Math.round(k.bottom)}""" % VIS)
        ck('R7', 'scrolled to the end, the last looper control is clear of the Play bar', last <= end[1], [last, end])
        # eight chords: the loop wraps to two rows and nothing overlaps
        await pg.evaluate("stopAll();G.sel=-1;addRomans('ii7 V7 Imaj7 vi7');renderGym();scrollTo(0,0)")
        await pg.wait_for_timeout(150)
        m4 = await pg.evaluate(M)
        rows = sorted(set(c['t'] for c in m4['cards']))
        ck('R7', 'eight chords: two rows of four cards, each at least 44 px', len(m4['cards']) == 8 and len(rows) == 2 and all(c['h'] >= 44 for c in m4['cards']), m4['cards'])
        over = await pg.evaluate("""()=>[...document.querySelectorAll('#prog .pc[data-pi],#palD button,#palC button')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText.replace(/\\s+/g,' '))""")
        ck('R7', 'eight chords: no card or chord button text overflows', not over, over)
        # the phone layout returns to the desktop places when the window widens, and back
        await pg.set_viewport_size({'width': 1100, 'height': 800})
        await pg.wait_for_timeout(250)
        r = await pg.evaluate("[document.querySelector('#gPick').contains(document.querySelector('#gBpm')),document.querySelector('#gChordCard').contains(document.querySelector('#palD')),getComputedStyle(document.querySelector('#gSub')).display!=='none',getComputedStyle(document.querySelector('#gHow')).display]")
        ck('R7', 'wider than a phone: tempo back with the key, chords back in their card, intro shown', r == [True, True, True, 'none'], r)
        await pg.set_viewport_size({'width': 390, 'height': 844})
        await pg.wait_for_timeout(250)
        r = await pg.evaluate("[document.querySelector('#gBar').contains(document.querySelector('#gBpm')),document.querySelector('#gLoopCard').contains(document.querySelector('#palD'))]")
        ck('R7', 'back to phone width: the phone order returns', r == [True, True], r)
        # Level 1 (no sevenths switch) keeps the same first screen
        await pg.evaluate("stopAll();lvlSet(1);P=[];G.sel=-1;addRomans('I V vi IV');renderGym();scrollTo(0,0)")
        await pg.wait_for_timeout(150)
        m5 = await pg.evaluate(M)
        ck('R7', 'Level 1, four chords: chords of the key on the first screen', len(m5['pal']) == 7 and all(c['b'] <= m5['bar']['t'] for c in m5['pal']), m5['pal'])
        await go(pg, 'seed')
        ck('R7', 'the Play bar shows only in the looper', await pg.evaluate("getComputedStyle(document.querySelector('#gDock')).display") == 'none')
        ck('all', '390: no page errors', not errs, errs[:3])
        await ctx.close()
        await b.close()
    bad = [c for c in checks if not c['ok']]
    rows = {}
    for c in checks:
        rows.setdefault(c['row'], [0, 0])[0 if c['ok'] else 1] += 1
    print(json.dumps({'failures': bad, 'by_row': {k: {'pass': v[0], 'fail': v[1]} for k, v in rows.items()}, 'checks': len(checks), 'passed': len(checks) - len(bad)}, indent=1, ensure_ascii=False))
    sys.exit(1 if bad else 0)

asyncio.run(main())
