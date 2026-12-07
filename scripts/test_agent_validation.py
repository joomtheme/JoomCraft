import json
import os
import subprocess
from pathlib import Path
import tempfile
import unittest

import agent_validation as av


class ValidationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "validation"
        self.plan = av.prepare(self.root, "codex")
        self.report = av.read(self.root / "report.json")
        self.evidence = self.root / "evidence"

    def check(self):
        return av.assess(self.plan, self.report, self.evidence)

    def row(self, case, status="pass"):
        name = case + ".txt"
        data = b"Synthetic test evidence; not a real client session."
        (self.evidence / name).write_bytes(data)
        return dict(case_id=case, status=status, notes="Synthetic observer",
                    evidence_file=name, evidence_sha256=av.digest(data))

    def test_prepare(self):
        self.assertEqual(len(list((self.root / "prompts").glob("*.txt"))), 9)
        self.assertEqual(av.installed_fingerprint(self.root / "project", "codex"), self.plan["skills_sha256"])
        self.assertEqual(self.report["records"], [])

    def test_empty_incomplete(self):
        self.assertEqual(self.check()["counts"]["missing"], 9)
        self.assertEqual(self.check()["outcome"], "incomplete")

    def test_fail_precedence(self):
        self.report["records"] = [self.row("module", "fail")]
        self.assertEqual(self.check()["outcome"], "fail")

    def test_complete_requires_metadata(self):
        self.report["records"] = [self.row(c) for c in self.plan["case_ids"]]
        self.assertEqual(self.check()["outcome"], "incomplete")
        for k in ("client_version", "model", "platform", "reviewer", "session_isolation"):
            self.report[k] = "synthetic"
        self.assertEqual(self.check()["outcome"], "pass")
        self.assertFalse(self.check()["evidence_content_independently_verified"])

    def test_hash_mismatch(self):
        self.report["records"] = [self.row("core")]
        (self.evidence / "core.txt").write_text("Changed")
        with self.assertRaises(ValueError):
            self.check()

    def test_duplicate(self):
        row = self.row("core")
        self.report["records"] = [row, row]
        with self.assertRaises(ValueError):
            self.check()

    def test_traversal(self):
        row = self.row("core")
        row["evidence_file"] = "../report.json"
        self.report["records"] = [row]
        with self.assertRaises(ValueError):
            self.check()

    @unittest.skipUnless(os.name == "nt", "Requires a real Windows junction")
    def test_linked_evidence_directory_rejected(self):
        self.report["records"] = [self.row("core")]
        outside = self.root.parent / "outside-evidence"
        self.evidence.rename(outside)
        subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J",
                        str(self.evidence), str(outside)], check=True, capture_output=True)
        self.addCleanup(self.evidence.rmdir)
        with self.assertRaises(ValueError):
            self.check()
        self.assertTrue((outside / "core.txt").is_file())

    def test_plan_mismatch(self):
        self.report["agent"] = "claude"
        with self.assertRaises(ValueError):
            self.check()

    def test_modified_skill(self):
        path = self.root / "project/.agents/skills/joomla-core/SKILL.md"
        path.write_text("Changed")
        with self.assertRaises(ValueError):
            av.installed_fingerprint(self.root / "project", "codex")


if __name__ == "__main__":
    unittest.main()
