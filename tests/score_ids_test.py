"""R17 (0.48): Analysis score ids and cadence anchors. No browser; needs verovio==6.4.1 (as scores/src/engrave.py).
Run: python3 tests/score_ids_test.py <repo dir>

ids     In the three chorale engravings (closed score, satb2gs) every note carries the id of its own voice: on the upper
        staff layer 1 is the soprano (Humdrum field 4) and layer 2 the alto (field 3); on the lower staff layer 1 is the
        tenor (field 2) and layer 2 the bass (field 1). Before R17 six tenor-bass unisons had their ids swapped.
anchor  Every cadence's anchor note starts exactly when the cadence arrives (meta.json "a", to 2 ms), so the cadence tag
        and the blind-analysis excerpt hang on the arrival chord. Before R17 three K. 331 Var. III anchors sat
        208-625 ms late (on a later note of the arrival bar's figuration).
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

print(json.dumps({'counts': n, 'failures': len(fails)}, indent=1))
for f in fails:
    print('FAIL', f)
sys.exit(1 if fails else 0)
