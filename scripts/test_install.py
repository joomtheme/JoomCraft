import tempfile
import os
import stat
import subprocess
from types import SimpleNamespace
from unittest.mock import patch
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

    def make_symlink(self, link, target, directory=False):
        try:
            link.symlink_to(target, target_is_directory=directory)
        except OSError as exc:
            if os.name == "nt" and getattr(exc, "winerror", None) == 1314:
                self.skipTest("Windows symlink privilege unavailable")
            raise

    def make_junction(self, link, target):
        subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J", str(link), str(target)],
                       check=True, capture_output=True)
        self.addCleanup(link.rmdir)

    def test_reparse_attribute_rejected(self):
        with patch.object(Path, "lstat", return_value=SimpleNamespace(
                st_mode=stat.S_IFDIR, st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT)):
            with self.assertRaises(ValueError):
                tool.checked_stat(self.root)

    def test_linked_project_ancestor_rejected(self):
        alias = self.root / "alias"
        self.make_symlink(alias, self.root, directory=True)
        with self.assertRaises(ValueError):
            tool.target_root(alias / "project", "codex")
        self.assertFalse((self.project / ".agents").exists())

    @unittest.skipUnless(os.name == "nt", "Requires a real Windows junction")
    def test_junction_target_rejected(self):
        outside = self.root / "outside"
        outside.mkdir()
        sentinel = outside / "sentinel.txt"
        sentinel.write_text("preserve", encoding="utf-8")
        self.make_junction(self.project / ".agents", outside)
        for command in ("install", "status", "uninstall"):
            with self.subTest(command=command), self.assertRaises(ValueError):
                self.run_op(command)
        self.assertEqual(list(outside.iterdir()), [sentinel])
        self.assertEqual(sentinel.read_text(encoding="utf-8"), "preserve")

    @unittest.skipUnless(os.name == "nt", "Requires a real Windows junction")
    def test_junction_inside_skill_rejected(self):
        outside = self.root / "outside"
        outside.mkdir()
        sentinel = outside / "sentinel.txt"
        sentinel.write_text("preserve", encoding="utf-8")
        self.run_op("install")
        self.make_junction(self.dest / "linked", outside)
        with self.assertRaises(ValueError):
            self.run_op("uninstall")
        self.assertTrue((self.dest / "SKILL.md").is_file())
        self.assertEqual(sentinel.read_text(encoding="utf-8"), "preserve")

    @unittest.skipUnless(os.name == "nt", "Requires a real Windows junction")
    def test_junction_source_rejected(self):
        self.make_junction(self.skill / "linked", self.project)
        with self.assertRaises(ValueError):
            self.run_op("install")
        self.assertFalse((self.project / ".agents").exists())

    def test_symlink_target_rejected(self):
        self.make_symlink(self.project / ".agents", self.source, directory=True)
        with self.assertRaises(ValueError):
            self.run_op("install")

    def test_source_symlink_rejected(self):
        self.make_symlink(self.skill / "link.md", self.skill / "SKILL.md")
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
