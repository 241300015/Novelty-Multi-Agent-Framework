"""Audit the exact committed PDF corpus without any model or Provider calls."""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

import pymupdf
from novelty_agent_framework.processing import DefaultPaperProcessor


SAMPLES = (
    ("01-Land-Use.pdf", "土地利用"),
    ("02-Activity-Recognition.pdf", "活动识别"),
    ("03-Intrusion-Detection.pdf", "入侵检测"),
    ("04-LightGCN.pdf", "推荐系统 / 图学习"),
    ("05-N-BEATS.pdf", "时间序列预测"),
    ("06-MobileNetV2.pdf", "计算机视觉"),
    ("07-Attention-UNet.pdf", "医学图像 / 图像分割"),
    ("08-Fake-News-Detection.pdf", "虚假新闻检测"),
    ("12-DDP-GCN.pdf", "图神经网络 / 分布式计算"),
    ("13-Keyword-Spotting.pdf", "语音 / 关键词识别"),
    ("14-TabNet.pdf", "表格深度学习"),
    ("15-Music-Transformer.pdf", "音乐生成 / Transformer"),
    ("2024.emnlp-main.456.pdf", "NLP / EMNLP"),
    ("jsjyyyj.2022.02.0052.v2.pdf", "中文期刊论文"),
    ("sichuan-basin-cropland-remote-sensing.pdf", "中文应用研究 / 遥感"),
    ("MF2033k6lC.pdf", "动态图神经网络"),
    ("MG19333vrw.pdf", "音乐生成与 Transformer"),
)

P2_SAMPLES = {"S06", "S13", "S15", "S16", "S17"}
SAMPLE_DIRECTORY = Path("examples/paper-samples")
MIN_CHARS_PER_PAGE = 200


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(("git", "-C", str(repo), *args), text=True).strip()


def inspect_corpus(repo: Path, revision: str) -> dict:
    commit = git(repo, "rev-parse", "--verify", revision)
    tracked = {
        Path(name).name for name in git(repo, "ls-tree", "-r", "--name-only", commit, str(SAMPLE_DIRECTORY)).splitlines()
        if name.endswith(".pdf")
    }
    expected = {name for name, _ in SAMPLES}
    if tracked != expected:
        raise ValueError(f"Tracked PDF mismatch: missing={expected - tracked}, extra={tracked - expected}")

    processor = DefaultPaperProcessor(parser="text_layer", min_chars_per_page=MIN_CHARS_PER_PAGE)
    samples = []
    with tempfile.TemporaryDirectory() as tmp:
        for number, (filename, topic) in enumerate(SAMPLES, start=1):
            sample_id = f"S{number:02d}"
            relative = SAMPLE_DIRECTORY / filename
            original = repo / relative
            blob = git(repo, "rev-parse", f"{commit}:{relative.as_posix()}")
            if git(repo, "hash-object", str(original)) != blob:
                raise ValueError(f"File differs from Git blob {blob}: {relative}")
            content = original.read_bytes()
            copied = Path(tmp) / sample_id / "input" / "paper.pdf"
            copied.parent.mkdir(parents=True)
            copied.write_bytes(content)

            with pymupdf.open(copied) as pdf:
                is_pdf, needs_pass, is_repaired, page_count = (
                    pdf.is_pdf, pdf.needs_pass, pdf.is_repaired, pdf.page_count
                )
                chars = [len(page.get_text("text").strip()) for page in pdf]
            document = processor.process(copied, paper_id=sample_id)
            paper = processor.to_paper_input(document)
            status = "passed" if (
                is_pdf and not needs_pass and not is_repaired and page_count > 0
                and len(document.pages) == page_count and bool(paper.full_text.strip())
                and document.source == "text_layer"
            ) else "failed"

            samples.append({
                "sample_id": sample_id,
                "file": relative.as_posix(),
                "topic_evaluator_only": topic,
                "bytes": len(content),
                "sha256": hashlib.sha256(content).hexdigest(),
                "git_blob": blob,
                "is_pdf": is_pdf,
                "needs_password": bool(needs_pass),
                "pdf_repaired_by_parser": bool(is_repaired),
                "pages": page_count,
                "language": paper.metadata["language"],
                "p1_planned_runs": 1,
                "p2_planned_additional_runs": 2 if sample_id in P2_SAMPLES else 0,
                "p3_planned_runs": 1,
                "text_layer_preflight": {
                    "parser": "PyMuPDF",
                    "parser_version": pymupdf.VersionBind,
                    "source": document.source,
                    "status": status,
                    "pages_accepted": len(document.pages),
                    "pages_below_min_chars": sum(count < MIN_CHARS_PER_PAGE for count in chars),
                    "average_raw_page_characters": round(sum(chars) / len(chars), 1) if chars else None,
                    "full_text_characters": len(paper.full_text),
                    "abstract_characters": len(paper.abstract),
                    "english_abstract_characters": len(paper.english_abstract),
                    "subject_reference_count": len(paper.references),
                    "parse_warnings": document.parse_warnings,
                },
            })
    hashes = Counter(row["sha256"] for row in samples)
    return {
        "commit": commit,
        "sample_directory": SAMPLE_DIRECTORY.as_posix(),
        "sample_count": len(samples),
        "independent_sample_count": len(hashes),
        "duplicate_content_groups": [
            [row["sample_id"] for row in samples if row["sha256"] == digest]
            for digest, count in hashes.items()
            if count > 1
        ],
        "parse_status_counts": dict(Counter(row["text_layer_preflight"]["status"] for row in samples)),
        "language_counts": dict(Counter(row["language"] for row in samples)),
        "pages": sum(row["pages"] for row in samples),
        "source_notes": [
            "Numbered files 09–11 are absent from the source corpus.",
            "The source README records a duplicate original-A PDF already deduplicated into MF2033k6lC.pdf.",
            "The historical original-B PaperInput JSON is outside the PDF corpus and the planned matrix.",
            "Topics and source filenames are evaluator-only; parsers receive an opaque ID and a generic input/paper.pdf.",
            "Text-layer preflight exercises the formally supported fallback. Final runs must record their actual parser and source.",
        ],
        "samples": samples,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", type=Path, default=Path.cwd())
    parser.add_argument("--commit", default="HEAD")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    evidence = inspect_corpus(args.repository.resolve(), args.commit)
    args.output.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if evidence["parse_status_counts"] != {"passed": 17}:
        raise SystemExit("At least one corpus PDF failed the text-layer preflight")


if __name__ == "__main__":
    main()
