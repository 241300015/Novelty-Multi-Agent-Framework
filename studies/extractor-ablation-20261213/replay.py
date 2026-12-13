"""Replay recorded HTTP responses offline and check the exact request order and outputs."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import trial
from novelty_agent_framework.schemas.domain import PaperReadingReference
from novelty_agent_framework.core.extractor_harness import ExtractorHarness


def replay(path, scratch, ref):
    expected = json.loads((path / "result.json").read_text())
    with_calls = iter(sorted(path.glob("call-*.json")))
    messages = []
    calls = 0

    def api(port, url, payload):
        nonlocal calls
        assert port == trial.PORTS[expected["model"]]
        if url == "/apply-template":
            messages.append(payload["messages"])
            return {"prompt": "offline"}
        if url == "/tokenize":
            return {"tokens": []}
        assert url == "/v1/chat/completions"
        record = json.loads(next(with_calls).read_text())
        assert payload["messages"] == messages.pop()
        # Key order matters for the local grammar backend.
        assert json.dumps(payload) == json.dumps(record["request"]), path
        calls += 1
        return record["result"]

    trial.api = api
    paper, _ = trial.PaperReader(ref).load()
    trial.trial(expected["model"], expected["paper"], expected["group"], paper, ref)
    result = scratch / expected["model"] / expected["paper"] / expected["group"] / "result.json"
    actual = json.loads(result.read_text())
    assert next(with_calls, None) is None and calls == expected["calls"], path
    for row in (actual, expected):
        row.pop("seconds")
    assert expected == actual, path
    return calls


def main():
    base = trial.OUT
    short = hasattr(ExtractorHarness, "_source_handles")
    source = base / "short" if short else base
    count = 0
    with TemporaryDirectory() as scratch:
        trial.OUT = Path(scratch)
        for model in trial.PORTS:
            for name in trial.PAPERS:
                ref = PaperReadingReference.model_validate_json((base / name / "ref.json").read_text())
                for group in (["PE0"] if short else ["PE0", "PE1", "PE2", "PE3", "PE4", "LONG"]):
                    count += replay(source / model / name / group, trial.OUT, ref)
    print("Verified requests", count)


if __name__ == "__main__":
    main()
