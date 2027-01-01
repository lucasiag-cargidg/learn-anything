"""tools/learn.py 单元测试。运行: python3 -m unittest discover -s tests"""
import json
import os
import sys
import tempfile
import unittest
from datetime import date, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import learn  # noqa: E402


class Args:
    def __init__(self, **kw):
        self.__dict__.update(kw)


class TestLearn(unittest.TestCase):
    def setUp(self):
        self.db = {"topics": {}}
        learn.cmd_init(self.db, Args(topic="Python", goal="写脚本"))

    def test_init_creates_topic(self):
        self.assertIn("Python", self.db["topics"])
        self.assertEqual(self.db["topics"]["Python"]["goal"], "写脚本")

    def test_init_duplicate_rejected(self):
        code = learn.cmd_init(self.db, Args(topic="Python", goal=""))
        self.assertEqual(code, 1)

    def test_add_concept_schedules_first_review_tomorrow(self):
        learn.cmd_add(self.db, Args(concept="变量", topic=None))
        c = self.db["topics"]["Python"]["concepts"]["变量"]
        expected = (date.today() + timedelta(days=1)).isoformat()
        self.assertEqual(c["next_review"], expected)
        self.assertEqual(c["stage"], 0)

    def test_add_duplicate_concept_rejected(self):
        learn.cmd_add(self.db, Args(concept="变量", topic=None))
        code = learn.cmd_add(self.db, Args(concept="变量", topic=None))
        self.assertEqual(code, 1)

    def test_due_concepts_only_after_due_date(self):
        learn.cmd_add(self.db, Args(concept="变量", topic=None))
        self.assertEqual(learn.due_concepts(self.db, today=date.today()), [])
        tomorrow = date.today() + timedelta(days=1)
        due = learn.due_concepts(self.db, today=tomorrow)
        self.assertEqual(len(due), 1)
        self.assertEqual(due[0][1], "变量")

    def test_quiz_pass_advances_interval(self):
        learn.cmd_add(self.db, Args(concept="变量", topic=None))
        msg = learn.record_quiz(self.db, "变量", 90)
        c = self.db["topics"]["Python"]["concepts"]["变量"]
        self.assertEqual(c["stage"], 1)
        expected = (date.today() + timedelta(days=3)).isoformat()
        self.assertEqual(c["next_review"], expected)
        self.assertIn("通过", msg)

    def test_quiz_fail_resets_interval(self):
        learn.cmd_add(self.db, Args(concept="变量", topic=None))
        learn.record_quiz(self.db, "变量", 95)  # stage -> 1
        learn.record_quiz(self.db, "变量", 50)  # fail -> reset
        c = self.db["topics"]["Python"]["concepts"]["变量"]
        self.assertEqual(c["stage"], 0)
        expected = (date.today() + timedelta(days=1)).isoformat()
        self.assertEqual(c["next_review"], expected)

    def test_graduation_after_all_intervals(self):
        learn.cmd_add(self.db, Args(concept="变量", topic=None))
        for _ in range(len(learn.INTERVALS)):
            learn.record_quiz(self.db, "变量", 100)
        c = self.db["topics"]["Python"]["concepts"]["变量"]
        self.assertTrue(c["graduated"])
        # 毕业后不再出现在到期清单
        far = date.today() + timedelta(days=365)
        self.assertEqual(learn.due_concepts(self.db, today=far), [])

    def test_scores_recorded(self):
        learn.cmd_add(self.db, Args(concept="变量", topic=None))
        learn.record_quiz(self.db, "变量", 88)
        c = self.db["topics"]["Python"]["concepts"]["变量"]
        self.assertEqual(c["scores"][-1]["score"], 88)

    def test_db_roundtrip_json(self):
        learn.cmd_add(self.db, Args(concept="变量", topic=None))
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            path = f.name
        try:
            learn.save_db(path, self.db)
            loaded = learn.load_db(path)
            self.assertEqual(loaded, self.db)
            with open(path, encoding="utf-8") as f:
                json.load(f)  # 是合法 JSON
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
