"""Offline integrity check: reconstruct each request without dispatching it."""
from pathlib import Path
from hashlib import sha256
import json
from fixed import build
from run import T, setup
from generate import make
import focused

captured = {}
def collect(model, case, group, payload):
    captured[(model, case)] = payload

focused.request = collect
for model in ('4B', '9B'):
    focused.focused(model)
checked = 0
for file in sorted(T.glob('?B/*/*.json')):
    item = json.loads(file.read_text())
    model, case, group = item['model'], item['case'], item['group']
    index = ['activity', 'land'].index(case)
    if group in ('E','F'):
        payload = make(index, group)
    elif group == 'G':
        payload = captured[(model, case)]
    elif group.startswith(('native','fixed')):
        payload = build(index, group)
    else:
        payload = setup(index, group)
    payload['model'] = 'DEV-' + model
    blob = json.dumps(payload, ensure_ascii=False).encode()
    assert sha256(blob).hexdigest() == item['sha256'], (model,case,group)
    checked += 1
print('Byte-identical request bodies reconstructed:', checked)
