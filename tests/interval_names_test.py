"""Interval names test (0.57, register IV1-IV3, IV6-IV10, IV12). Run: python3 tests/interval_names_test.py <repo dir>

One name per interval in the Keys room's Intervals & Aural Gym tab (L141-L144):
 a. each of 1..12 semitones has exactly one row in IVS; the 12 codes are m2 M2 m3 M3 P4 A4 P5 m6 M6 m7 M7 P8
 b. row names use only perfect / major / minor / augmented / diminished plus a number; P8 is "perfect octave"
 c. no Gym chip says Tritone; chips are unique and equal all 12 IVS codes at every level 1-7 (L145)
 d. music21: every IVALT alternative, from every start pad (17 names) up and down, has the same semitones as its sound, a different
    letter distance, the same pitch classes as the sound's own spelling, and the app's spelling; or is marked unavailable exactly when
    it would need three or more sharps or flats
 e. every sound has an IVALT entry with at least one alternative; every rare alternative has a reason; 'rare' means a double sharp or
    flat from C (L142), checked with music21
 f. IVTRAIL has 5 steps in the L143 order; each target is null or a room (and Keys tab) that exists in the page
 g. Together ('harm') plays both notes at once (the play() call is inspected) and spells like 'up'
 h. a retired key (A2, A5, d7, A6, d5, or rubbish) in KS.iv.k falls back to M3 without an error, including on a start-pad click
 i. the Intervals tab loads with no page or console errors at every level 1-7; the picker renders; an empty New band carries its note
 j. ivInv and ivSpellInfo: A4 inverts to d5 (a name object); the three explainer steps never say key, key signature or circle,
    and never say tritone (the nickname lives in IVEXPL.nick only)
 m. (fix M1) step 2 says WHY the quality is what it is, for every start pad x sound x direction, for this page's spelling and each
    written alternative: it gives the reference size for that number (unison 0, 4th 5, 5th 7, octave 12; 2nd/3rd/6th/7th major and
    minor sizes, all taken from music21), says one more (stretched, augmented) / one fewer (squeezed, diminished) / two more (doubly
    augmented) correctly, and the quality word matches music21's name of that spelling
 n. (fix C3) step 3 for the six-semitone sound names where the notes usually go, built from the notes shown: music21 checks that each
    note moves one semitone to the next letter, the augmented 4th opens out to a 6th and the five-letter spelling closes in to a 3rd
 o. (fix S5) every IVALT lead line ('when') is one short sentence with no scale, chord or key words; 'ctx' (optional) is one sentence;
    no 'exotic'; no 'key signature' anywhere in IVALT; d7 has no rare reason (fix S2)
 p. (fix C13) the wording of the explainer data (IVALT-BEGIN ... IVALT-END: IVRARE, IVALT, IVEXPL, IVTRAIL) is pinned by a SHA-256 hash.
    Any change to that text fails here until it has been reviewed (theory checked, register or decision log updated). To update after a
    reviewed change: run this suite, copy the 'now' hash from the failure message into IVALT_HASH below, and say so in the commit message.
"""
import sys, asyncio, json, re, pathlib, hashlib
REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'harness'))
import cjg
from playwright.async_api import async_playwright
from music21 import interval as m21int, pitch as m21p

CODES = ['m2', 'M2', 'm3', 'M3', 'P4', 'A4', 'P5', 'm6', 'M6', 'm7', 'M7', 'P8']
NAME_RE = re.compile(r'^(perfect|major|minor|augmented|diminished) (2nd|3rd|4th|5th|6th|7th|octave)$')
TRAIL_IDS = ['chord', 'enharmonic', 'keysig', 'circle', 'notation']
FAILS, N = [], [0]
# p (fix C13): the reviewed wording of the explainer data block. Update ONLY after the new wording has been reviewed (see p above).
IVALT_HASH = '71d8d2ec9af662ef250a4aee97ed884aefd741ae71dbfc9dba43bda3fdd57b31'


def ck(c, m):
    N[0] += 1
    if not c:
        FAILS.append(m)


