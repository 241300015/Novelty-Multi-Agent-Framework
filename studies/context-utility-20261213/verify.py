"""Validate the local experiment and build a compact comparison without calling a model."""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path("outputs/context-study-20261213")
cases = ('activity', 'land')
models = ('4B', '9B')
groups = [prefix + g for prefix in ('', 'fixed', 'native') for g in 'ABCD'] + list('EFG')
with (ROOT / 'calls.csv').open(encoding='utf-8') as stream:
    rows = list(csv.DictReader(stream))
keyed = {(r['model'], r['case'], r['group']): r for r in rows}
assert len(rows) == len(keyed)
missing = [(m, c, g) for m in models for c in cases for g in groups if (m, c, g) not in keyed]
print('Missing', missing)
with (ROOT / 'anchors.csv').open(encoding='utf-8') as stream:
    anchors = list(csv.DictReader(stream))
for g in groups:
    subset = [r for r in rows if r['group'] == g]
    ok = [r for r in subset if r['valid'] == 'True']
    print(g, len(ok), '/', len(subset), [r['model'] + r['case'] for r in ok], Counter(r['error'] for r in subset if r not in ok))
for m in models:
    for c in cases:
        for prefix in ('', 'native', 'fixed'):
            paths = [ROOT / m / c / f'{prefix}{g}.json' for g in 'ABCD']
            if not all(p.exists() for p in paths):
                continue
            a,b,d,e = [json.loads(p.read_text())['request'] for p in paths]
            assert a['response_format'] == b['response_format'] == d['response_format'] == e['response_format']
            assert a['messages'][-1] == b['messages'][-1] == d['messages'][-1] == e['messages'][-1]
            assert a['messages'][0] == b['messages'][0] != d['messages'][0] == e['messages'][0]
            assert b['messages'][1:3] == e['messages'][1:3]
            assert (len(a['messages']), len(b['messages']), len(d['messages']), len(e['messages'])) == (2,4,2,4)
        for g in 'FEG':
            part = [x for x in anchors if (x['model'], x['case'], x['group']) == (m,c,g)]
            print(m,c,g,[x['anchor'] for x in part if x['matched']])
for m in models:
    subset = [r for r in rows if r['model']==m]
    print(m, len(subset), {k: sum(int(x[k] or 0) for x in subset) for k in ['prompt','output','cached','tokens']})
if not missing:
    assert len(anchors) == 36
    print('Complete')
