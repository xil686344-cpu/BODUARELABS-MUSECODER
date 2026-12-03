import json
import tempfile
import unittest
from pathlib import Path

from musecoder.agent import _inside, _is_secret, _validate_changes, gather_context


class SafetyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()

    def tearDown(self):
        self.tmp.cleanup()

    def test_path_traversal_rejected(self):
        with self.assertRaises(ValueError):
            _inside(self.root, "../escape.txt")

    def test_symlink_escape_rejected(self):
        outside = self.root.parent / (self.root.name + "-outside")
        outside.write_text("private", encoding="utf-8")
        link = self.root / "escape"
        try:
            link.symlink_to(outside)
            with self.assertRaises(ValueError):
                _inside(self.root, "escape")
        finally:
            outside.unlink(missing_ok=True)

    def test_secret_file_excluded(self):
        secret = self.root / ".env"
        secret.write_text("TOKEN=not-for-model", encoding="utf-8")
        source = self.root / "app.py"
        source.write_text("print('ok')", encoding="utf-8")
        cfg = {"workspace": str(self.root), "excluded_dirs": [], "max_file_chars": 1000,
               "max_context_chars": 1000, "max_files": 10}
        paths = [name for name, _ in gather_context(cfg)]
        self.assertIn("app.py", paths)
        self.assertNotIn(".env", paths)

    def test_secret_path_cannot_be_modified(self):
        with self.assertRaises(ValueError):
            _validate_changes(self.root, [{"path": ".env", "content": "x"}])

    def test_change_schema_and_duplicate_paths(self):
        with self.assertRaises(ValueError):
            _validate_changes(self.root, [{"path": "a.py", "content": "1"},
                                          {"path": "a.py", "content": "2"}])

    def test_secret_name_filter(self):
        self.assertTrue(_is_secret(Path("id_rsa")))
        self.assertTrue(_is_secret(Path("server.pem")))


if __name__ == "__main__":
    unittest.main()
