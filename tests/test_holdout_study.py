"""Synthetic registration tests. No production papers, network or model clients."""
from contextlib import closing
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sqlite3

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


def _bill(path, key, state="settled"):
    amount = 5000 if state == "settled" else None
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""INSERT INTO calls(call_id,run_id,wire_sha256,started,max_output,reserved,state,
                                       usd_30m_nano,usd_12h_nano) VALUES (?,?,?,?,?,?,?,?,?)""",
                   (key, key, "1" * 64, "synthetic", 100, 9000, state, amount, amount))


def _slot(path, cell):
    return path.parent / "runs" / cell["phase"] / cell["paper"] / cell["arm"]


@pytest.fixture
def prior(files):
    from scripts.run_holdout_arm import identity

    args = dict(protocol=Path("protocol.md"), intake=Path("."), material=Path("material.json"), root=files)
    path = files / h.ORIGINAL
    sha = h.freeze(path, **args)
    old = h.read_registration(path, expected_sha256=sha, root=files)
    ledger = files / old.ledger_path
    for i, status in enumerate(("failed", "completed"), 1):
        launch = identity(old, sha, i)
        key = launch["budget_run_id"]
        _bill(ledger, key, "unknown" if i == 1 else "settled")
        run = _slot(path, launch)
        run.mkdir(parents=True)
        launch.update(started_at=datetime.now(timezone.utc).isoformat(), hide_input_paths=True)
        h.save(run / "launch.json", launch)
        h.save(run / "receipt.json", {**launch, "finished_at": datetime.now(timezone.utc).isoformat(),
                                     "status": status, "retrieval_sha256": None,
                                     "budget": h.summary(ledger, run_id=key)})
    (files / "runner.py").write_text("# revised synthetic limits")
    (files / "reason.md").write_text("Synthetic limits changed. Keep the first pair separately.")
    return old, dict(args, output=files / h.REVISED, revises=path, previous_sha256=sha,
                     amendment=Path("reason.md"))


def test_revision_preserves_history_and_uses_only_one_ledger(files, prior, monkeypatch):
    from novelty_agent_framework.experiments.holdout_study_close import collect
    from scripts import holdout_study as cli
    from scripts.run_holdout_arm import identity

    old, args = prior
    original, output = args["revises"], args["output"]
    balance = h.summary(files / old.ledger_path)
    before = {p: p.read_bytes() for p in original.parent.rglob("*") if p.is_file()}
    monkeypatch.setattr(h, "initialize", lambda path: pytest.fail("must not open a fresh budget"))
    monkeypatch.setattr(cli, "ROOT", files)
    cli.main(["freeze", "--output", str(output), "--protocol", "protocol.md", "--intake", ".",
              "--material", "material.json", "--revises", str(original),
              "--previous-sha256", args["previous_sha256"], "--amendment", "reason.md"])
    anchor = sha256(output.read_bytes()).hexdigest()
    reg = h.read_registration(output, expected_sha256=anchor, root=files)
    assert (reg.ledger_path, reg.ledger_id, reg.schedule, reg.papers) == (
        old.ledger_path, old.ledger_id, old.schedule, old.papers)
    assert reg.study_sha256 != old.study_sha256 and reg.assets != old.assets
    assert reg.revision.previous == h.Pin.bind(files, original)
    assert reg.revision.amendment == h.Pin.bind(files, Path("reason.md"))
    assert len(reg.revision.prior_runs) == 2 and reg.revision.opening_budget == balance
    assert balance["held_usd"] == "0.000009000" and balance["charged_usd"] == "0.000005000"
    assert all(p.read_bytes() == raw for p, raw in before.items())
    assert not (output.parent / "budget.sqlite").exists() and not (output.parent / "runs").exists()
    _, observations = collect(output, anchor, root=files)
    assert observations["balance"] == balance and observations["unstarted"] == old.schedule
    assert not observations["rows"] and not observations["pending"]
    with pytest.raises(ValueError, match="retired"):
        h.read_registration(original, expected_sha256=args["previous_sha256"], root=files)
    with pytest.raises(FileExistsError):
        h.freeze(**args)
    key = identity(reg, anchor, 1)["budget_run_id"]
    _bill(files / old.ledger_path, key)
    assert h.summary(files / old.ledger_path)["available_usd"] != balance["available_usd"]
    assert h.read_registration(output, expected_sha256=anchor, root=files) == reg
    # Even moving this synthetic revision inside its fixture cannot restart a spent study.
    assert output.parent.resolve().is_relative_to(files.resolve())
    output.parent.rename(files / "moved")
    with pytest.raises(ValueError, match="opening balance"):
        h.freeze(**args)
    assert not output.parent.exists()


@pytest.mark.parametrize("problem", [
    "digest", "copy", "alternate", "partial_args", "blank", "fresh", "sample", "material", "protocol",
    "ledger", "unfinished", "pending_file", "pending_call", "orphan", "gap", "wrong_key", "audit", "status",
])
def test_refuse_invalid_revision_before_creating_directory(files, prior, problem):
    old, args = prior
    first = _slot(args["revises"], old.schedule[0])
    receipt = first / "receipt.json"
    if problem == "digest":
        args["previous_sha256"] = "0" * 64
    elif problem == "copy":
        shutil.copytree(args["revises"].parent, files / "copy")
        args["revises"] = files / "copy/registration.json"
    elif problem == "alternate":
        args["output"] = files / "elsewhere/registration.json"
    elif problem == "partial_args":
        del args["amendment"]
    elif problem == "blank":
        (files / "reason.md").write_text(" ")
    elif problem == "fresh":
        for name in ("revises", "previous_sha256", "amendment"):
            del args[name]
    elif problem in ("sample", "material", "protocol"):
        name = {"sample": "lohrec/labels.json", "material": "material.json", "protocol": "protocol.md"}[problem]
        with (files / name).open("ab") as f:
            f.write(b" ")
    elif problem == "ledger":
        (files / old.ledger_path).unlink()
        h.initialize(files / old.ledger_path)
    elif problem == "unfinished":
        receipt.unlink()
    elif problem == "pending_file":
        (first / "pending.json").write_text("{}")
    elif problem == "pending_call":
        _bill(files / old.ledger_path, "pending", "pending")
    elif problem == "orphan":
        _bill(files / old.ledger_path, "stray", "not_dispatched")
    elif problem == "gap":
        _slot(args["revises"], old.schedule[3]).mkdir(parents=True)
    elif problem == "audit":
        (first / "retrieval.jsonl").write_text("{}")
    else:
        data = json.loads(receipt.read_bytes())
        data["budget_run_id" if problem == "wrong_key" else "status"] = "pending"
        receipt.write_bytes(h.encoded(data))
    with pytest.raises(ValueError):
        h.freeze(**args)
    assert not args["output"].parent.exists()


@pytest.mark.parametrize("problem", ["receipt", "ledger", "reason", "original", "new_source", "new_old_slot"])
def test_revision_rechecks_old_records_and_new_code(files, prior, problem):
    old, args = prior
    sha = h.freeze(**args)
    if problem == "ledger":
        with closing(sqlite3.connect(files / old.ledger_path)) as db, db:
            db.execute("UPDATE calls SET wire_sha256=?", ("2" * 64,))
    elif problem == "new_old_slot":
        _slot(args["revises"], old.schedule[2]).mkdir(parents=True)
    else:
        path = {"receipt": _slot(args["revises"], old.schedule[0]) / "receipt.json",
                "reason": files / "reason.md", "original": args["revises"], "new_source": files / "runner.py"}[problem]
        with path.open("ab") as f:
            f.write(b" ")
    with pytest.raises(ValueError):
        h.read_registration(args["output"], expected_sha256=sha, root=files)
