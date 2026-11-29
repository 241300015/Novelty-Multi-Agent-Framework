"""Run the existing downstream experiment with this run's provider override."""
import asyncio
from pathlib import Path
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT/'backend/src'), str(ROOT/'scripts')]
import run_reviewer_runtime_downstream as experiment

original_load = experiment.load_application_config

def configured(*args, **kwargs):
    overrides = kwargs.setdefault('overrides', {})
    overrides.setdefault('researcher', {}).setdefault('tools', {}).setdefault(
        'database_search', {}).setdefault('providers', {})['springer'] = {'enabled': False}
    return original_load(*args, **kwargs)


if __name__ == '__main__':
    destination = ROOT/'outputs/reviewer-downstream-validation-20261116/downstream-live'
    with patch.object(experiment, 'load_application_config', configured):
        workflow, state = experiment.prepare(destination)
    asyncio.run(experiment.run(destination, workflow, state))
