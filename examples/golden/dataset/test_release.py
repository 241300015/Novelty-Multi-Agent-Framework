import json
import unittest
from build import HERE, LABELS, make
from score_quiz import score


RELEASE = HERE / "v0.1.0"


def rows(name):
    return list(map(json.loads, (RELEASE/(name+".jsonl")).read_text(encoding="utf8").splitlines()))


class ReleaseTests(unittest.TestCase):
    def test_snapshot(self):
        for name, raw in make().items():
            self.assertEqual((RELEASE/name).read_bytes(), raw, name)

    def test_input_boundaries(self):
        schema = {"papers": {"sample", "pdf"}, "planner": {"id", "task_id", "language", "claim", "features"},
                  "reading": {"id", "task_id", "claim", "references"}, "quiz": {"id", "fact", "response"}}
        for name, allowed in schema.items():
            for item in rows("inputs/"+name):
                self.assertEqual(set(item), allowed)
                for ref in item.get("references", []):
                    self.assertEqual(set(ref), {"arxiv", "title"})
        refs = [(p["id"], r["arxiv"]) for p in rows("inputs/reading") for r in p["references"]]
        self.assertEqual(len(refs), 12)
        self.assertCountEqual(refs, [(r["id"],r["arxiv"]) for r in rows("keys/reading")])

    def test_labels_and_groups(self):
        points = rows("keys/points")
        self.assertEqual(len(points), 6)
        for task in ("planner", "reading"):
            self.assertCountEqual([r["id"] for r in rows("inputs/"+task)], [p["id"] for p in points])
        self.assertEqual({p["id"] for p in points if p["controls"] is None}, {"S13/NP-2", "S15/NP-2"})
        keys = rows("keys/quiz")
        facts = {(p["id"], f["feature"]): f["fact"] for p in points for f in p["required"]}
        self.assertEqual(len(facts), 18)
        self.assertCountEqual([(r["point"],r["feature"],r["label"]) for r in keys],
                              [(p,f,label) for p,f in facts for label in LABELS])
        quiz = {r["id"]:r for r in rows("inputs/quiz")}
        self.assertEqual(len(quiz), 54)
        for row in keys:
            self.assertEqual(quiz[row["id"]]["fact"], facts[row["point"],row["feature"]])

    def test_scoring(self):
        keys = rows("keys/quiz")
        self.assertEqual(score(reversed(keys))["correct"], 54)
        self.assertEqual(score([dict(r, label="met") for r in keys])["correct"], 18)
        result = score(keys[1:])
        self.assertEqual(result["correct"], 53)
        self.assertEqual(result["errors"][0]["received"], "missing")
        for bad in (keys+keys[:1], [dict(keys[0], label="yes")], [dict(keys[0], id="unknown")]):
            with self.assertRaises(ValueError):
                score(bad)


if __name__ == "__main__":
    unittest.main()
