from pathlib import Path
import json
R = Path('outputs/main-pair-20261213')
sets = [R / 'retry/4b/0002', R / '9b/0001', R / '9b/0002', R / '4b/0002']

def calls(d):
    return [json.loads(x.read_text()) for x in sorted(d.glob('*/runtime/*/llm_calls/*.json'))]

def ctx(p):
    s = p['messages'][-1]['content']
    return json.loads(s[s.index('{'):s.rindex('}') + 1])
