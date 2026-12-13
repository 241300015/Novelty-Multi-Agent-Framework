"""Paired production harness smoke test. Launch with the source fix on PYTHONPATH."""
import concurrent.futures
import sys
import trial
from novelty_agent_framework.core.extractor_harness import ExtractorHarness
from novelty_agent_framework.schemas.domain import PaperReadingReference


def main():
    if sys.argv[1:] != ["--live-local"] or not hasattr(ExtractorHarness, "_source_handles"):
        raise SystemExit("Requires --live-local and fix/extractor-source-refs")
    base = trial.OUT
    trial.OUT = base / "short"
    def run(model):
        if trial.api(trial.PORTS[model], "/v1/models")["data"][0]["id"] != "DEV-" + model:
            raise ValueError("wrong model")
        for name in trial.PAPERS:
            ref = PaperReadingReference.model_validate_json((base/name/"ref.json").read_text())
            paper, _ = trial.PaperReader(ref).load()
            trial.trial(model, name, "PE0", paper, ref)

    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        list(pool.map(run, trial.PORTS))


if __name__ == "__main__":
    main()
