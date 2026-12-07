"""Play order for the Analysis room (audit 050, R10). No Verovio needed.
Run from the repo root: python3 scores/src/playorder.py          (writes scores/meta.json)
                        python3 scores/src/playorder.py --check  (exit 1 if meta.json is out of date)

Each Humdrum source gives its own repeat structure: section labels (*>A, *>A1, *>A2 ...) and an expansion list
(*>[A,A1,A,A2,...]) that plays the written repeats with first and second endings. For every score that has one,
meta.json gets "order": a list of [start ms, end ms] spans of its "events" time line, in playing order.
A section starts at the bar that holds its label (the bar whose id line is the last at or before the label; every label
sits straight after a barline, which is checked) and ends where the next section in the file starts. Scores without an
expansion list (the Chopin preludes) get no "order" and play straight through.
"""
import json, re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
META = HERE.parent / 'meta.json'
SRC = {'chorale': 'chor001.krn', 'ohaupt': 'chor080.krn', 'jesu': 'chor138.krn',
       'k545': 'sonata15-1.krn', 'k331a': 'sonata11-1a.krn', 'k331d': 'sonata11-1d.krn',
       'maple': 'mapleleaf.krn', 'entertainer': 'entertainer.krn',
       'chopin7': '028-1-BH-007.krn', 'chopin20': '028-1-BH-020.krn'}


def sections(text):
    """(expansion list or None, [(label, line)], problems). Lines are 1-based, as in Verovio's ids."""
    exp, labels, probs, last_data = None, [], [], None
    for n, line in enumerate(text.split('\n'), 1):
        tok = line.split('\t')[0]
        m = re.match(r'^\*>\[(.*)\]$', tok)
        if m:
            exp = exp or m.group(1).split(',')
            continue
        m = re.match(r'^\*>([A-Za-z0-9_]+)$', tok)
        if m:
            labels.append((m.group(1), n))
            if last_data is not None and not last_data.startswith('='):
                probs.append(f'label {m.group(1)} (line {n}) is not straight after a barline')
            continue
        if tok and not tok.startswith('!') and not tok.startswith('*'):
            last_data = tok
    return exp, labels, probs


def order(key, m, text):
    exp, labels, probs = sections(text)
    if not exp:
        return None, probs
    bars = [(int(re.search(r'L(\d+)', b[1]).group(1)), b[2]) for b in m['measures']]
    end = max(e[0] + e[2] for e in m['events'])
    start = {}
    for name, ln in labels:
        at = [ms for bl, ms in bars if bl <= ln]
        start[name] = at[-1] if at else 0
    names = [n for n, _ in labels]
    span = {n: [start[n], start[names[i + 1]] if i + 1 < len(names) else end] for i, n in enumerate(names)}
    for n in exp:
        if n not in span:
            probs.append(f'{key}: section {n} in the expansion list has no label')
    return [span[n] for n in exp if n in span], probs


def build():
    meta = json.loads(META.read_text())
    probs = []
    for key, m in meta.items():
        o, p = order(key, m, (HERE / SRC[key]).read_text())
        probs += [f'{key}: {x}' for x in p]
        if o:
            m['order'] = o
        else:
            m.pop('order', None)
    return meta, probs


if __name__ == '__main__':
    meta, probs = build()
    if probs:
        raise SystemExit('\n'.join(probs))
    out = json.dumps(meta, ensure_ascii=False)
    if '--check' in sys.argv:
        sys.exit(0 if out == META.read_text() else 1)
    META.write_text(out)
    for k, m in meta.items():
        print(k, m.get('order'))
