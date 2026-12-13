from inspect_inputs import calls, ctx, sets, Path, json
import time, http.client, hashlib, concurrent.futures, copy
T = Path('outputs/context-study-20261213')

def request(m, case, g, p):
    if m not in ('4B', '9B'):
        raise ValueError('Only the two study models are supported')
    d = T / m / case
    d.mkdir(parents=True, exist_ok=True)
    f = d / (g + '.json')
    if f.exists():
        return
    p['model'] = 'DEV-' + m
    body = json.dumps(p, ensure_ascii=False).encode()
    t = time.monotonic()
    rec = {'group': g, 'case': case, 'model': m, 'request': p, 'sha256': hashlib.sha256(body).hexdigest()}
    try:
        c = http.client.HTTPConnection('127.0.0.1', 8000 if m == '4B' else 8001, timeout=200)
        c.request('POST', '/v1/chat/completions', body, {'Content-Type': 'application/json'})
        r = c.getresponse()
        rec['status'] = r.status
        rec['result'] = json.loads(r.read())
    except Exception as e:
        rec['error'] = str(e)
    rec['seconds'] = round(time.monotonic() - t, 3)
    f.write_text(json.dumps(rec, ensure_ascii=False, indent=2))
    print(m, case, g, rec['seconds'], rec.get('status'), rec.get('result', {}).get('usage'), flush=True)

def setup(i, g):
    a = calls(sets[i])
    p = copy.deepcopy(a[2]['request_payload'])
    msgs = p['messages']
    if g in 'BD':
        msgs[1:1] = [{'role': 'user', 'content': 'Previous reading question (already answered): ' + ctx(a[0]['request_payload'])['question']}, {'role': 'assistant', 'content': a[0]['response']['content']}]
    if g in 'CD':
        s = msgs[0]['content']
        assert 'Mark one candidate revise' in s
        s = s.replace('Mark one candidate revise with a duplicate issue.', 'Record duplication only in comparisons. The runtime will route duplicate pairs for resolution. Do not repeat them as issues.')
        msgs[0]['content'] = '\n'.join((l for l in s.splitlines() if 'A duplicate issue MUST' not in l)).replace('scope, duplicate, mixed', 'scope, mixed')
    return p

def run(m):
    for i, case, order in [(0, 'activity', 'ABDC' if m == '4B' else 'CDBA'), (1, 'land', 'CDBA' if m == '4B' else 'ABDC')]:
        for g in order:
            request(m, case, g, setup(i, g))
if __name__ == '__main__':
    import sys
    if sys.argv[1:] != ['--live-local']:
        raise SystemExit('Use --live-local for local inference; no automatic paid fallback.')
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        list(pool.map(run, ['4B', '9B']))
