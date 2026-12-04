import hashlib
import json

import pymupdf
import pytest

from scripts.screen_paper_samples import screen


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


def fixture(root):
    directory = root / "examples/paper-samples"
    directory.mkdir(parents=True)
    with pymupdf.open() as doc:
        page = doc.new_page()
        page.insert_text((35, 50), "Synthetic Title\n[3] private-body-marker 2001\n5. REFERENCES\n"
                                  "[1] 2020\n[2] 2021\n[2] 2021\n[4] undated")
        doc.new_page()
        raw = doc.tobytes()
    rows = []
    for name in ("first.pdf", "copy.pdf"):
        (directory / name).write_bytes(raw)
        rows.append(dict(file=name, sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw), pages=2))
    write(root / "docs/agent-refactor/evaluation-samples.json", rows)
    return raw


def test_measurements_preserve_duplicates_and_keep_text_local(tmp_path):
    raw = fixture(tmp_path)
    archive = tmp_path / "docs/experiments"
    for alias in ("A", "B"):
        write(archive / alias / "paper.json", dict(title="Synthetic Title", paper_id=alias))
        write(archive / alias / "report.json", dict(paper_id=alias))
    (archive / "alias.pdf").write_bytes(raw)
    result = screen(tmp_path)
    assert result["distinct_files"] == result["distinct_texts"] == 1
    assert len(result["rows"]) == 2
    row = result["rows"][0]
    assert row["no_text"] == row["uniform"] == [2]
    assert row["heading"] == 1 and row["numbered_through"] == 2
    assert (row["year_lines"], row["window_lines"]) == (3, 4)
    assert row["title_inputs"] == row["matched_reports"] == 2
    assert row["historical_copies"] == 1
    assert "private-body-marker" not in json.dumps(result)


@pytest.mark.parametrize("change", ["extra", "bytes", "pages"])
def test_inventory_changes_require_review(tmp_path, change):
    raw = fixture(tmp_path)
    directory = tmp_path / "examples/paper-samples"
    if change == "pages":
        path = tmp_path / "docs/agent-refactor/evaluation-samples.json"
        rows = json.loads(path.read_text())
        rows[0]["pages"] += 1
        write(path, rows)
    else:
        (directory / ("extra.pdf" if change == "extra" else "first.pdf")).write_bytes(raw + b" ")
    with pytest.raises(ValueError):
        screen(tmp_path)
