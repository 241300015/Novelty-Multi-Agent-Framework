from pathlib import Path
import csv, json, hashlib, collections
T = Path('outputs/context-study-20261213')
rows = list(csv.DictReader((T / 'calls.csv').open()))
facts = []
for r in rows:
    m, c, g = (r['model'], r['case'], r['group'])
    a = json.loads((T / m / c / (g + '.json')).read_text())
    p = a['request']
    assert hashlib.sha256(json.dumps(p, ensure_ascii=False).encode()).hexdigest() == a['sha256']
    assert p['model'] == 'DEV-' + m and p['temperature'] == 0
    if g.startswith('native'):
        q = json.loads((T / m / c / (g[-1] + '.json')).read_text())['request']
        assert p == q and list(p['response_format']['json_schema']['schema']) != list(q['response_format']['json_schema']['schema'])
    if g not in ('E', 'F', 'G') or r['valid'] != 'True':
        continue
    s = p['messages'][1]['content']
    ctx = json.loads(s[s.index('{'):s.rindex('}') + 1])
    lookup = {x['source_location']: x['text'] for x in ctx['metadata'] + ctx['reads']}
    pts = json.loads(a['result']['choices'][0]['message']['content'])['points']
    anchors = {'人工提取': (['手动', '手工', '人工', 'manual'], ['manual']), '投票': (['投票', 'voting'], ['vot']), '遮挡': (['遮挡', '遮蔽', 'occlusion'], ['occlusion'])} if c == 'activity' else {'微调': (['微调', 'fine-tun', 'fine tun'], ['fine-tun', 'fine tun']), '旋转': (['旋转', 'rotat'], ['rotat']), 'San Diego': (['san diego', '圣迭戈'], ['san diego'])}
    for key, (zh, en) in anchors.items():
        hit = []
        ref = []
        for i, x in enumerate(pts, 1):
            text = ' '.join([x['claim']] + x['technical_features']).lower()
            if any((t in text for t in zh)):
                hit.append(i)
                if any((t in lookup[loc].lower() for loc in x['source_locations'] for t in en)):
                    ref.append(i)
        facts.append(dict(model=m, case=c, group=g, anchor=key, mentions=' '.join(map(str, hit)), matched=' '.join(map(str, ref))))
with open(T / 'anchors.csv', 'w') as out:
    w = csv.DictWriter(out, facts[0])
    w.writeheader()
    w.writerows(facts)
for g in ('F', 'G', 'E'):
    f = [x for x in facts if x['group'] == g]
    print(g, len(f), sum((bool(x['mentions']) for x in f)), sum((bool(x['matched']) for x in f)), sum((int(x['prompt']) for x in rows if x['group'] == g)))
for group in ('', 'native', 'fixed'):
    for k in 'ABCD':
        a = [x for x in rows if x['group'] == group + k]
        print(group + k, len(a), sum((x['valid'] == 'True' for x in a)), [x['pairs'] for x in a])
print(len(rows), {k: sum((int(x[k] or 0) for x in rows)) for k in ('prompt', 'output', 'tokens', 'cached')}, sum((not x['tokens'] for x in rows)))
