"""Network-free regression checks for E's genuine-zero trigger and healthy-route retention."""
import unittest
from execute import execute


class FakeReceipts:
    """Three response types, using the real executor's receipt interface."""
    def __init__(self, behavior):
        self.behavior = behavior
        self.calls = 0

    def get(self, case, groups, fresh_allowed):
        self.calls += 1
        status = self.behavior(self.calls)
        page = dict(started="2026-11-29T00:00:00+00:00", finished="2026-11-29T00:00:01+00:00",
                    query=str(groups), url="offline:test", http_status=200)
        if status=="hits":
            page["hits"]=[{"id":f"fixture-{self.calls}"}]
        elif status=="zero":
            page["hits"]=[]
        else:
            page.update(error=status, http_status=429)
        return str(self.calls), page


class ExecutionControls(unittest.TestCase):
    def test_errors_and_nonempty_routes_never_trigger(self):
        for value in ("rate_limited","invalid_syntax","timeout","quota_exhausted","hits"):
            with self.subTest(value=value):
                receipts = FakeReceipts(lambda step:value)
                run = execute(receipts,"luna","sketch-dbh","E",1,"natural")
                self.assertEqual(receipts.calls,3)
                self.assertEqual(len(run["ranked_ids"]),3 if value=="hits" else 0)
                self.assertEqual(run["status"],"completed" if value=="hits" else "provider_error")

    def test_equal_budget_and_retention(self):
        # This archived B plan has a three-group first route. A single zero permits one fallback.
        receipts = FakeReceipts(lambda n:"zero" if n==1 else "hits")
        run = execute(receipts,"luna","sketch-dbh","E",1,"equal")
        self.assertEqual(receipts.calls,4)
        self.assertEqual(run["routes"][0]["queries"][1]["trigger"],"verified_zero")
        self.assertCountEqual(run["ranked_ids"],["fixture-2","fixture-3","fixture-4"])

    def test_fallback_error_stops_that_route(self):
        receipts = FakeReceipts(lambda n:("zero" if n==1 else "failure" if n==4 else "hits"))
        run = execute(receipts,"luna","sketch-dbh","E",1,"natural")
        self.assertEqual(receipts.calls,4)
        self.assertEqual(run["status"],"provider_error")
        self.assertCountEqual(run["ranked_ids"],["fixture-2","fixture-3"])


if __name__=="__main__":
    unittest.main()
