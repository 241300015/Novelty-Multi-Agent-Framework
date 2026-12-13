from generate import make, ctx, json, request, concurrent

def focused(m):
    for i, case in enumerate(['activity', 'land']):
        p = make(i, 'E')
        c = ctx(p)
        chosen = ([2, 5, 6], [3, 10, 12])[i]
        c['reads'] = [r for n, r in enumerate(c['reads'], 1) if n in chosen]
        c['unread_segments'] = [s['segment_id'] for n, s in enumerate(c['content_list'], 1) if n not in chosen]
        p['response_format']['json_schema']['schema']['properties']['points']['items']['properties']['source_locations']['items']['enum'] = sorted({r['source_location'] for r in c['metadata'] + c['reads']})
        u = p['messages'][1]['content']
        p['messages'][1]['content'] = u[:u.index('{')] + json.dumps(c, ensure_ascii=False) + u[u.rindex('}') + 1:]
        request(m, case, 'G', p)
if __name__ == '__main__':
    import sys
    if sys.argv[1:] != ['--live-local']:
        raise SystemExit('Use --live-local for local inference; no automatic paid fallback.')
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        list(pool.map(focused, ['4B', '9B']))