def m21name(n):            # app 'F#' / 'Bbb' -> music21 'F#' / 'B--'
    return n[0] + n[1:].replace('b', '-')


def m21q(k):               # 'AA4' -> music21 accepts 'AA4'; 'd3' etc. as is
    return m21int.Interval(k)


async def main():
    async with async_playwright() as p:
        b = await cjg.launch(p)
        ctx = await b.new_context(viewport={'width': 1366, 'height': 900})
        await ctx.route('**/*', cjg.make_route(REPO))
        pg = await ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' else None)
        await pg.goto('http://app/index.html')
        await pg.wait_for_timeout(900)

        D = await pg.evaluate("""()=>({ivs:IVS.map(x=>({k:x.k,n:x.n,s:x.s,num:x.num,l:x.l,tt:!!x.tt})),alt:IVALT,trail:IVTRAIL,pads:PADS.flat(),
          rooms:[...document.querySelectorAll('section.room')].map(e=>e.id.replace(/^room-/,'')),ktabs:[...document.querySelectorAll('[data-ktab]')].map(e=>e.dataset.ktab),
          inv:Object.fromEntries(IVS.map(x=>[x.k,ivInv(x)]))})""")
        # a, b
        ck([x['k'] for x in D['ivs']] == CODES, f"a: IVS codes {[x['k'] for x in D['ivs']]}")
        for s in range(1, 13):
            rows = [x['k'] for x in D['ivs'] if x['s'] == s]
            ck(len(rows) == 1, f"a: {s} semitones has rows {rows}")
        for x in D['ivs']:
            ck(bool(NAME_RE.match(x['n'])), f"b: name '{x['n']}' ({x['k']}) uses a word outside the allowed set")
            iv = m21int.Interval(x['k'])
            ck(iv.semitones == x['s'] and iv.generic.undirected == x['num'], f"b: {x['k']} s/num {x['s']}/{x['num']} vs music21")
        ck([x['n'] for x in D['ivs'] if x['k'] == 'P8'] == ['perfect octave'], 'b: P8 must be "perfect octave"')
        ck([x['k'] for x in D['ivs'] if x['tt']] == ['A4'], 'b: only A4 keeps tt (the TT song key)')
        ck(D['inv']['A4']['k'] == 'd5' and D['inv']['A4']['n'] == 'diminished 5th' and D['inv']['A4']['s'] == 6, f"j: A4 inverts to {D['inv']['A4']}")
        ck(D['inv']['P8']['k'] == 'P1' and D['inv']['P8']['n'] == 'perfect unison', f"j: P8 inverts to {D['inv']['P8']}")
        for x in D['ivs']:
            inv = D['inv'][x['k']]
            want = m21int.Interval(x['k']).complement
            ck(inv['k'] == want.name and inv['s'] == want.semitones % 12 if want.name != 'P1' else inv['k'] == 'P1', f"j: inversion of {x['k']} is {inv['k']}, music21 {want.name}")

        # e
        ck(sorted(D['alt'].keys()) == sorted(CODES), f"e: IVALT keys {sorted(D['alt'].keys())}")
        for k in CODES:
            A = D['alt'].get(k) or []
            ck(len(A) >= 1, f"e: {k} has no alternative")
            for a in A:
                ck(a['how'] in ('common', 'uncommon', 'rare'), f"e: {k}/{a['k']} how '{a['how']}'")
                ck(isinstance(a.get('when'), str) and len(a['when']) > 20 and a['when'].count('. ') == 0, f"e: {k}/{a['k']} when must be one sentence")
                # o (fix S5): a plain lead line; the scale/chord context goes in the quieter ctx sentence
                ck(len(a['when']) <= 110 and not re.search(r'scale|chord|key|circle|\bin [A-G][♯♭]? (?:major|minor)', a['when'], re.I), f"o: {k}/{a['k']} lead line is long or uses scale/chord/key words: {a['when']}")
                ck(a.get('ctx') is None or (isinstance(a['ctx'], str) and a['ctx'].count('. ') == 0 and a['ctx'].endswith('.')), f"o: {k}/{a['k']} ctx must be one sentence")
                ck(not re.search(r'exotic|key signature', json.dumps(a, ensure_ascii=False), re.I), f"o: {k}/{a['k']} says exotic or key signature")
                if a['how'] == 'rare':
                    ck(isinstance(a.get('reason'), str) and len(a['reason']) > 20, f"e: rare {k}/{a['k']} has no reason")
                c = m21p.Pitch('C4').transpose(m21q(a['k']))
                dbl = abs(c.alter) >= 2
                ck((not dbl) <= (a['how'] != 'rare'), f"e: {k}/{a['k']} from C gives {c.name}: 'rare' needs a double accidental from C")
                if a['k'] == 'd7':
                    ck(a['how'] == 'common', 'e: d7 is everyday (G sharp up to F in the diminished 7th chord), so common, not rare (14 Dec ruling)')
                    ck('reason' not in a, 'o: d7 keeps a dead rare reason (fix S2: deleted, the neutral double-sign line covers it)')
                ck(a['k'] not in CODES, f"e: alternative {a['k']} is also a row")

        # d: every alternative from every pad, up and down, against music21
        R = await pg.evaluate("""()=>{const o=[];for(const st of PADS.flat())for(const iv of IVS)for(const dir of ['up','down']){const[a,b]=ivNotes(st,iv,dir);
           for(const x of ivAlt(iv,st,dir))o.push({st,k:iv.k,dir,main:[a.name,b.name,a.midi,b.midi],alt:x.k,un:x.unavailable,reason:x.reason||null,dbl:x.dbl,notes:x.notes?x.notes.map(n=>[n.name,n.midi]):null})}return o}""")
        nun = 0
        for r in R:
            where = f"{r['st']} {r['k']} {r['dir']} alt {r['alt']}"
            sound, alt = m21int.Interval(r['k']), m21q(r['alt'])
            ck(alt.semitones == sound.semitones, f"d: {where}: {alt.semitones} vs {sound.semitones} semitones")
            ck(alt.generic.undirected != sound.generic.undirected, f"d: {where}: same letter distance")
            s0 = m21p.Pitch(m21name(r['st']) + '4')
            want = s0.transpose(alt if r['dir'] == 'up' else alt.reverse())
            triple = abs(want.alter) >= 3
            if triple:
                nun += 1
                ck(r['un'] is True and r['notes'] is None and r['reason'] and 'three sharps or flats on one note' in r['reason'] and r['reason'].startswith('from '),
                   f"d: {where}: needs {want.name}, must be unavailable with the reason; got {r}")
                continue
            ck(r['un'] is False and r['notes'], f"d: {where}: marked unavailable but music21 spells {want.name}")
            if not r['notes']:
                continue
            (an, am), (bn, bm) = r['notes']
            ck(an == r['st'] and m21name(bn) == want.name, f"d: {where}: app {an}-{bn}, music21 {r['st']}-{want.name}")
            ck(am % 12 == r['main'][2] % 12 and bm % 12 == r['main'][3] % 12 and abs(bm - am) == sound.semitones,
               f"d: {where}: pitch classes {am},{bm} vs the sound's {r['main'][2]},{r['main'][3]}")
            ck(r['dbl'] == (abs(want.alter) == 2 or abs(s0.alter) == 2), f"d: {where}: dbl flag {r['dbl']} for {want.name}")
        ck(len(R) == 17 * 13 * 2, f"d: expected {17 * 13 * 2} alternative spellings checked (17 pads, 13 alternatives, 2 directions), got {len(R)}")
        ck(nun > 0, 'd: no start needed a triple accidental: the unavailable branch was never exercised')

        # j: explainer steps: note names and keyboard only
        S = await pg.evaluate("""()=>{const o=[];for(const st of PADS.flat())for(const iv of IVS)for(const dir of ['up','down','harm']){const I=ivSpellInfo(iv,st,dir);o.push({st,k:iv.k,dir,steps:I.steps.map(s=>s.text),letters:I.letters,semis:I.semis,keys:I.keys.length,nick:I.nick})}return o}""")
        for r in S:
            where = f"{r['st']} {r['k']} {r['dir']}"
            txt = ' '.join(r['steps'])
            ck(len(r['steps']) == 3, f"j: {where}: {len(r['steps'])} steps")
            ck(not re.search(r'\bkey\b(?!board)|key signature|circle|tritone|fifths', txt, re.I), f"j: {where}: steps mention key/circle/tritone: {txt[:160]}")
            ck(len(r['letters']) == m21int.Interval(r['k']).generic.undirected, f"j: {where}: letters {r['letters']}")
            ck(r['keys'] == r['semis'] + 1, f"j: {where}: {r['keys']} keys for {r['semis']} semitones")
            ck((r['nick'] is not None) == (r['k'] == 'A4'), f"j: {where}: nickname only on A4")

        # m (fix M1): step 2 explains the quality for the page's spelling and every written alternative
        PREF = {n: m21int.Interval('P' + str(n)).semitones for n in (1, 4, 5, 8)}
        MAJ = {n: m21int.Interval('M' + str(n)).semitones for n in (2, 3, 6, 7)}
        ORD = {1: 'unison', 2: '2nd', 3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th', 8: 'octave'}
        Q = await pg.evaluate("""()=>{const o=[];for(const st of PADS.flat())for(const iv of IVS)for(const dir of ['up','down','harm']){const I=ivSpellInfo(iv,st,dir);
           o.push({st,k:iv.k,dir,t2:I.steps[1].text,sp:[{k:iv.k,num:iv.num,s:iv.s},...I.alts.filter(x=>!x.unavailable).map(x=>({k:x.k,num:x.num,s:x.s}))]})}return o}""")
        nq = 0
        for r in Q:
            where = f"{r['st']} {r['k']} {r['dir']}"
            segs = r['t2'].split(' Written ')
            ck(len(segs) == len(r['sp']), f"m: {where}: step 2 has {len(segs)} parts for {len(r['sp'])} spellings: {r['t2'][:200]}")
            for seg, x in zip(segs, r['sp']):
                iv = m21int.Interval(x['k']); n, s, o = x['num'], x['s'], ORD[x['num']]
                ck(iv.semitones == s and iv.generic.undirected == n, f"m: {where}: {x['k']} data vs music21")
                q = x['k'].rstrip('0123456789')
                if n in PREF:
                    p = PREF[n]
                    ck(f"normally {p} semitones" in seg or (n == 1 and 'normally the same note, 0 semitones' in seg), f"m: {where}: {x['k']} step 2 lacks the reference size {p}: {seg}")
                    want = {0: 'called perfect', 1: 'one more: a stretched ' + o + ', called augmented', 2: 'two more: a ' + o + ' stretched twice, called doubly augmented',
                            -1: 'one fewer: a squeezed ' + o + ', called diminished'}[s - p]
                else:
                    M = MAJ[n]
                    if q in ('M', 'm'):
                        ck(f"major {o} has {M} semitones" in seg and f"minor {o} has {M - 1}" in seg, f"m: {where}: {x['k']} step 2 lacks the major/minor sizes {M}/{M - 1}: {seg}")
                        want = f"so {s} makes it {'major' if q == 'M' else 'minor'}"
                    elif q == 'A':
                        ck(f"major {o} has {M} semitones" in seg, f"m: {where}: {x['k']} step 2 lacks the major size {M}: {seg}")
                        want = f"so {s} is one more: a stretched {o}, called augmented"
                    else:
                        ck(f"minor {o} has {M - 1} semitones" in seg, f"m: {where}: {x['k']} step 2 lacks the minor size {M - 1}: {seg}")
                        want = f"so {s} is one fewer: a squeezed {o}, called diminished"
                ck(want in seg, f"m: {where}: {x['k']} step 2 should say '{want}': {seg}")
                qual = iv.niceName.rsplit(' ', 1)[0].lower().replace('-', ' ')
                ck(qual in seg.lower(), f"m: {where}: {x['k']} quality word '{qual}' (music21) missing: {seg}")
                if n in PREF and s != PREF[n] or n not in PREF and q in ('A', 'd', 'AA'):
                    ck(not ('augmented' in seg and 'diminished' in seg), f"m: {where}: {x['k']} says both augmented and diminished: {seg}")
                nq += 1
        ck(nq > 17 * 12 * 3, f"m: only {nq} spellings checked")
        # also a fixed sample, worded exactly (the step-2 text from C for A4, as approved in the mock-up)
        A4 = [r for r in Q if r['st'] == 'C' and r['k'] == 'A4' and r['dir'] == 'up'][0]['t2']
        ck('A 4th is normally 5 semitones (perfect), so 6 is one more' in A4 and 'A 5th is normally 7 semitones (perfect), so 6 is one fewer' in A4, f"m: C A4 step 2: {A4}")

        # n (fix C3): step 3's resolution of the six-semitone sound, from the notes shown
        RS = await pg.evaluate("""()=>{const iv=IVS.find(x=>x.k==='A4'),o=[];const nn=n=>[n.name,n.oct,n.midi];for(const st of PADS.flat())for(const dir of ['up','down','harm']){const I=ivSpellInfo(iv,st,dir),c=I.alts.find(x=>!x.unavailable);
           if(!c){o.push({st,dir,none:true,t3:I.steps[2].text});continue}const r=ivResolve(I.a,I.b,c.notes[1]);o.push({st,dir,t3:I.steps[2].text,a:nn(I.a),b:nn(I.b),c:nn(c.notes[1]),a1:nn(r.a1),b1:nn(r.b1),a2:nn(r.a2),c1:nn(r.c1),pr:[r.a1,r.b1,r.a2,r.c1].map(n=>pretty(n.name))})}return o}""")
        def P(x):
            pp = m21p.Pitch(m21name(x[0])); pp.octave = x[1]
            return pp
        for r in RS:
            where = f"{r['st']} A4 {r['dir']}"
            ck(not r.get('none'), f"n: {where}: no written five-letter spelling")
            if r.get('none'):
                continue
            for x0, x1 in ((r['a'], r['a1']), (r['b'], r['b1']), (r['a'], r['a2']), (r['c'], r['c1'])):
                ck(P(x0).midi == x0[2] and P(x1).midi == x1[2], f"n: {where}: octave bookkeeping {x0} {x1}")
                mv = m21int.Interval(P(x0), P(x1))
                ck(mv.name == 'm2' and mv.generic.undirected == 2, f"n: {where}: {x0[0]} to {x1[0]} is {mv.name}, not a semitone to the next letter")
            o6, i3 = m21int.Interval(P(r['a1']), P(r['b1'])), m21int.Interval(P(r['a2']), P(r['c1']))
            ck(o6.generic.undirected == 6 and abs(o6.semitones) == 8 and abs(r['b1'][2] - r['a1'][2]) > 6, f"n: {where}: A4 resolves to {o6.name}, expected a 6th, opening out")
            ck(i3.generic.undirected == 3 and abs(i3.semitones) == 4 and abs(r['c1'][2] - r['a2'][2]) < 6, f"n: {where}: d5 resolves to {i3.name}, expected a 3rd, closing in")
            ck(all(x in r['t3'] for x in r['pr']) and 'opening out to a 6th' in r['t3'] and 'closing in to a 3rd' in r['t3'], f"n: {where}: step 3 text {r['t3']}")

        # p (fix C13): the explainer wording is pinned
        src = (REPO / 'index.html').read_text()
        blk = src[src.index('/* IVALT-BEGIN'):src.index('/* IVALT-END */')]
        now = hashlib.sha256(blk.encode('utf-8')).hexdigest()
        ck(now == IVALT_HASH, f"p: the explainer wording changed (now {now}, pinned {IVALT_HASH}). Review it, then update IVALT_HASH in this file (see p in the docstring).")

        # f
        ck([t['id'] for t in D['trail']] == TRAIL_IDS, f"f: IVTRAIL order {[t['id'] for t in D['trail']]}")
        for t in D['trail']:
            ck(t.get('label') and t.get('plain') and t['plain'].count('. ') == 0, f"f: {t['id']} needs a label and one plain sentence")
            tg = t.get('target')
            if tg is not None:
                ck(tg.get('room') in D['rooms'], f"f: {t['id']} targets room {tg.get('room')}, not in {D['rooms']}")
                if tg.get('tab'):
                    ck(tg['room'] == 'keys' and tg['tab'] in D['ktabs'], f"f: {t['id']} targets tab {tg['tab']}, not in {D['ktabs']}")

        # g: Together
        G = await pg.evaluate("""()=>{lvlSet(1);KS.tab='intervals';location.hash='keys';room('keys');renderKeysRoom();KS.iv={start:'D',k:'P5',dir:'up'};renderIntervals();
          const calls=[],orig=window.play;window.play=function(m,g,k){calls.push([m.slice(),g,k])};try{document.querySelector('[data-kivd="harm"]').click()}finally{window.play=orig}
          const up=ivNotes('D',ivCur(),'up').map(n=>n.name+n.midi),hm=ivNotes('D',ivCur(),'harm').map(n=>n.name+n.midi);
          const on=document.querySelector('[data-kivd="harm"]').classList.contains('on'),defs=(document.getElementById('ivDefs')||{}).textContent||'';
          const cap=[];const dl=window.drawLine;window.drawLine=function(el,notes){if(el&&el.id==='ivStaff')cap.push(notes.length);return dl.apply(this,arguments)};renderIntervals();window.drawLine=dl;
          return{calls,up,hm,on,dir:KS.iv.dir,defs,sub:document.getElementById('ivSub').textContent,btn:[...document.querySelectorAll('#ivDir [data-kivd]')].map(b=>b.dataset.kivd),cap}}""")
        ck(G['btn'] == ['up', 'down', 'harm'], f"g: direction buttons {G['btn']}")
        ck(len(G['calls']) == 1 and len(G['calls'][0][0]) == 2 and G['calls'][0][1] == 0, f"g: Together must call play([a,b],0): {G['calls']}")
        ck(G['up'] == G['hm'], f"g: harm spells {G['hm']}, up spells {G['up']}")
        ck(G['on'] and G['dir'] == 'harm', 'g: Together button not selected after the click')
        ck('Melodic' in G['defs'] and 'Harmonic' in G['defs'], f"g: melodic/harmonic lines missing: '{G['defs']}'")
        ck('together' in G['sub'], f"g: subtitle '{G['sub']}'")
        ck(G['cap'] and G['cap'][-1] == 4, f"g: stave should draw start, interval, the together chord and the inverted chord: {G['cap']}")

        # h: retired keys fall back to M3
        for bad in ['A2', 'A5', 'd7', 'A6', 'd5', 'Tritone', 'zz']:
            H = await pg.evaluate(f"""()=>{{let err=null;try{{KS.iv={{start:'C',k:'{bad}',dir:'up'}};renderIntervals()}}catch(e){{err=String(e)}}
              const k1=KS.iv.k,nm=document.getElementById('ivName').textContent;let err2=null;KS.iv.k='{bad}';
              const orig=window.play;window.play=()=>{{}};try{{document.querySelector('[data-kis="E"]').click()}}catch(e){{err2=String(e)}}finally{{window.play=orig}}
              return{{err,k1,nm,err2,k2:KS.iv.k}}}}""")
            ck(H['err'] is None and H['err2'] is None and H['k1'] == 'M3' and H['nm'] == 'major 3rd' and H['k2'] == 'M3', f"h: retired key {bad}: {H}")
        H = await pg.evaluate("()=>{KS.iv={start:'C',k:'M3',dir:'sideways'};renderIntervals();return KS.iv.dir}")
        ck(H == 'up', f"h: an unknown direction should fall back to up, got {H}")

        # c, i: every level
        for lv in range(1, 8):
            errs.clear()
            try:
              I = await pg.evaluate(f"""()=>{{lvlSet({lv});KS.iv={{start:'C',k:'M3',dir:'up'}};KS.tab='intervals';location.hash='keys';room('keys');renderKeysRoom();
              const G=KS.gym;G.mode='name';G.dirs={{up:true,down:true,harm:true}};const orig=window.play;window.play=()=>{{}};
              const seen=new Set();let chips=[];for(let i=0;i<60;i++){{newQ();renderGymUI();chips=[...document.querySelectorAll('#ivGym [data-kga]')].map(b=>b.textContent.trim());seen.add(G.q.iv.k)}}
              const q=G.q;document.querySelector('#ivGym [data-kga="'+q.iv.k+'"]').click();const fb=(document.querySelector('#ivGym .ok,#ivGym .iss')||{{}}).textContent||'';
              newQ();renderGymUI();const wrong=gymSet().find(x=>x.k!==G.q.iv.k);let fb2='';if(wrong){{document.querySelector('#ivGym [data-kga="'+wrong.k+'"]').click();fb2=(document.querySelector('#ivGym .ok,#ivGym .iss')||{{}}).textContent||''}}
              const q2=G.q;let fbA4=null;if(gymSet().some(x=>x.k==='A4')){{G.q={{iv:IVS.find(x=>x.k==='A4'),dir:'up',m0:60,m1:66,ans:null}};renderGymUI();document.querySelector('#ivGym [data-kga="A4"]').click();fbA4=(document.querySelector('#ivGym .ok')||{{}}).textContent||''}}
              window.play=orig;G.q=null;
              const list=document.getElementById('ivList'),rows=list?[...list.querySelectorAll('[data-kiv]')].map(b=>b.dataset.kiv):[];
              const nw=list&&list.querySelector('.lvband.new'),none=nw?!!nw.querySelector('.lvnone'):null,nnew=nw?nw.querySelectorAll('[data-kiv]').length:-1;
              return{{chips,want:gymSet().map(x=>x.k),seen:[...seen],fb,fb2,fbA4,rows,none,nnew,noneTxt:nw&&nw.querySelector('.lvnone')?nw.querySelector('.lvnone').textContent:''}}}}""")
            except Exception as e:
                ck(False, f"c/i: L{lv} the Gym or picker could not be driven: {str(e)[:200]}")
                continue
            await pg.wait_for_timeout(150)
            want = [x['k'] for x in D['ivs']]   # L145: all 12 at every level
            ck(I['chips'] == want and I['want'] == want, f"c: L{lv} chips {I['chips']}, expected {want}")
            ck(len(I['chips']) == len(set(I['chips'])), f"c: L{lv} duplicate chips {I['chips']}")
            ck(not any('ritone' in c for c in I['chips']), f"c: L{lv} a chip says Tritone")
            ck(set(I['seen']) <= set(want), f"c: L{lv} the Gym asked {I['seen']}, outside {want}")
            if I['fb2']:
                ck(re.search(r'It was an? ', I['fb2']) and not re.search(r'It was a [aeiou]|It was an [^aeiou]', I['fb2']), f"c: L{lv} wrong-answer feedback grammar (fix C10): '{I['fb2']}'")
            for fb in (I['fb'], I['fb2']):
                names = [x['n'] for x in D['ivs'] if x['n'] in fb]
                ck(len(names) == 1 or (names == [] and False), f"c: L{lv} feedback should name one interval: '{fb}'")
                ck('ritone' not in fb, f"c: L{lv} feedback says tritone: '{fb}'")
            if I['fbA4'] is not None:
                ck(I['fbA4'].count('also written d5') == 1 and 'augmented 4th' in I['fbA4'], f"c: L{lv} A4 feedback '{I['fbA4']}'")
            ck(sorted(I['rows']) == sorted(CODES), f"i: L{lv} picker rows {I['rows']}")
            if I['nnew'] == 0:
                ck(I['none'] is True and 'later update' in I['noneTxt'], f"i: L{lv} empty New band without its note: '{I['noneTxt']}'")
            ck(not errs, f"i: L{lv} errors on the Intervals tab: {errs[:3]}")
        await b.close()
    print(json.dumps({'checks': N[0], 'failures': len(FAILS), 'first': FAILS[:40]}, ensure_ascii=False, indent=1))
    sys.exit(1 if FAILS else 0)


asyncio.run(main())
