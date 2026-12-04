"""Build the four paired inputs locally from pinned publisher PDFs. No network or model calls."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import unicodedata

import pymupdf

from novelty_agent_framework.core.publication_timing import cutoff_from_paper
from novelty_agent_framework.schemas import PaperInput


ROOT = Path(__file__).resolve().parents[2] / "outputs/refactor/holdout-intake"
MDPI = "https://mdpi-res.com/d_attachment/sensors/sensors-26-02627/article_deploy/sensors-26-02627"
FIRST_SPARSEPOOL = "3efaab1ea2f7fb16335f12fff69ec4f844d344cc713c65a91a879605ebe940f5"
PAPERS = {
    "timesaf": dict(
        title="TimeSAF: Towards LLM-Guided Semantic Asynchronous Fusion for Time Series Forecasting",
        acl="2026.acl-long.1208", arxiv="2604.12648", year=2026, pages=18,
        sha256="fd88c01a8a23b7ac2e8ba4c4a31295233f2c302294857067f9d43bb3400f7f77",
    ),
    "sparsepool": dict(
        title="SparsePool: A Graph Pooling Framework via Sparse Representation for Graph Classification",
        doi="10.3390/s26092627", year=2026, pages=15,
        sha256="1c03d7160f1fde78eeb19d075917b9914dfac6bc3b7281cd0f3095ac357bec40",
    ),
    "lohrec": dict(
        title="LOHRec: Leveraging Order and Hierarchy in Generative Sequential Recommendation",
        acl="2025.findings-emnlp.977", year=2025, pages=16,
        sha256="48d2483e62beeecb25128bbbe97613bf381f2e9205725750d304bfa50c69477e",
    ),
    "anchored": dict(
        title="Anchored Cyclic Generation: A Novel Paradigm for Long-Sequence Symbolic Music Generation",
        acl="2026.findings-acl.1574", arxiv="2604.05343", year=2026, pages=14,
        sha256="acc4a16cfcfcf688c0c2eae86f808e099ed40fb23be0aab3a877df1a6eaef470",
    ),
}


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def encoded(value) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()


def same_source(spec):
    identifiers = {key: [] for key in ("doi", "arxiv", "pmid", "pmcid", "acl")}
    hashes = [spec["sha256"]]
    if acl := spec.get("acl"):
        identifiers["acl"].append(acl)
        identifiers["doi"].append("10.18653/v1/" + acl)
        urls = [f"https://aclanthology.org/{acl}.pdf", f"https://aclanthology.org/{acl}/"]
    else:
        identifiers.update(doi=[spec["doi"]], pmid=["42122349"], pmcid=["PMC13165812"])
        hashes.append(FIRST_SPARSEPOOL)
        urls = [MDPI + "-v2.pdf", MDPI + ".pdf", "https://www.mdpi.com/1424-8220/26/9/2627",
                "https://pubmed.ncbi.nlm.nih.gov/42122349/", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13165812/"]
    if arxiv := spec.get("arxiv"):
        identifiers["arxiv"].append(arxiv)
        identifiers["doi"].append("10.48550/arXiv." + arxiv)
        urls.extend([f"https://arxiv.org/abs/{arxiv}", f"https://arxiv.org/pdf/{arxiv}"])
    urls.extend("https://doi.org/" + doi for doi in identifiers["doi"])
    return dict(paper_id="paper-" + spec["sha256"][:24], title=spec["title"], aliases=[],
                identifiers=identifiers, urls=urls, pdf_sha256=hashes)


# The first pass preceded the target-draft cross-check. Keep its fingerprints.
# Before registration, that check exposed a common omission of operations and
# training constraints. Extend all four by the same rule, without run results.
FIRST_INPUT = {
    "timesaf": "1eb01f4e52518662d9198b32763f649c548df350f21dd1c707e56e5565a492b4",
    "sparsepool": "37db1fca3018d6553c8ecb1ca5ba731dbbc3e5731b477bc9fc4bd23d28c1db2e",
    "lohrec": "44aa777fc7e8ab4433dd62815780f9e52d77d52a949c4e74a5fbe0e26e3e2926",
    "anchored": "5064d7b6991dd71d3c5c474de7c976dd8775b84368cd92af851be933a2b07b43",
}


def span(page, first, last):
    return [(page, i) for i in range(first, last + 1)]


# Coordinates are (one-based PDF page, original PyMuPDF block number). Optional
# sentence numbers are inclusive and one-based. None marks a gap in the source.
DISPLAY = "[Extracted display. Symbols and their positions are uncertain. Verify in the PDF.]"
END_DISPLAY = "[End of extracted display.]"
WINDOWS = {
    "timesaf": [
        ("1", [(2, 43), (2, 44), (2, 45), (2, 46)]),
        ("4", [(4, 161)]),
        ("4.1", [(4, 163)], 1, 2),
        ("4.2", [*span(5, 2, 8), None, (5, 13), (5, 14)]),
        ("4.2", [(5, 28), (5, 29)], 1, 3),
        ("4.3", [*span(5, 31, 33), None, *span(5, 41, 43), None, *span(5, 49, 51),
                 None, (5, 60), (5, 61)]),
        ("4.3", [(5, 69), (6, 10), (6, 11), (6, 12)], 1, 2),
        ("4.4", [(6, 18)]),
        ("4.4", [(6, 20), (6, 21), DISPLAY, (6, 22), END_DISPLAY, None, (6, 34)]),
    ],
    "sparsepool": [
        ("1", [(2, 4), (3, 1)]),
        ("3", [(4, 5)]),
        ("3.2", [(5, 4)], 1, 2),
        ("3.2", [*span(5, 15, 18), (6, 1)]),
        ("3.3", [*span(6, 3, 5), None, (6, 9), None, (6, 16), (6, 17)]),
        ("3.4", [(7, 1)], 1, 5),
        ("3.4", [(7, 2), (7, 3)]),
        ("4.1.3", [(8, 11)], 2, 2),
    ],
    "lohrec": [
        ("1", [(2, 29), (3, 0)]),
        ("3", [(3, 38), (4, 0)]),
        ("3.1", [(4, 2)], 1, 2),
        ("3.1", [(4, 14)], 2, 2),
        ("3.1", [(4, 21)], 2, 4),
        ("3.1", [(4, 40)]),
        ("3.2", [*span(4, 62, 68), (5, 0), (5, 1)]),
        ("3.2", [*span(5, 6, 9), DISPLAY, *span(5, 10, 19), END_DISPLAY, (5, 20), (5, 21)]),
        ("3.2", [*span(5, 28, 31), DISPLAY, (5, 32), END_DISPLAY, (5, 33)]),
        ("4.2", [(6, 5)], 2, 2),
    ],
    "anchored": [
        ("1", [(2, 2), (2, 3), (2, 4), (2, 5)]),
        ("3", [(3, 6)]),
        ("3.1", [(3, 11), (4, 0)], 1, 9),
        ("3.1", [(4, 3)]),
        ("3.2", [(4, 5)], 3, 4),
        ("3.2", [(4, 6), (4, 7), None, *span(4, 10, 14), None, (4, 18), (4, 19)]),
        ("3.2", [*span(4, 21, 25)], 1, 7),
        ("3.3", [(5, 8), (5, 9)], 1, 2),
        ("3.3", [(5, 10), (6, 1)], 1, 3),
        ("3.3", [*span(6, 2, 4)], 1, 11),
    ],
}

# Preserve lexical hyphens at line ends. Other line-end breaks join split words.
HYPHENATED = {"high-level", "low-level", "long-sequence", "quantum-accelerated",
              "LLM-based", "teacher-forcing", "cross-entropy", "Cross-Modal", "vocabulary-agnostic",
              "cross-attention", "position-wise", "ego-networks", "equal-length", "model-predicted"}


def normalize(text):
    def join(match):
        left, right = match.groups()
        return left + ("-" if f"{left}-{right}" in HYPHENATED else "") + right

    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"([A-Za-z]+)-\s*\n\s*([A-Za-z]+)", join, text)
    return " ".join(text.split())


def excerpt(blocks, section, refs, start=None, end=None):
    omission = "[Intervening material omitted. Check the PDF.]"
    markers = {None: omission, DISPLAY: DISPLAY, END_DISPLAY: END_DISPLAY}
    raw = "\n".join(markers[ref] if ref in markers else blocks[ref]["text"] for ref in refs)
    text = normalize(raw)
    units = re.split(r"(?<=[.!?])\s+(?=[A-Z•])", text)
    if start is None:
        start, end = 1, len(units)
    if not 1 <= start <= end <= len(units):
        raise ValueError(f"invalid selection {refs}")
    selected = " ".join(units[start - 1:end])
    lo = sum(len(s) + 1 for s in units[:start - 1])
    if text[lo:lo + len(selected)] != selected:
        raise ValueError("unreproducible selection")
    reason = ("complete introductory contribution list" if section == "1" else
              "opening method overview" if "." not in section else
              "method inputs, operations, outputs or training constraints in subsection order")
    record = dict(section=section, blocks=refs, normalized_range=[lo, lo + len(selected)], reason=reason,
                  normalized_blocks_sha256=sha(text.encode()), changes=[])
    if None in refs:
        record["changes"].append(f"replace each null block with {omission}")
    if section == "1":
        selected = selected.replace(" • ", "\n• ")
        record["changes"].append("line breaks before bullets")
    if selected.endswith(":"):
        selected += " [Displayed equation omitted.]"
        record["changes"].append("displayed equation omitted after colon")
    if not selected.endswith((".", "]")) or any(ord(c) < 32 and c != "\n" for c in selected):
        raise ValueError(f"incomplete selection {refs}")
    record["text_sha256"] = sha(selected.encode())
    pages = str(refs[0][0]) if refs[0][0] == refs[-1][0] else f"{refs[0][0]}–{refs[-1][0]}"
    return f"[PDF {pages} | §{section}]\n{selected}", record


def build(key, spec):
    folder = ROOT / key
    source = (folder / "paper.pdf").read_bytes()
    receipt = (folder / "source.json").read_bytes()
    source_info = json.loads(receipt)
    identity = same_source(spec)
    if (sha(source) != spec["sha256"] or source_info["sha256"] != spec["sha256"]
            or source_info["bytes"] != len(source) or source_info["resolved_url"] != identity["urls"][0]):
        raise ValueError(f"wrong publication file or receipt for {key}")
    if pymupdf.VersionBind != "1.28.2":
        raise ValueError("reproduce the block coordinates with PyMuPDF 1.28.2")
    blocks, pages = {}, []
    with pymupdf.open(stream=source, filetype="pdf") as doc:
        if len(doc) != spec["pages"] or len(doc) != source_info["pages"] or doc.needs_pass:
            raise ValueError(f"unexpected page count or encrypted PDF for {key}")
        for number, page in enumerate(doc, 1):
            items = []
            for x, y, right, bottom, text, i, kind in page.get_text("blocks"):
                if kind == 0:
                    item = dict(block=i, bbox=[round(v, 2) for v in (x, y, right, bottom)], text=text)
                    blocks[number, i] = item
                    items.append(item)
            count = sum(len("".join(item["text"].split())) for item in items)
            if not count:
                raise ValueError(f"no extracted text on {key} page {number}")
            pages.append(dict(page=number, nonspace=count, blocks=items))

    title_ids = [2, 3] if spec.get("acl") else [11]
    title = normalize("\n".join(blocks[1, i]["text"] for i in title_ids)).removeprefix("Article ")
    if title != spec["title"]:
        raise ValueError(f"title mismatch for {key}")
    heading, = [i for (p, i), block in blocks.items() if p == 1 and normalize(block["text"]) == "Abstract"]
    abstract = normalize(blocks[1, heading + 1]["text"])
    changes = []
    if key == "lohrec":
        abstract, count = re.subn(r"https://github\.com/\s*[^\s/]+/LOHRec\.$", "[repository URL omitted].", abstract)
        if count != 1:
            raise ValueError("repository link not removed")
        changes.append("omitted repository URL including account name")
    keywords = []
    if key == "sparsepool":
        line = normalize(blocks[1, heading + 2]["text"])
        if not line.startswith("Keywords: "):
            raise ValueError("missing original keyword line")
        keywords = line.removeprefix("Keywords: ").split("; ")
    excerpts, windows = zip(*(excerpt(blocks, *w) for w in WINDOWS[key]), strict=True)
    body = ("[Selected passages in publication order. PDF pages start at 1. Intervening text, figures and "
            "equations may be omitted. Extracted notation is ambiguous where layout, fractions, subscripts "
            "or superscripts are lost. Exact formulas require the original PDF.]"
            "\n\n" + "\n\n".join(excerpts))
    paper = PaperInput(paper_id=identity["paper_id"], title=title, abstract=abstract, full_text=body,
                       keywords_en=keywords, metadata={"publication_year": str(spec["year"])})
    payload = paper.model_dump(mode="json", exclude_defaults=True)
    if (PaperInput.model_validate(payload) != paper or cutoff_from_paper(paper) != spec["year"]
            or re.search(r"@|https?://|www\.|orcid\.org", json.dumps(payload), re.I)):
        raise ValueError(f"invalid input or contact information for {key}")
    used_pages = {1} | {ref[0] for w in windows for ref in w["blocks"] if isinstance(ref, tuple)}
    selection = dict(
        paper_id=paper.paper_id, pdf_sha256=spec["sha256"], input_sha256=sha(encoded(payload)),
        first_input_sha256=FIRST_INPUT[key], revision=2,
        revision_reason="Before registration, checking the initial excerpts against the target drafts exposed "
                        "missing operations and constraints. Extend contiguous method, objective and implementation "
                        "passages for all four papers. No assessment output was used.",
        extraction=f"PyMuPDF {pymupdf.VersionBind} text blocks in original order",
        pages_sha256=sha(encoded(pages)), nonspace_per_page=[p["nonspace"] for p in pages],
        title_blocks=[[1, i] for i in title_ids], abstract_block=[1, heading + 1], abstract_changes=changes,
        keywords_block=[1, heading + 2] if keywords else None,
        normalization="Join blocks with newline, inserting literal markers and replacing null as recorded. "
                      "Apply normalize() then slice [start, end) in Unicode characters.",
        excerpts=windows, pages_without_selected_text=sorted(set(range(1, len(pages) + 1)) - used_pages),
        omitted="All unlisted spans, figures, tables, most displayed equations, references and supplements. "
                "No byline, contact details, assigned novelty points or ratings.",
        source_info_sha256=sha(receipt), same_source_sha256=sha(encoded(identity)),
    )
    return {"same-source.json": identity, "pages.json": pages, "selection.json": selection,
            "paper-input.json": payload}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare existing outputs byte for byte without writing.")
    args = parser.parse_args()
    for key, spec in PAPERS.items():
        output = build(key, spec)
        for name, value in output.items():
            path = ROOT / key / name
            data = encoded(value)
            if args.check or path.exists():
                if path.read_bytes() != data:
                    raise ValueError(f"existing file differs: {path}")
            else:
                with path.open("xb") as handle:
                    handle.write(data)
        print(key, output["selection.json"]["input_sha256"])


if __name__ == "__main__":
    main()
