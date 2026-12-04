"""Synthetic registration tests. No production papers, network or model clients."""
from hashlib import sha256
import json
from pathlib import Path
import shutil

import pytest

from novelty_agent_framework.experiments import holdout_study as h


@pytest.fixture
def files(tmp_path, monkeypatch):
    def put(name, content):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else h.encoded(content))

    for i, key in enumerate(h.PAPERS):
        pdf = f"%PDF-SYNTHETIC-{i}".encode()
        sha = sha256(pdf).hexdigest()
        put(f"{key}/paper.pdf", pdf)
        put(f"{key}/source.json", {"sha256": sha, "bytes": len(pdf)})
        put(f"{key}/paper-input.json", {"paper_id": "paper-" + sha[:24], "title": key,
                                        "full_text": "Fabricated example"})
        put(f"{key}/pages.json", [])
        put(f"{key}/same-source.json", {"paper_id": "paper-" + sha[:24]})
        put(f"{key}/eligibility.json", {"paper_id": "paper-" + sha[:24], "pdf_sha256": sha,
                                       "input_sha256": sha256((tmp_path / key / "paper-input.json").read_bytes()).hexdigest(),
                                       "decision": "include", "license": "synthetic", "history": "test",
                                       "basis": "fixture", "reviewer": "test"})
        put(f"{key}/selection.json", {"paper_id": "paper-" + sha[:24], "pdf_sha256": sha,
                                     "source_info_sha256": sha256((tmp_path / key / "source.json").read_bytes()).hexdigest(),
                                     "same_source_sha256": sha256((tmp_path / key / "same-source.json").read_bytes()).hexdigest(),
                                     "pages_sha256": sha256(h.encoded([])).hexdigest(),
                                     "input_sha256": sha256((tmp_path / key / "paper-input.json").read_bytes()).hexdigest()})
        put(f"{key}/labels.json", {
            "strata": dict.fromkeys(("domain", "length", "density", "availability"), "synthetic"),
            "points": {"P": {"description": "mechanism", "locator": "p1",
                             "features": {"F": {"description": "filter", "locator": "source text"}}}},
        })
    put("protocol.md", b"synthetic registration")
    put("material.json", {})
    put("runner.py", b"# synthetic")
    put(h.PACKAGE / "experiments/holdout_study_close.py", b"# synthetic")
    put("scripts/holdout_study_close.py", b"# synthetic")
    monkeypatch.setattr(h, "execution_assets", lambda root: [h.Pin.bind(root, Path("runner.py"))])
    monkeypatch.setattr(h, "verify_material", lambda root, pin, papers: pin.read(root))
    return tmp_path


def register(root):
    path = root / "registered/registration.json"
    sha = h.freeze(path, protocol=Path("protocol.md"), intake=Path("."), material=Path("material.json"), root=root)
    return path, sha


def test_registered_plan_and_budget_are_bound(files):
    path, sha = register(files)
    reg = h.read_registration(path, expected_sha256=sha, root=files)
    assert reg.study.min_holdout_papers is None and reg.study.approved_micros == 18_087_149
    assert len(reg.schedule) == 16
    for i in range(0, 16, 2):
        a, b = reg.schedule[i:i + 2]
        assert a["phase"] == b["phase"] == ("offline" if i < 8 else "live")
        assert a["paper"] == b["paper"] and {a["arm"], b["arm"]} == set(h.ARMS)
        assert a["arm"] == ("legacy" if i % 4 else "standard")
    assert reg.study.papers["timesaf"].targets == {"P": ["F"], "__extra__": []}
    assert reg.study_sha256 == h.digest(reg.study)
    with pytest.raises(FileExistsError):
        register(files)
    with pytest.raises(ValueError, match="digest"):
        h.read_registration(path, expected_sha256="0" * 64, root=files)
    clone = files / "copy"
    shutil.copytree(path.parent, clone)
    with pytest.raises(ValueError, match="ledger"):
        h.read_registration(clone / path.name, expected_sha256=sha, root=files)


@pytest.mark.parametrize("name", ["runner.py", "protocol.md", "material.json", "timesaf/labels.json",
                                  "timesaf/paper-input.json", "timesaf/paper.pdf", "registered/legacy.json",
                                  "registered/study.json", "registered/schedule.json"])
def test_input_or_dispatch_drift_refused(files, name):
    path, sha = register(files)
    with (files / name).open("ab") as stream:
        stream.write(b" ")
    with pytest.raises(ValueError):
        h.read_registration(path, expected_sha256=sha, root=files)


def test_replaced_ledger_and_publication_mismatch(files):
    path, sha = register(files)
    replacement = files / "different.sqlite"
    h.initialize(replacement)
    replacement.replace(path.parent / "budget.sqlite")
    with pytest.raises(ValueError, match="ledger"):
        h.read_registration(path, expected_sha256=sha, root=files)


def test_misaligned_paper_identity_fails_before_registration(files):
    path = files / "timesaf/paper-input.json"
    data = json.loads(path.read_bytes())
    path.write_bytes(h.encoded({**data, "paper_id": "wrong"}))
    with pytest.raises(ValueError, match="eligibility"):
        register(files)
    assert not (files / "registered/registration.json").exists()


def test_prior_exposure_is_pinned_but_never_scheduled_or_scored(files):
    decision = files / "anchored/eligibility.json"
    entry = json.loads(decision.read_bytes())
    entry.update(decision="exclude", basis="prior development exposure")
    decision.write_bytes(h.encoded(entry))
    path, sha = register(files)
    reg = h.read_registration(path, expected_sha256=sha, root=files)
    assert set(reg.papers) == set(h.PAPERS)
    paper = reg.study.papers["anchored"]
    assert paper.split == "excluded" and not paper.targets and paper.exclusion == entry["basis"]
    assert len(reg.schedule) == 12 and all(c["paper"] != "anchored" for c in reg.schedule)
    decision.write_bytes(h.encoded({**entry, "decision": "include"}))
    with pytest.raises(ValueError, match="digest"):
        h.read_registration(path, expected_sha256=sha, root=files)
