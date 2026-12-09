"""R17 (0.48): Analysis score ids and cadence anchors. No browser; needs verovio==6.4.1 (as scores/src/engrave.py).
Run: python3 tests/score_ids_test.py <repo dir>

ids     In the three chorale engravings (closed score, satb2gs) every note carries the id of its own voice: on the upper
        staff layer 1 is the soprano (Humdrum field 4) and layer 2 the alto (field 3); on the lower staff layer 1 is the
        tenor (field 2) and layer 2 the bass (field 1). Before R17 six tenor-bass unisons had their ids swapped.
anchor  Every cadence's anchor note starts exactly when the cadence arrives (meta.json "a", to 2 ms), so the cadence tag
        and the blind-analysis excerpt hang on the arrival chord. Before R17 three K. 331 Var. III anchors sat
        208-625 ms late (on a later note of the arrival bar's figuration).
a8      (0.52 A8, audit R109-R116, L140) scores/meta.json against tests/fixtures/a8_analysis.json: the six hand-corrected
        numerals (and the old ones gone); every cadence whose last two chords are a chord of V (X/V) then V carries both
        readings, imperfect in the home key first, then perfect in the key of V; the K. 331 theme and Variation III write
        their bar 8 and 18 closes as predominant - cadential 6/4 - V(7) - I and link to each other; K. 545 T 5-12 with a
        one-bar lead-in (13, and 58 in the recapitulation); O Haupt phrase 3 carries a tag; The Entertainer's credit says
        "Form layer", and no credit says "computed by the app" where all the labels are hand-entered (K. 331, Chopin).
order   (audit 050 R10) meta.json "order" is built from each Humdrum source's expansion list (scores/src/playorder.py): written
        repeats are played, and no first-ending bar is followed straight by its second-ending bar.
"""
import sys, json, pathlib, re
import xml.etree.ElementTree as ET

REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
sys.path.insert(0, str(REPO / 'scores' / 'src'))
import engrave  # noqa: E402

NS = '{http://www.w3.org/2000/svg}'
FIELD = {(0, 0): '4', (0, 1): '3', (1, 0): '2', (1, 1): '1'}
fails, n = [], {'note ids checked': 0, 'cadence anchors checked': 0}
meta = json.loads((REPO / 'scores' / 'meta.json').read_text())

# ---- ids ----
for key in sorted(engrave.CHORALES):
    for suf in ['', '.t', '.p']:
        root = ET.parse(REPO / 'scores' / f'{key}{suf}.svg').getroot()
        for me in root.iter(NS + 'g'):
            if me.get('data-class') != 'measure':
                continue
            staves = [g for g in me if g.get('data-class') == 'staff']
            for si, st in enumerate(staves):
                layers = [g for g in st if g.get('data-class') == 'layer']
                for li, ly in enumerate(layers):
                    for nt in ly.iter(NS + 'g'):
                        if nt.get('data-class') != 'note':
                            continue
                        nid = nt.get('data-id')
                        n['note ids checked'] += 1
                        want = FIELD.get((si, li))
                        got = re.search(r'F(\d)', nid).group(1)
                        if got != want:
                            fails.append(f'ids {key}{suf}: {nid} sits in staff {si + 1} layer {li + 1} (field {want} expected)')

# ---- anchors ----
for key, m in meta.items():
    if not m['cads']:
        continue
    raw = engrave.prep(key, (engrave.HERE / engrave.SRC[key]).read_text())
    nt = engrave.note_table(engrave.toolkit({'xmlIdSeed': 1}, raw))
    onsets = sorted({v[0] for v in nt.values()})
    for c in m['cads']:
        n['cadence anchors checked'] += 1
        if c['id'] not in nt:
            fails.append(f"anchor {key}: {c['id']} is not a sounding note")
            continue
        on = nt[c['id']][0]
        if abs(on - c['a']) > 2:
            fails.append(f"anchor {key} {c.get('bar', '')} {c['ch']}: anchor {c['id']} starts at {on} ms, the cadence arrives at {c['a']} ms ({on - c['a']:+d} ms)")
        if not any(abs(o - c['a']) <= 2 for o in onsets):
            fails.append(f"anchor {key} {c['ch']}: no note starts at the arrival time {c['a']} ms")

