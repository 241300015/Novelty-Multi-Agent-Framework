from fixed import build, setup, concurrent, request

def native(m):
    for i, case, order in [(0, 'activity', 'BDC' if m == '4B' else 'CDB'), (1, 'land', 'CDB' if m == '4B' else 'BDC')]:
        for k in order:
            g = 'native' + k
            p = build(i, g)
            assert p == setup(i, k)
            request(m, case, g, p)
if __name__ == '__main__':
    import sys
    if sys.argv[1:] != ['--live-local']:
        raise SystemExit('Use --live-local for local inference; no automatic paid fallback.')
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        list(pool.map(native, ['4B', '9B']))
