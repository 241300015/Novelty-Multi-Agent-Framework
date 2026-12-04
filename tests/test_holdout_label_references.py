"""The pre-study evidence denominator must be traceable to the exact frozen edition."""
import json
from pathlib import Path
import runpy

import pytest

checks = runpy.run_path(str(Path(__file__).resolve().parents[1] / "docs/agent-refactor/verify_holdout_labels.py"))


def test_span_version_time_and_target_identity(tmp_path):
    key, text = "2101.12345v1", "a多字节b"
    row = dict(id=key, abstract=text, abstract_sha256=checks["fingerprint"](text),
               url="https://arxiv.org/abs/" + key,
               published="2021-01-01T00:00:00Z", updated="2021-01-01T00:00:00Z")
    path = tmp_path / "records"
    path.write_text(json.dumps(row))
    records = checks["catalog"](path)
    loc = checks["reference"](row, 1, 4)
    assert loc.endswith(checks["fingerprint"]("多字节"))
    target = dict(paper_id="T", metadata={"publication_year": "2022"})
    same = dict(paper_id="T", identifiers={"arxiv": []})
    feature = {"locator": loc}
    labels = {"points": {"P1": {"features": {"F1": feature}}, "P2": {"features": {}}}}

    def verify():
        for name, data in (("paper-input", target), ("same-source", same), ("labels", labels)):
            (tmp_path / (name + ".json")).write_text(json.dumps(data))
        return checks["verify"](tmp_path, records)

    assert verify()["features"] == {"P1": 1, "P2": 0}
    for bad in (loc.replace("1:4", "1:3"), loc.replace("1:4", "1:9"), loc.replace("v1", "v2")):
        feature["locator"] = bad
        with pytest.raises(ValueError):
            verify()
    feature["locator"] = loc
    same["identifiers"]["arxiv"].append("2101.12345")
    with pytest.raises(ValueError, match="same work"):
        verify()
    same["identifiers"]["arxiv"].clear()
    records[key]["url"] += "0"
    with pytest.raises(ValueError, match="edition URL"):
        verify()
    records[key]["url"] = row["url"]
    records[key]["updated"] = "2022-01-01T00:00:00Z"
    with pytest.raises(ValueError, match="earlier"):
        verify()
    path.write_text(json.dumps(row) + "\n" + json.dumps(row))
    with pytest.raises(ValueError, match="duplicate"):
        checks["catalog"](path)
    path.write_text(json.dumps(dict(row, abstract=text + "x")))
    with pytest.raises(ValueError, match="changed"):
        checks["catalog"](path)
    with pytest.raises(ValueError, match="duplicate"):
        checks["parse"]('{"P1":1,"P1":2}')