# ---- order (audit 050 R10): the playing order comes from each source's own repeat structure ----
# meta.json "order" equals what scores/src/playorder.py builds from the Humdrum expansion lists; every score with a repeat plays it;
# no first-ending bar (section X1) is followed straight by its second-ending bar (X2) in the bars as played.
import playorder  # noqa: E402
built, probs = playorder.build()
fails += [f'order: {p}' for p in probs]
n['scores with a play order'] = 0
n['first endings checked'] = 0
for key, m in meta.items():
    text = (REPO / 'scores' / 'src' / playorder.SRC[key]).read_text()
    exp, labels, _ = playorder.sections(text)
    if m.get('order') != built[key].get('order'):
        fails.append(f'order {key}: meta.json "order" is not what playorder.py builds from the source (run python3 scores/src/playorder.py)')
    if not exp:
        if m.get('order'):
            fails.append(f'order {key}: a play order without a repeat structure in the source')
        continue
    n['scores with a play order'] += 1
    if len(exp) > len(set(exp)) and len(m.get('order', [])) != len(exp):
        fails.append(f'order {key}: the written repeats are not played ({len(m.get("order", []))} spans for {len(exp)} sections)')
    # bars as played
    bars = []
    for s0, e0 in m.get('order', [[0, 10 ** 9]]):
        bars += [b[1] for b in m['measures'] if s0 <= b[2] < e0]
    # a bar belongs to the last section label before the next bar's barline (labels sit straight after a barline)
    names = [x for x, _ in labels]
    bl = [int(re.search(r'L(\d+)', b[1]).group(1)) for b in m['measures']]
    sec_of = {}
    for i, b in enumerate(m['measures']):
        nxt = bl[i + 1] if i + 1 < len(bl) else 10 ** 9
        sec_of[b[1]] = ([x for x, ln in labels if ln < nxt] or names)[-1]
    firsts = {x for x in names if re.match(r'^[A-Z]+1$', x)}
    for f in firsts:
        second = f[:-1] + '2'
        f_bars = [b[1] for b in m['measures'] if sec_of[b[1]] == f]
        s_bars = [b[1] for b in m['measures'] if sec_of[b[1]] == second]
        if not f_bars or not s_bars:
            continue
        n['first endings checked'] += 1
        for i in range(len(bars) - 1):
            if bars[i] == f_bars[-1] and bars[i + 1] == s_bars[0]:
                fails.append(f'order {key}: first-ending bar {bars[i]} ({f}) is followed straight by second-ending bar {bars[i + 1]} ({second})')
        if f_bars[-1] not in bars:
            fails.append(f'order {key}: first ending {f} is never played')

# ---- a8 (0.52 A8): hand-checked Analysis data ----
FX = json.loads((REPO / 'tests' / 'fixtures' / 'a8_analysis.json').read_text())
n['a8 checks'] = 0
for x in FX['labels']:
    n['a8 checks'] += 1
    L = meta[x['score']]['labels']
    hit = [l for l in L if l['id'] == x['id']]
    if not hit or hit[0]['t'] != x['t']:
        fails.append(f"a8 {x['score']} bar {x['bar']}: label at {x['id']} is {hit and hit[0]['t']}, expected {x['t']} (was {x['was']})")
    if any(l['t'] == x['was'] for l in L) and x['was'] not in ('IV',):
        # the old label may not come back anywhere in the score, except where the same numeral is right elsewhere
        if not (x['score'] == 'ohaupt' and x['was'] == 'vii°6'):
            fails.append(f"a8 {x['score']}: old label {x['was']} still present")
    if x.get('cad') and not any(c['ch'] == x['cad'] for c in meta[x['score']]['cads']):
        fails.append(f"a8 {x['score']}: the cadence table no longer reads {x['cad']}, the chord row and the table disagree")
