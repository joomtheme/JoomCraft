import contextlib
import io
import json
import os
import stat
import subprocess
from types import SimpleNamespace
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import joomlint


class ScannerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "templateDetails.xml").write_text('<extension type="template" client="site"><name>example</name><version>1.0</version><files><filename>index.php</filename></files></extension>')
        (self.root / "index.php").write_text("<?php echo 'ok';")

    def check(self, code):
        return next(c for c in joomlint.scan(self.root)["checks"] if c["id"] == code)

    @unittest.skipUnless(shutil.which("php"), "PHP CLI unavailable")
    def test_valid(self):
        report = joomlint.scan(self.root)
        self.assertEqual(report["outcome"], "pass")
        self.assertFalse(report["runtime_verified"])
        self.assertEqual(report["counts"]["skip"], 3)

    @unittest.skipUnless(shutil.which("php"), "PHP CLI unavailable")
    def test_broken_php(self):
        (self.root / "index.php").write_text("<?php function (")
        self.assertEqual(self.check("JL-005")["status"], "fail")

    def test_missing_file(self):
        (self.root / "index.php").unlink()
        self.assertEqual(self.check("JL-003")["status"], "fail")

    def test_bad_xml(self):
        (self.root / "templateDetails.xml").write_text("<extension>")
        self.assertEqual(self.check("JL-002")["status"], "fail")

    def test_entity(self):
        (self.root / "templateDetails.xml").write_text('<!DOCTYPE extension [<!ENTITY x "x">]><extension/>')
        self.assertEqual(self.check("JL-002")["status"], "fail")

    def test_traversal(self):
        p = self.root / "templateDetails.xml"
        p.write_text(p.read_text().replace("index.php", "../index.php"))
        self.assertEqual(self.check("JL-003")["status"], "fail")

    def test_asset(self):
        (self.root / "joomla.asset.json").write_text('{"assets": [{"name":"x","type":"style"},{"name":"x","type":"style"}]}')
        self.assertEqual(self.check("JL-004")["status"], "fail")

    def test_missing_php(self):
        with patch("joomlint.shutil.which", return_value=None):
            self.assertEqual(joomlint.scan(self.root)["outcome"], "incomplete")

    def test_reparse_attribute(self):
        with patch.object(Path, "lstat", return_value=SimpleNamespace(
                st_mode=stat.S_IFDIR, st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT)):
            self.assertEqual(joomlint.scan(self.root)["outcome"], "incomplete")

    @unittest.skipUnless(os.name == "nt", "Requires a real Windows junction")
    def test_junction(self):
        outside = self.root / "outside"
        outside.mkdir()
        junction = self.root / "linked"
        subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J", str(junction), str(outside)],
                       check=True, capture_output=True)
        self.addCleanup(junction.rmdir)
        self.assertEqual(joomlint.scan(self.root)["outcome"], "incomplete")
        self.assertEqual(joomlint.scan(junction)["outcome"], "incomplete")

    def test_symlink(self):
        try:
            (self.root / "link.php").symlink_to(self.root / "index.php")
        except OSError as exc:
            if os.name == "nt" and getattr(exc, "winerror", None) == 1314:
                self.skipTest("Windows symlink privilege unavailable")
            raise
        self.assertEqual(joomlint.scan(self.root)["outcome"], "incomplete")

    def test_cli_json(self):
        (self.root / "index.php").unlink()
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = joomlint.main(["scan", str(self.root), "--format", "json"])
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(output.getvalue())["outcome"], "fail")


if __name__ == "__main__":
    unittest.main()
