"""Run offline reproductions and record the exact imported source checkout."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

TARGET = Path('/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher')
OUT = Path(__file__).resolve().parent
args = [
    '-c', str(TARGET / 'pyproject.toml'), '-q', '-p', 'no:cacheprovider',
    '--confcutdir=' + str(OUT), '--basetemp=/tmp/researcher-independent-correctness-junit',
    '--junitxml=' + str(OUT / 'independent-correctness.junit.xml'),
    str(OUT / 'test_independent_correctness.py'),
]
os.chdir(TARGET)
exit_code = pytest.main(args)
sources = {}
for name, module in sorted(sys.modules.items()):
    if (name.startswith('novelty_agent_framework') or name.startswith('backend.env')
            or name in {'test_research_card_harness', 'test_evidence_card_builder',
                        'test_research_reading_policy', 'conftest'}):
        filename = getattr(module, '__file__', None)
        if filename:
            path = Path(filename).resolve()
            assert path.is_relative_to(TARGET), (name, str(path))
            sources[name] = {'path': str(path), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
record = {
    'target': str(TARGET), 'head': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=TARGET, text=True).strip(),
    'executable': sys.executable, 'python_version': sys.version, 'cwd': str(Path.cwd()),
    'PYTHONPATH': os.environ.get('PYTHONPATH'), 'PYTHONDONTWRITEBYTECODE': os.environ.get('PYTHONDONTWRITEBYTECODE'),
    'pytest_args': args, 'exit_code': int(exit_code), 'imports': sources,
    'external_model_calls': 0, 'note': 'Only local stub Model/MenuModel clients are used by all three tests.',
}
(OUT / 'independent-correctness.imports.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
raise SystemExit(exit_code)
