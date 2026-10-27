import asyncio
import json
import sys
import time
from dataclasses import asdict
from pathlib import Path

ROOT = Path('/home/lya3106643285/projects/Novelty-Multi-Agent-Framework')
OUT = ROOT / 'outputs/branch-integration-20261027'
BASE = ROOT / 'outputs/reviewer-contract-full-rerun-20261026-152710/runs/0001'

def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2, default=str))

def doi():
    from novelty_agent_framework.tools.database_search.providers.doi_org import DoiOrgLookupTool
    from novelty_agent_framework.tools.database_search.providers.crossref import CrossrefMetadataTool
    from novelty_agent_framework.tools.database_search.providers.datacite import DataCiteMetadataTool
    rows = []
    for cls, positive in [(DoiOrgLookupTool, '10.1038/nature14539'), (CrossrefMetadataTool, '10.1038/nature14539'), (DataCiteMetadataTool, '10.14454/3w3z-sa82')]:
        tool = cls(ip_family='ipv4', timeout=20)
        for value in [positive, '10.99999/novelty-nonexistent-20261027']:
            start = time.monotonic()
            try:
                result = asdict(tool.lookup(value))
            except Exception as exc:
                result = {'error_type':type(exc).__name__, 'error':str(exc)}
            rows.append({'provider':cls.__name__, 'doi':value, 'elapsed':time.monotonic()-start, 'result':result})
            save('doi-live.json', rows)
            print(cls.__name__, value, result.get('status', result.get('error_type')), flush=True)
        tool.close()

async def researcher():
    from backend.env import ModelCallOptions, PromptLibrary
    from dotenv import load_dotenv
    load_dotenv(ROOT / 'backend/.env')
    from novelty_agent_framework.config import load_application_config, build_model_registry
    from novelty_agent_framework.core.research_card_harness import ResearchCardHarness
    from novelty_agent_framework.persistence import ReferenceStore
    from novelty_agent_framework.schemas import ReferenceReadResult
    from novelty_agent_framework.tools import EvidenceCardBuilder
    from scripts.run_single_research_task import build_request
    config = load_application_config(environ={})
    client = build_model_registry(config).client_for('local-qwen2.5-7b')
    builder = EvidenceCardBuilder(ReferenceStore(BASE))
    prompts = PromptLibrary(Path.cwd() / 'backend/src/novelty_agent_framework/prompts')
    harness = ResearchCardHarness(client, builder, system_prompt=prompts.render('research/card_selection').system,
        options=ModelCallOptions(temperature=0.2, max_tokens=4096, timeout_seconds=180))
    runtime = next((BASE/'MF2033k6lC/runtime').iterdir())
    reads_by_point = {}
    for path in sorted((runtime/'tools').glob('*_reader.json')):
        data = json.loads(path.read_text())
        payload = (data.get('raw_result') or {}).get('payload', {})
        if not payload.get('read_result') or not payload.get('read_receipts'):
            continue
        point = payload['read_receipts'][0]['caller']['point_id']
        reads_by_point.setdefault(point, []).append(ReferenceReadResult.model_validate(payload['read_result']))
    results = []
    for point, reads in sorted(reads_by_point.items()):
        request = build_request(BASE, 'MF2033k6lC', run_id='source-binding-local-replay-20261027', point_id=point, task_id='T-1')
        start = time.monotonic()
        result = await harness.run(request, reads)
        row = {'point':point, 'read_count':len(reads), 'steps':result.steps, 'elapsed':time.monotonic()-start,
            'cards':[c.model_dump(mode='json') for c in result.built.evidence_cards],
            'evidence':[e.model_dump(mode='json') for e in result.built.evidence],
            'failures':[f.model_dump(mode='json') for f in result.failures], 'audit':result.audit,
            'warnings':result.built.warnings}
        row['all_quotes_exact'] = all(any(e.work_id==r.work_id and e.quote in r.text for r in reads) for e in result.built.evidence)
        results.append(row)
        save('researcher-live.json', results)
        print(point, 'cards',len(row['cards']), 'failures',len(row['failures']), 'exact',row['all_quotes_exact'], flush=True)

if sys.argv[1] == 'doi':
    doi()
else:
    asyncio.run(researcher())
