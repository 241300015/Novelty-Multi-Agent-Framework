"""Print compact, read-only progress for this experiment's full run."""
from pathlib import Path
from collections import Counter
import json
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[3]
base=sorted((ROOT/'outputs/reviewer-downstream-validation-20261116/full-runs').glob('[0-9]*'))[-1]

def read(path):
    try: return json.loads(path.read_text())
    except (OSError, ValueError): return {}
meta=read(base/'run.json')
info={'utc':datetime.now(timezone.utc).isoformat(),'status':meta.get('status')}
for rt in base.glob('*/runtime/*'):
    stages=[read(p) for p in sorted(rt.glob('stages/*/meta.json'))]
    calls=[read(p) for p in sorted(rt.glob('llm_calls/*.json'))]
    info.update(calls=len(calls),call_statuses=dict(Counter(c.get('status') for c in calls)),
        call_stages=dict(Counter(c.get('stage_name') for c in calls)),
        active_stages=[s.get('stage_name') for s in stages if s.get('status')=='RUNNING'],
        latest_stages=[{'stage':s.get('stage_name'),'status':s.get('status')} for s in stages[-4:]])
print(json.dumps(info,ensure_ascii=False))
