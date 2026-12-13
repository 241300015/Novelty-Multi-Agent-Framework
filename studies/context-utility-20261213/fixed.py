from run import setup, ctx, json, concurrent, request
from novelty_agent_framework.core.extractor_harness import ExtractorHarness
from types import SimpleNamespace

def build(i, g):
    p = setup(i, g[-1])
    c = ctx(p)
    src = [x['source_location'] for x in c['metadata'] + c['reads']]
    obj = SimpleNamespace(points=[x['point_id'] for x in c['points']], _sources=lambda: src)
    schema = ExtractorHarness._response_schema(obj, 'review', c)
    assert schema == p['response_format']['json_schema']['schema']
    if g.startswith('fixed'):
        c['reader_options'] = []
        schema = ExtractorHarness._response_schema(obj, 'review', c)
        for k, v in schema.pop('anyOf')[0]['properties'].items():
            schema['properties'][k].update(v)
        u = p['messages'][-1]['content']
        p['messages'][-1]['content'] = u[:u.index('{')] + json.dumps(c, ensure_ascii=False) + u[u.rindex('}') + 1:]
    p['response_format']['json_schema']['schema'] = schema
    return p

def fixed(m):
    for i, case, order in [(0, 'activity', 'ACBD' if m == '4B' else 'DBCA'), (1, 'land', 'DBCA' if m == '4B' else 'ACBD')]:
        for g in ['nativeA'] + ['fixed' + k for k in order]:
            request(m, case, g, build(i, g))
if __name__ == '__main__':
    import sys
    if sys.argv[1:] != ['--live-local']:
        raise SystemExit('Use --live-local for local inference; no automatic paid fallback.')
    for i in range(2):
        build(i, 'fixedA')
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        list(pool.map(fixed, ['4B', '9B']))