# O Haupt bar 5 beat 4: the chord row and the cadence table name the same chord (V43, not vii°6)
oh5 = [l['t'] for l in meta['ohaupt']['labels'] if l['id'] in ('note-L58F1', 'note-L59F2')]
if oh5 != ['V43']:
    fails.append(f'a8 ohaupt bar 5 beat 4: chord row {oh5}, the cadence table says V43')
xv = re.compile(r'^(?:V[^/]*|vii[°ø][^/]*)/V(?![a-z])')
fx_both = {(b['score'], b['bar_or_index']): b for b in FX['both_readings']}
found = set()
for key, m in meta.items():
    for i, c in enumerate(m['cads']):
        p_ = re.split(r'\s+–\s+', c['ch'])
        if len(p_) >= 2 and xv.match(p_[-2].strip()) and re.match(r'^V(?![a-z/])', p_[-1].strip()):
            n['a8 checks'] += 1
            found.add((key, i))
            b = fx_both.get((key, i))
            t = c['t']
            if not b:
                fails.append(f'a8 {key} cadence {i + 1} ({c["ch"]}): an X/V - V close not in the fixture')
                continue
            if not (t.startswith(f"Imperfect cadence in {b['home']}") and f"perfect cadence in {b['new']}" in t and 'heard alone' in t):
                fails.append(f'a8 {key} cadence {i + 1} ({c["ch"]}): does not carry both readings (imperfect in {b["home"]}, then perfect in {b["new"]}): {t}')
if found != set(fx_both):
    fails.append(f'a8 X/V - V closes: found {sorted(found)}, fixture lists {sorted(fx_both)}')
for k, bars in FX['k331_close'].items():
    for bar, ch in bars.items():
        n['a8 checks'] += 1
        c = next((c for c in meta[k]['cads'] if str(c.get('bar')) == bar), None)
        if not c or c['ch'] != ch or 'cadential 6/4' not in c['t']:
            fails.append(f'a8 {k} bar {bar}: {c and c["ch"]} / {c and c["t"]}, expected {ch} with a cadential 6/4')
if meta['k331a'].get('see', {}).get('k') != 'k331d' or meta['k331d'].get('see', {}).get('k') != 'k331a':
    fails.append('a8 the K. 331 theme and Variation III are not linked to each other')
ks = [s_[:3] for s_ in meta['k545']['sections']]
for want in FX['k545_sections']:
    n['a8 checks'] += 1
    if want not in ks:
        fails.append(f'a8 k545: section {want} missing ({ks})')
if any('bar 13 is the pause' in s_[4] for s_ in meta['k545']['sections']):
    fails.append('a8 k545: still says bar 13 is the pause')
w = FX['ohaupt_weak_close']
if meta['ohaupt']['cads'][w['index']].get('tag') != w['tag']:
    fails.append(f"a8 ohaupt phrase 3: tag {meta['ohaupt']['cads'][w['index']].get('tag')}, expected {w['tag']}")
es = meta['entertainer']['src']
if FX['entertainer_src_has'] not in es or FX['entertainer_src_not'] in es:
    fails.append(f'a8 entertainer credit: {es}')
# no credit says "computed by the app" for a score whose Analysis labels are all hand-entered (only the chorales' are computed)
for k, m in meta.items():
    if not m['labels'] and 'computed by the app' in m['src']:
        fails.append(f'a8 {k} credit says "computed by the app", but the score has no computed labels')
for suf in ('', '.t', '.p'):
    if FX['entertainer_src_not'] in (REPO / 'scores' / f'entertainer{suf}.svg').read_text():
        fails.append(f'a8 entertainer{suf}.svg: the embedded credit still says "computed by the app" (run python3 scores/src/credit.py)')

print(json.dumps({'counts': n, 'failures': len(fails)}, indent=1))
for f in fails:
    print('FAIL', f)
sys.exit(1 if fails else 0)
