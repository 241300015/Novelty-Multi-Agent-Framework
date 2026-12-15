"""Standard-library checks for the development sample curves."""
import csv
import io
import subprocess
import sys
import unittest

from budget_sweep import CACHE, ROOT, curve, read, select


class BudgetTest(unittest.TestCase):
    def test_sparse_and_duplicate_routes(self):
        self.assertEqual(select([[], [], []], 4), [])
        self.assertEqual(select([["a", "b"], [], ["a", "c", "d"]], 4), ["a", "b", "c", "d"])
        self.assertEqual(select([["a", "c"], ["b", "d"]], 2), ["a", "b"])

    def test_frozen_results(self):
        output = subprocess.check_output([sys.executable, "-B", str(ROOT/"budget_sweep.py")])
        self.assertEqual(output, (ROOT/"budget.csv").read_bytes())
        self.assertEqual(len(list(csv.DictReader(io.StringIO(output.decode())))), 64)

    def test_curves(self):
        rows = list(curve(read(CACHE)))
        table = {(r["sample"], r["point"], r["plan"], r["per_route"], r["budget"]): r
                 for r in rows}
        self.assertEqual(len(table), 64)
        for (sample, point, plan, depth, cap), r in table.items():
            ids = r["selected"].split()
            self.assertEqual(len(set(ids)), min(cap, r["pool"]))
            self.assertEqual(len(ids), r["actual"])
            if cap > 4:
                prev = table[sample, point, plan, depth, cap//2]["selected"].split()
                self.assertEqual(ids[:len(prev)], prev)
                self.assertEqual(r["added"], len(ids)-len(prev))
            if not r["denominator"]:
                self.assertEqual(r["control_hits"], "NA")
        # A deeper task cannot recover a record already removed from every route.
        self.assertNotIn("2107.02192", table["s17", "NP-1", "variant", 8, 32]["selected"])
        self.assertEqual(table["s17", "NP-1", "variant", 32, 32]["selected"].split()[-1], "2107.02192")
        self.assertEqual(table["s15", "NP-2", "original", 32, 32]["actual"], 4)


if __name__ == "__main__":
    unittest.main()
