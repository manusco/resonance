import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import improve

runner = improve.run_evals


class ImprovementGateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.case = self.root / "private.json"
        self.case.write_text('{"query":"held back","expected_behavior":["correct"]}')
        self.skill = "engineering/build"
        self.sk = runner.skill_md_for_rel(self.skill)
        self.cases = [(self.sk, self.case)]
        self.config = dict(model_id="answer", judge_id="judge", baseline_id="v2",
                           model_revision="1", judge_revision="2", calibration_id="gold", seed="")
        self.base = {"calibration": {"skill_floor": 0.1, "case_floor": 0.05, "n_runs": 10,
                                     "reps": 3, "model": "answer", "judge": "judge"}}
        self.record = runner.validation_record(self.skill, self.cases, "old", ["answer"], ["judge"],
                                               3, self.base, **self.config)
        self.base["skills"] = {self.skill: {"validation": self.record}}

    def measure(self, reps=3, judge="judge", scores=(0.2, 0.8), old="old"):
        with patch.object(runner, "private_eval_dir", return_value=self.root), \
             patch.object(runner, "load_baseline", return_value=self.base), \
             patch.object(runner, "holdout_cases", return_value=self.cases), \
             patch.object(runner.eval_integrity, "verify", return_value=[]), \
             patch.object(improve, "body_at_ref", return_value=old), \
             patch.object(runner, "find_cases", side_effect=AssertionError("public cases")), \
             patch.object(improve, "_judged_frac", side_effect=[[v]*3 for v in scores]):
            return improve.remeasure(self.skill, "answer", judge, "HEAD", reps,
                                     holdout_dir=str(self.root), **self.config)

    def test_only_matching_protected_gain_can_pass(self):
        self.assertEqual(self.measure(), 0)
        self.assertEqual(self.measure(scores=(0.9, 0.5)), 1)
        self.assertNotEqual(self.measure(old=runner.skill_body(self.sk)), 0)
        self.assertNotEqual(self.measure(old="wrong revision"), 0)

    def test_rejects_missing_entry_and_short_run(self):
        self.assertNotEqual(self.measure(reps=1), 0)
        self.base["skills"].clear()
        self.assertNotEqual(self.measure(), 0)

    def test_drift_never_refreshes_baseline(self):
        self.assertNotEqual(self.measure(judge="judge-alias"), 0)
        with patch.object(runner, "evals_dir_hash", return_value="changed"):
            self.assertNotEqual(self.measure(), 0)
        self.case.write_text('{"query":"changed"}')
        for _ in range(2):
            self.assertNotEqual(self.measure(), 0)

    def test_calibration_and_identity_bound(self):
        for key in self.config:
            with patch.dict(self.config, {key:"changed"}):
                self.assertNotEqual(self.measure(), 0)
        with patch.dict(os.environ, {"RESONANCE_TOOL_PROFILE": "different"}):
            self.assertNotEqual(self.measure(), 0)
        self.base["calibration"]["case_floor"] = 0.6
        self.assertNotEqual(self.measure(), 0)
