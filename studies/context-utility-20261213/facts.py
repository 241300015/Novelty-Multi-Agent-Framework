from run import T, sets, json
import re
for i, case in enumerate(['activity', 'land']):
    doc = json.loads((sets[i] / 'paper-input.json').read_text())['full_text']
    for term in ['manually', 'vot', 'occlusion', 'mask', 'automatically'] if not i else ['rotat', 'san diego', 'fine-tun', 'augment']:
        hits = list(re.finditer(term, doc, re.I))
        print(term, len(hits), [h.start() for h in hits[:10]])
        for h in sorted(hits, key=lambda h: abs(h.start() - (22000 if not i else 37500)))[:2]:
            print(h.start(), doc[h.start() - 65:h.start() + 108].replace('\n', ' '))
    for f in sorted(T.glob(f'?B/{case}/[EFG].json')):
        a = json.loads(f.read_text())
        try:
            points = json.loads(a['result']['choices'][0]['message']['content'])['points']
        except:
            continue
        for j, k in enumerate(points):
            st = str(k['technical_features']) + k['claim']
            print(a['model'], a['group'], j + 1, ','.join((l.split(':', 3)[-1] for l in k['source_locations'])), ','.join((w for w in ['手动', '人工', '手工', '投票', '遮挡', '旋转', '微调', 'San Diego', '自动'] if w in st)), str(k['technical_features'])[:75])
