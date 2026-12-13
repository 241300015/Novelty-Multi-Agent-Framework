import json, csv, collections
from pathlib import Path
import jsonschema
T = Path('outputs/context-study-20261213')

def score(f):
    a = json.loads(f.read_text())
    p = a['request']
    g = a['group']
    u = a.get('result', {}).get('usage', {})
    r = dict(model=a['model'], case=a['case'], group=g, sec=a['seconds'], tokens=u.get('total_tokens'), prompt=u.get('prompt_tokens'), cached=u.get('prompt_tokens_details', {}).get('cached_tokens'), output=u.get('completion_tokens'), http=a.get('status'), finish='', valid=False, pairs='', issues='', error='')
    if a.get('status') != 200:
        r['error'] = a.get('error') or a['result']['error']['message']
        return r
    x = a['result']['choices'][0]
    r['finish'] = x['finish_reason']
    try:
        o = json.loads(x['message']['content'])
    except ValueError:
        r['error'] = 'json'
        return r
    schema = p['response_format']['json_schema']['schema']
    errors = list(jsonschema.Draft202012Validator(schema).iter_errors(o))
    u = p['messages'][-1]['content']
    c = json.loads(u[u.index('{'):u.rindex('}') + 1])
    reasons = [e.validator for e in errors]
    if g in ('E', 'F', 'G'):
        points = o.get('points', [])
        r['issues'] = len(points)
        if not points:
            reasons.append('empty')
    else:
        pairs = {x['option_id']: x['point_ids'] for x in c['comparison_options']}
        rows = {x.get('point_id', '?'): x for x in o.get('point_reviews', [])}
        rel = {x.get('option_id', '?'): x.get('relation', '?') for x in o.get('comparisons', [])}
        r['pairs'] = ''.join((rel.get(k, '?')[:2] for k in pairs))
        r['issues'] = '/'.join((x.get('status', '?')[0] for x in rows.values()))
        if o.get('read_requests'):
            if rows or rel or o.get('missing_contributions'):
                reasons.append('mixed')
            else:
                r['issues'] = 'read'
        else:
            if set(rows) != {k['point_id'] for k in c['points']} or len(o.get('point_reviews', [])) != len(rows):
                reasons.append('points')
            if set(rel) != set(pairs) or len(o.get('comparisons', [])) != len(pairs):
                reasons.append('pairs')
            for pid, row in rows.items():
                if (row.get('status') == 'pass') != (not row.get('issues')):
                    reasons.append('status')
                for issue in row.get('issues', []):
                    related = issue.get('related_point_ids', [])
                    if not set(related) <= set(rows) or pid in related or (issue.get('code') == 'duplicate' and len(related) != 1):
                        reasons.append('related')
            for k, (b, d) in pairs.items():
                if k not in rel or b not in rows or d not in rows:
                    continue
                dup = any((x.get('code') == 'duplicate' and x.get('related_point_ids') == [j] for h, j in ((b, d), (d, b)) for x in rows[h].get('issues', [])))
                if rel[k] == 'duplicate' and (not dup) and (g[-1] in 'AB'):
                    reasons.append('duplicate-link')
                if rel[k] != 'duplicate' and dup:
                    reasons.append('conflict')
                if rel[k] == 'uncertain' and all((rows[j]['status'] == 'pass' for j in (b, d))):
                    reasons.append('uncertain')
    r['error'] = ','.join(sorted(set(reasons)))
    r['valid'] = not reasons
    return r
rows = [score(f) for f in sorted(T.glob('?B/*/*.json'))]
with open(T / 'calls.csv', 'w') as out:
    w = csv.DictWriter(out, rows[0])
    w.writeheader()
    w.writerows(rows)
print(len(rows), sum((x['tokens'] or 0 for x in rows)), sum((x['tokens'] == None for x in rows)))
