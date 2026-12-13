"""Dominant chord types audit (0.53): every altered / extended dominant type x every root x every inversion,
checked against music21 for spelling and pitch, plus the voicing rules (omitted notes, bass), parsing round-trips,
and guitar / ukulele / bass shapes. Run: python3 tests/dominants_test.py ."""
import sys, asyncio, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'harness'))
import cjg
from playwright.async_api import async_playwright
from music21 import pitch, interval

REPO = sys.argv[1] if len(sys.argv) > 1 else '.'
IV = {'1': 'P1', '3': 'M3', '4': 'P4', '5': 'P5', 'b5': 'd5', '#5': 'A5', 'b7': 'm7', 'b9': 'm9', '9': 'M9', '#9': 'A9', '#11': 'A11', '13': 'M13', 'b13': 'm13'}
NEW = ['7b9', '7#9', '7#5', '7b5', '13', '9sus4', '9#11', '7alt', '13b9', '13#11', '7#11', '7b13', '7b9b13', '7#9#5']
FAIL = []
GAPS = []  # roots with no comfortable guitar / ukulele shape: reported, not failures (the app says so on screen)
n = 0


def want(root, d):
    p = pitch.Pitch(root.replace('b', '-') + '4').transpose(interval.Interval(IV[d]))
    return p.name.replace('-', 'b')


def ck(c, msg):
    global n
    n += 1
    if not c:
        FAIL.append(msg)


async def main():
    async with async_playwright() as p:
        b = await cjg.launch(p)
        pg = await b.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        await pg.route('**/*', cjg.make_route(REPO))
        await pg.goto('http://app/index.html#keys')
        await pg.wait_for_timeout(1500)
        data = await pg.evaluate("""(NEW)=>{const out=[];
          for(const qk of NEW){const q=Q.find(x=>x.k===qk);if(!q){out.push({qk,missing:true});continue}
            for(const root of ROOTS){const c0=chordOf(root,qk,0);
              for(let inv=0;inv<c0.ni;inv++){const c=chordOf(root,qk,inv),v=voicing(c),bn=beginnerNotes(c);
                out.push({qk,root,inv,ni:c.ni,tones:c.tones.map(t=>[t.d,t.name]),bass:c.bass.name,
                  voi:v.map(t=>[t.d,t.name,t.midi]),og:q.og||[],
                  gtr:inv===0?frettedVoicings(c,'guitar',true).map(s=>({fr:s.fr,info:shapeInfo(s,c,'guitar').sub})):null,
                  uke:inv===0?frettedVoicings(c,'uke',true).map(s=>s.fr):null,
                  bas:inv===0?bassPatterns(c).length:null})}}}
          return out}""", NEW)
        # parsing and symbols
        al = await pg.evaluate("""()=>{const r={};for(const s of ['7b9','7(b9)','7-9','7♭9','7#9','7+9','7#5','+7','aug7','7b5','7-5','13','9sus4','9sus','9#11','7alt','alt','13b9','13#11','7#11','7b13','7b9b13','7#9#5','7','9','7sus4'])r[s]=ALIAS[s.replace('♯','#').replace('♭','b')]??null;return r}""")
        gy = await pg.evaluate("""()=>{const r={};const k={k:0,mode:'maj'};for(const s of ['V7b9','V7#9','V13','V7alt','V7#5','V9sus4','V13b9','V7b9b13']){const p=parseRoman(s,k);r[s]=p?{p,a:analyse(p,k).f,num:analyse(p,k).num}:null}return r}""")
        await b.close()
    byq = {}
    for r in data:
        if r.get('missing'):
            ck(False, f'{r["qk"]}: type missing from Q'); continue
        exp = {d: want(r['root'], d) for d, _ in r['tones']}
        for d, nm in r['tones']:
            ck(nm == exp[d], f'{r["root"]}{r["qk"]} degree {d}: app {nm} vs music21 {exp[d]}')
        names = [nm for d, nm in r['tones']]
        ck(r['bass'] == names[r['inv']], f'{r["root"]}{r["qk"]} inv {r["inv"]}: bass {r["bass"]} vs {names[r["inv"]]}')
        vd = [d for d, _, _ in r['voi']]
        ck(vd[0] == r['tones'][r['inv']][0], f'{r["root"]}{r["qk"]} inv {r["inv"]}: voicing bass degree {vd[0]}')
        ck(not any(d in r['og'] for d in vd[1:]), f'{r["root"]}{r["qk"]} inv {r["inv"]}: omitted degree still in voicing {vd}')
        ck(all(d in vd for d, _ in r['tones'] if d not in r['og'] or d == r['tones'][r['inv']][0]), f'{r["root"]}{r["qk"]} inv {r["inv"]}: voicing lost a required tone {vd}')
        ms = [m for _, _, m in r['voi'][1:]]
        ck(ms == sorted(ms), f'{r["root"]}{r["qk"]} inv {r["inv"]}: right hand not ascending {ms}')
        if r['inv'] == 0:
            k = r['qk']
            byq.setdefault(k, {'g': 0, 'u': 0, 'b': 0, 'N': 0})
            byq[k]['N'] += 1
            byq[k]['g'] += 1 if r['gtr'] else 0
            byq[k]['u'] += 1 if r['uke'] else 0
            byq[k]['b'] += 1 if r['bas'] else 0
            if not r['gtr']:
                GAPS.append(f'guitar {r["root"]}{k}')
            if not r['uke']:
                GAPS.append(f'ukulele {r["root"]}{k}')
            if not r['bas']:
                FAIL.append(f'NOSHAPE bass {r["root"]}{k}')
    print('shape coverage (roots with at least one shape):', json.dumps(byq))
    print('KNOWN GAPS (no comfortable shape):', len(GAPS), GAPS)
    print('parse:', json.dumps(al, ensure_ascii=False)[:1500])
    for k, v in al.items():
        ck(v is not None, f'symbol suffix {k} not recognised')
    print('gym:', json.dumps({k: (v and (v['a'], v['num'])) for k, v in gy.items()}))
    for k, v in gy.items():
        ck(v is not None, f'Gym cannot parse {k}')
    ck(not errs, f'page errors: {errs}')
    print(json.dumps({'checks': n, 'failures': FAIL[:60], 'n_failures': len(FAIL)}, indent=1))
    sys.exit(1 if FAIL else 0)

asyncio.run(main())
