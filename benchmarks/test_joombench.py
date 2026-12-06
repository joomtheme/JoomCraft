import copy
import unittest

import joombench as jb


class BenchTests(unittest.TestCase):
    def setUp(self):
        self.tasks = {"schema_version": 1, "tasks": [{"id": "fixture", "prompt": "Build a fixture."}]}
        self.config = dict(model="synthetic-model", harness_revision="synthetic-harness",
                           environment_sha256="a"*64, skills_revision="synthetic-skills",
                           fixture_sha256="b"*64, evaluator_revision="synthetic-evaluator",
                           budget=dict(max_tokens=1000, max_seconds=100, max_tool_calls=10))
        self.plan = jb.make_plan(self.tasks, self.config, 2, 42)
        self.results = dict(schema_version=1, plan_id=self.plan["plan_id"], runs=[])

    def row(self, pair, arm, status="pass"):
        return dict(pair_id=pair, arm=arm, artifact="synthetic:artifact",
                    gates={g: dict(status=status, evidence="synthetic:evidence") for g in jb.GATES},
                    tokens=100, seconds=10, tool_calls=2)

    def test_determinism_and_balance(self):
        self.assertEqual(self.plan, jb.make_plan(self.tasks, self.config, 2, 42))
        self.assertEqual({tuple(p["order"]) for p in self.plan["pairs"]}, {jb.ARMS, jb.ARMS[::-1]})
        self.assertEqual(len({p["prompt_sha256"] for p in self.plan["pairs"]}), 1)

    def test_empty_results_not_success(self):
        s = jb.summarize(self.plan, self.results)
        self.assertEqual(s["counts"]["baseline"]["missing"], 2)
        self.assertEqual(s["pass_rate"]["joomcraft"], 0)
        self.assertFalse(s["complete"])

    def test_pair_outcomes_and_denominator(self):
        self.results["runs"] = [self.row("fixture:1", "baseline", "fail"),
                                self.row("fixture:1", "joomcraft"),
                                self.row("fixture:2", "baseline")]
        s = jb.summarize(self.plan, self.results)
        self.assertEqual(s["pass_rate"], {"baseline": .5, "joomcraft": .5})
        self.assertEqual(s["paired_outcomes"]["joomcraft_only_pass"], 1)
        self.assertEqual(s["paired_outcomes"]["unresolved"], 1)
        self.assertFalse(s["complete"])

    def test_completed_paired_metrics(self):
        for i in (1, 2):
            for arm in jb.ARMS:
                row = self.row(f"fixture:{i}", arm)
                row["seconds"] = 12 if arm == "joomcraft" else 10
                self.results["runs"].append(row)
        s = jb.summarize(self.plan, self.results)
        self.assertTrue(s["complete"])
        self.assertEqual(s["paired_outcomes"]["both_pass"], 2)
        self.assertEqual(s["paired_metric_differences"]["seconds"],
                         {"n": 2, "median_joomcraft_minus_baseline": 2})

    def test_duplicate_rejected(self):
        row = self.row("fixture:1", "baseline")
        self.results["runs"] = [row, row]
        with self.assertRaises(ValueError):
            jb.summarize(self.plan, self.results)

    def test_changed_plan_rejected(self):
        self.plan["pairs"][0]["prompt"] = "Changed"
        with self.assertRaises(ValueError):
            jb.summarize(self.plan, self.results)

    def test_failure_overrides_incomplete(self):
        row = self.row("fixture:1", "baseline", "incomplete")
        row["gates"]["static"]["status"] = "fail"
        self.results["runs"] = [row]
        self.assertEqual(jb.summarize(self.plan, self.results)["counts"]["baseline"]["fail"], 1)

    def test_over_budget_retained(self):
        row = self.row("fixture:1", "joomcraft")
        row["tool_calls"] = 11
        self.results["runs"] = [row]
        self.assertEqual(jb.summarize(self.plan, self.results)["counts"]["joomcraft"]["fail"], 1)

    def test_unmeasured_budget_incomplete(self):
        row = self.row("fixture:1", "joomcraft")
        del row["tokens"]
        self.results["runs"] = [row]
        self.assertEqual(jb.summarize(self.plan, self.results)["counts"]["joomcraft"]["incomplete"], 1)

    def test_missing_gate_rejected(self):
        row = self.row("fixture:1", "baseline")
        del row["gates"]["security_review"]
        self.results["runs"] = [row]
        with self.assertRaises(ValueError):
            jb.summarize(self.plan, self.results)


if __name__ == "__main__":
    unittest.main()
