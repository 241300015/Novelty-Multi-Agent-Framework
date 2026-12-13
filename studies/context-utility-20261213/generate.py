from run import calls, ctx, sets, request, hashlib, json, concurrent
from novelty_agent_framework.core.paper_reading import PaperReader, PaperReadingReference

def make(i, g):
    p = calls(sets[i])[1]['request_payload']
    if g == 'F':
        return p
    c = ctx(p)
    _, rid, h, _ = c['reads'][0]['source_location'].split(':', 3)
    idx = next((x for x in sets[i].glob('*/paper-input/snapshots/*/content-list.json') if hashlib.sha256(x.read_bytes()).hexdigest() == h))
    w = idx.parents[3]
    reader = PaperReader(PaperReadingReference(workspace=str(w.resolve()), index_path=str(idx.relative_to(w)), run_id=rid, sha256=h, paper_id=w.name))
    paper, index = reader.load()
    rows = [reader.read(s['segment_id']) for s in index['segments']]
    assert ''.join((r['text'] for r in rows)) == paper.full_text
    assert c['reads'][0] in rows
    c['reads'] = rows
    c['unread_segments'] = []
    p['response_format']['json_schema']['schema']['properties']['points']['items']['properties']['source_locations']['items']['enum'] = sorted({r['source_location'] for r in c['metadata'] + rows})
    u = p['messages'][1]['content']
    p['messages'][1]['content'] = u[:u.index('{')] + json.dumps(c, ensure_ascii=False) + u[u.rindex('}') + 1:]
    return p

def generate(m):
    for i, case in enumerate(['activity', 'land']):
        for g in 'FE' if (m == '4B') == (i == 0) else 'EF':
            request(m, case, g, make(i, g))
if __name__ == '__main__':
    import sys
    if sys.argv[1:] != ['--live-local']:
        raise SystemExit('Use --live-local for local inference; no automatic paid fallback.')
    for i in range(2):
        print(i, len(str(make(i, 'E'))))
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        list(pool.map(generate, ['4B', '9B']))
