# Independent reader accuracy and token benchmark

This experiment does not import or run the application's workflow, Reader, Agent,
Harness, model fallback logic, or database tools. It reuses only the preceding
standalone experiment's serializers and direct HTTP utilities.

Results: [Chinese report](../../docs/experiments/reader_accuracy_20261116/REPORT.md).

Prose supplement: [fixtures, scoring and results](../../docs/experiments/prose_accuracy_20261116/README.md).
`prose.py` adds original/counterfactual prose across six text representations and
native PDF paths, with two independent repeats and no-document controls. It uses
the same standalone runner (144 reading calls plus 3 preflights). Its published
scores accept only the documented exact classifier-name suffix equivalence;
original strict scores are retained. `comparison.py` rebuilds the concise formal
comparison table from both experiments' CSVs, including explicit baselines,
percentage-point differences and absolute/relative input-token differences.

## Reproduce in a new output directory

Use the Python environment and dependencies from
`scripts/token_format_benchmark/requirements.txt`. The first execution used
`outputs/token-formats-20261116/.venv/bin/python`. Preparation requires the preceding
experiment's public source fixtures under `outputs/token-formats-20261116/`.

```bash
MPLCONFIGDIR=/tmp/token-bench-mpl python scripts/reader_accuracy_benchmark/prepare.py \
  --out outputs/reader-accuracy-new
python scripts/reader_accuracy_benchmark/run.py preflight --out outputs/reader-accuracy-new
python scripts/reader_accuracy_benchmark/run.py extract --out outputs/reader-accuracy-new
python scripts/reader_accuracy_benchmark/run.py measure --out outputs/reader-accuracy-new --max-calls 450
python scripts/reader_accuracy_benchmark/followup.py --out outputs/reader-accuracy-new
MPLCONFIGDIR=/tmp/token-bench-mpl python scripts/reader_accuracy_benchmark/analyze.py \
  --out outputs/reader-accuracy-new --report-dir outputs/reader-accuracy-new-report
```

The paid steps make 3 preflight, 3 independent diagram extraction, 438 main reading,
and 54 adaptive follow-up calls: 498 total. Reading output is bounded to 512 tokens;
diagram extraction is bounded to 2048. No repeated answer is served from a local
cache. All model calls and actual API usage are recorded. No automatic retries or
model substitution are performed. DeepSeek parses 18 temporary PDFs across two
modes, with separate page-level charges; only the experiment's created file IDs
are deleted in a finally block. A one-hour expiry is requested as backup.

Existing result logs refuse overwrite. Use a fresh directory for another run.
The follow-up was chosen after observing failures in this dataset. It is an
adaptive diagnostic, not an independent validation set or a production change.

## Design

- Three content classes: numeric table, symbolic reward equation, directed flowchart.
- Three examples per class: original source content plus two explicit counterfactuals.
- Two independent requests per model/content/representation; fixed question text.
- Gold is generated from fixtures before calls. It is never included in a request.
- Automatic graph extraction receives only an image and a transcription schema;
  it sees neither reading questions nor gold/oracle annotations.
- Unknown facts and absent-document/caption-only controls test unsupported answers.
- `oracle_graph` is a manual annotation upper bound, not automatic OCR.
- `auto_transcript` contains detected text only, deliberately omitting graph edges.
- `auto_graph_explicit_edges` expands the automatically extracted ID references into
  full labels and `source -> target` text without consulting gold answers.
- The formula AST transform accepts only this benchmark's small grammar and fails
  closed; it is not a general mathematical parser.

## Scoring and evidence

Raw `results.jsonl` and trace files retain the original strict grades. Final reports
recompute `semantic_v2` offline using four disclosed, narrow equivalences: plus/minus
symbols, the word zero, optional classifier suffix `Model`, and ordering of an
unordered set of graph recipients. Numeric values, graph membership, ranked table
order and inequalities are never repaired. See `score.py` and the report.

Recovery accuracy uses the questions answerable from the complete source as its
denominator. If a representation drops evidence, explicit null is honest but does
not count as retained information. Lucky unsupported guesses are excluded. Schema
compliance, direct reading, derived reasoning, missing-fact behavior, and full-request
success are exported separately. Per-question results make every count inspectable.

The graph audit deterministically checks the extraction's labels and directed edges
against annotations. It normalizes numeric stage types but does not alter the text
presented in the model tests. The report separately shows extraction cost, downstream
reading cost, and limitations of amortizing across different models.

For the original output directory, run the offline checks (no API calls):

```bash
MPLCONFIGDIR=/tmp/token-bench-mpl python -m pytest -o addopts='' -q \
  scripts/reader_accuracy_benchmark/test_accuracy.py
```

Outputs are Git-ignored; compact CSVs, metadata and the report are archived under
`docs/experiments/reader_accuracy_20261116/`. Credentials are read only into memory
from the existing `.env` and process environment. Secrets are not logged.
