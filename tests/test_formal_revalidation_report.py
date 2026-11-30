from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import unittest

from scripts.formal_revalidation import report


def write_rows(path, rows):
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")


class ReportTests(unittest.TestCase):
    def test_shared_input_never_becomes_an_independent_effect(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            first = dict(phase="P2", model="luna", case_id="dev-01", strategy="A", actual_n=4,
                         downstream_repeat=1, input_fingerprint="wire", physical_run_id="one",
                         selected_ids=["a", "b", "c", "d"])
            write_rows(root / "cells.jsonl", [
                {**first, "requested_K": 4, "nominal_cell_id": "a4"},
                {**first, "requested_K": 8, "nominal_cell_id": "a8"},
            ])
            write_rows(root / "runs.jsonl", [{"physical_run_id": "one", "phase": "P2", "status": "completed",
                                             "metrics": {"gate_accepted_adopted_work_n": 0}}])
            write_rows(root / "calls.jsonl", [{"physical_run_id": "one", "call_id": "call", "transport_invoked": True,
                                              "usage_state": "reported", "input_tokens": 14, "output_tokens": 2,
                                              "usage_estimated_charge": 0.10, "cost_currency": "USD",
                                              "usage_estimated_charge_cny": 0.72}])
            rows, runs, calls = report.assemble(root)
            pairs = report.compare(rows, [])
            summary, _ = report.summarize(root, rows, runs, calls, pairs)
            self.assertEqual([row["verified_works_n"] for row in rows], [0, 0])
            self.assertEqual(pairs[0]["comparison_status"], "shared_input")
            self.assertIsNone(pairs[0]["delta_verified_works"])
            self.assertEqual(summary["real_usage"]["known_charge_rmb"], Decimal("0.72"))
            self.assertEqual(summary["real_usage"]["known_charge_usd"], Decimal("0.1"))
            self.assertEqual(summary["stages"]["P2"]["physical_selected"], 1)

    def test_failed_request_has_unknown_usage_and_partial_review_has_no_final_score(self):
        usage = report.accumulate_usage([
            {"transport_invoked": True, "usage_state": "unknown"},
            {"transport_invoked": False, "usage_state": "not_dispatched"},
        ])
        self.assertEqual(usage["calls_dispatched"], 1)
        self.assertEqual(usage["unknown_usage_calls"], 1)
        self.assertEqual(usage["calls_prevented"], 1)
        self.assertIsNone(usage["input_tokens_known"])
        self.assertIsNone(usage["known_charge_rmb"])
        score = report.assessment_metrics({"status": "budget_truncated"}, {
            "claim_review_complete": False, "verified_adopted_work_ids": None,
            "verified_adopted_work_ids_observed": ["a"], "stages": {"reviewer": "incomplete"},
        })
        self.assertEqual(score["verified_lower_bound_n"], 1)
        self.assertIsNone(score["verified_works_n"])

    def test_same_work_order_with_different_material_cannot_be_paired(self):
        common = dict(phase="P2", model="luna", case_id="dev-01", strategy="A", requested_K=4, actual_n=2,
                      downstream_repeat=1, selected_ids=["a", "b"], status="completed", verified_works_n=0)
        pair = report.pair_row("historical",
            {**common, "material_fingerprint": "old", "nominal_cell_id": "old", "physical_run_id": "old"},
            {**common, "material_fingerprint": "new", "nominal_cell_id": "new", "physical_run_id": "new"})
        self.assertEqual(pair["comparison_status"], "different_or_unverified_pool")
        self.assertIsNone(pair["delta_verified_works"])

    def test_physical_sharing_rejects_cross_strategy(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            first = dict(phase="P2", model="luna", case_id="dev-01", strategy="A", requested_K=4,
                         downstream_repeat=1, input_fingerprint="wire", physical_run_id="one",
                         selected_ids=["a"])
            write_rows(root / "cells.jsonl", [
                {**first, "nominal_cell_id": "a4"}, {**first, "strategy": "FB4", "nominal_cell_id": "fb4"},
            ])
            with self.assertRaisesRegex(ValueError, "Unverified sharing"):
                report.assemble(root)
