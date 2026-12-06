import tempfile
import unittest
from pathlib import Path

import install as tool


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.project = self.root / "project"
        self.project.mkdir()
        self.source = self.root / "source"
        self.name = "joomla-core"
        self.skill = self.source / self.name
        (self.skill / "references").mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("---\nname: joomla-core\ndescription: Test skill\n---\nBody\n", encoding="utf-8")
        (self.skill / "references" / "guide.md").write_text("Fixture", encoding="utf-8")
        self.dest = self.project / ".agents/skills" / self.name

    def run_op(self, command, agent="codex", dry=False, names=None):
        return tool.operate(command, self.project, agent, names or (self.name,), dry, self.source)

    def test_dry_run(self):
        self.assertEqual(self.run_op("install", dry=True), [("install", self.name)])
        self.assertFalse((self.project / ".agents").exists())

    def test_install_status_uninstall(self):
        self.assertEqual(self.run_op("install"), [("install", self.name)])
        self.assertEqual((self.dest / "references/guide.md").read_text(), "Fixture")
        self.assertEqual(self.run_op("status"), [("managed", self.name)])
        self.assertEqual(self.run_op("install"), [("unchanged", self.name)])
        self.assertEqual(self.run_op("uninstall"), [("remove", self.name)])
        self.assertFalse(self.dest.exists())

    def test_other_targets(self):
        for agent in ("claude", "cursor"):
            self.run_op("install", agent)
            self.assertTrue((self.project / tool.TARGETS[agent] / self.name / "SKILL.md").is_file())

    def test_unmanaged_conflict(self):
        self.dest.mkdir(parents=True)
        (self.dest / "SKILL.md").write_text("User content")
        with self.assertRaises(ValueError):
            self.run_op("install")
        self.assertEqual((self.dest / "SKILL.md").read_text(), "User content")
        with self.assertRaises(ValueError):
            self.run_op("uninstall")

    def test_modified_preserved(self):
        self.run_op("install")
        (self.dest / "SKILL.md").write_text("User edit")
        with self.assertRaises(ValueError):
            self.run_op("uninstall")
        self.assertEqual((self.dest / "SKILL.md").read_text(), "User edit")

    def test_extra_empty_directory_preserved(self):
        self.run_op("install")
        (self.dest / "user").mkdir()
        with self.assertRaises(ValueError):
            self.run_op("uninstall")
        self.assertTrue((self.dest / "user").is_dir())

    def test_symlink_target_rejected(self):
        (self.project / ".agents").symlink_to(self.source, target_is_directory=True)
        with self.assertRaises(ValueError):
            self.run_op("install")

    def test_source_symlink_rejected(self):
        (self.skill / "link.md").symlink_to(self.skill / "SKILL.md")
        with self.assertRaises(ValueError):
            self.run_op("install")

    def test_invalid_frontmatter(self):
        (self.skill / "SKILL.md").write_text("---\nname: wrong\ndescription: test\n---\n")
        with self.assertRaises(ValueError):
            self.run_op("install")
        self.assertFalse(self.dest.exists())

    def test_preflight_all_skills(self):
        with self.assertRaises(ValueError):
            self.run_op("install", names=(self.name, "joomla-design"))
        self.assertFalse(self.dest.exists())

    def test_real_catalog(self):
        for name in tool.SKILLS:
            self.assertTrue(tool.validate_source(tool.SOURCE / name, name))


if __name__ == "__main__":
    unittest.main()
