# Standalone reader input-token benchmark

No application/workflow/Agent/Harness imports. Calls only the three explicit model
endpoints; no fallback. Loads existing credentials from `backend/.env` with process
environment taking precedence. Never prints credentials or uploads `.env`.

The first run is documented in
[`docs/experiments/token_formats_20261116/REPORT.md`](../../docs/experiments/token_formats_20261116/REPORT.md).

## Reproduce

Use Python 3.11+ and the packages in `requirements.txt`, in an isolated environment.
The first run used `outputs/token-formats-20261116/.venv/bin/python`, with the
existing Novelty environment's PyMuPDF, httpx, python-dotenv, pytest and separately
installed BeautifulSoup/matplotlib. Exact dependency versions are in the manifest.

```bash
python scripts/token_format_benchmark/prepare.py --out outputs/token-format-new-run
python scripts/token_format_benchmark/run.py preflight --out outputs/token-format-new-run
python scripts/token_format_benchmark/run.py measure --out outputs/token-format-new-run --max-calls 240
python scripts/token_format_benchmark/supplement.py --out outputs/token-format-new-run
MPLCONFIGDIR=/tmp/token-bench-mpl python scripts/token_format_benchmark/analyze.py \
  --out outputs/token-format-new-run --report-dir outputs/token-format-new-report
```

`prepare` reuses hash-verified official downloads from the prior local arXiv
acquisition when available, otherwise downloads the same version from arXiv.
The figure is retrieved from arXiv. All six controlled document representations
are generated locally. PDF formulas are rendered images deliberately covering
image-based equations. These are not six original publisher formats.

`run preflight` verifies exact model IDs and three tiny calls. `measure` makes
190 unique Chat Completions requests for this dataset, up to 8 output tokens each.
It also makes local `/tokenize` checks. The 300-row matrix explicitly distinguishes
90 identical-payload reuses and 20 unsupported Qwen visual/file combinations.
DeepSeek's native PDF panel uploads 12 small PDFs across two parsing modes;
parsing may incur per-page charges in addition to model tokens. Only these newly
created remote files are deleted after use, with a one-hour expiry as backup.
No arbitrary remote files are listed or removed. No automatic retries are made.

`supplement` makes exactly 40 additional short calls, then checks all 48 main-run
local text measurements against the actual vLLM tokenizer. It measures original
HTML/MathML, normalized PDF prose, 2/4-piece independent requests and image controls.
Total measured calls: 230, plus 3 preflight calls. It does not measure reading
accuracy, tune production workflows or select a different model automatically.

Output files refuse overwrite of completed measurement logs. Use a new directory
for another paid run. For this first dataset the offline integrity suite is:

```bash
python -m pytest -q scripts/token_format_benchmark/test_integrity.py
```

The integrity suite checks the default first-run directory. No model calls occur
during tests. Inspect `results.jsonl`, `traces/`, `supplement/`, `preflight.json`,
`manifest.json`, `run_config.json` and `local_tokenizer_audit.json` for evidence.
Raw outputs are ignored by Git; CSVs, compact evidence and the report are archived
under `docs/experiments/`.

## Limits

One English paper, one sample per content class; ratios are sample-specific.
Cross-format text serialization is reversible for these generated fixtures, not
a general-purpose Markdown/LaTeX/JATS parser. PDFs are extracted independently
and their losses are recorded rather than hidden. Native cloud PDF parsing is
opaque. `OK` confirms a successful usage-bearing call, not semantic understanding.
Local Qwen is text-only; links and captions are not counted as image understanding.
