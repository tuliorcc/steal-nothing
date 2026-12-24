"""Exercise an isolated installation with a temporary home and no user data."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class FirstUse(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.skill = self.home / "tools/skills/steal-nothing"
        shutil.copytree(ROOT / "steal-nothing", self.skill)
        self.library = self.home / "Steal Nothing Library"
        self.config = self.home / ".steal-nothing"

    def execute(self, script, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-I", str(script), *args], cwd=self.home,
            env=dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home)),
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def setup_library(self, *args, **options):
        self.execute(self.skill / "scripts/setup.py", *args, **options)

    def test_first_use_and_repeat(self):
        self.setup_library()
        root = self.library
        for key, target in (("library", root), ("preferences", root / "preferences.md")):
            pointer = self.config / f"{key}.txt"
            self.assertEqual(pointer.read_text().strip(), str(target))
        sources = [json.loads(line) for line in (root / "sources.jsonl").read_text().splitlines()]
        self.assertEqual(len({item["url"] for item in sources}), 28)
        self.assertEqual(list((root / "records").iterdir()), [])
        self.assertEqual(list((root / "previews").iterdir()), [])
        for name in ("preferences.md", "practice/feedback.md", "experiments/key.md"):
            (root / name).write_text("PRIVATE_CANARY")
        sample = (root / "README.md").read_text(encoding="utf-8").split("```md\n")[1].split("```")[0]
        path = root / "records/sample.md"
        path.write_text(sample + "\nCafé </script> /*SOURCES*/\n", encoding="utf-8")
        self.execute(root / "build.py")
        self.setup_library()
        output = (root / "index.html").read_text(encoding="utf-8")
        self.assertIn("Sample print index", output)
        self.assertIn("Café", output)
        self.assertIn("/*SOURCES*/", output)
        self.assertNotIn("Café </script>", output)
        self.assertNotIn("PRIVATE_CANARY", output)
        self.assertEqual((root / "preferences.md").read_text(), "PRIVATE_CANARY")
        self.assertIn(sources[0]["url"], output)
        path.write_text("# Invalid\n\nurl: file:///private\ncategory: Print\n\nNote")
        self.execute(root / "build.py", success=False)
        self.assertEqual((root / "index.html").read_text(encoding="utf-8"), output)

    def test_fresh_home_without_agent_settings(self):
        self.setup_library()
        self.assertFalse((self.home / ".codex").exists())
        self.assertTrue((self.config / "preferences.txt").exists())

    def test_legacy_library_is_preserved(self):
        legacy = self.home / ".codex"
        legacy.mkdir()
        pointer = legacy / "steal-nothing-library.txt"
        pointer.write_text("original")
        self.setup_library(success=False)
        self.assertEqual(pointer.read_text(), "original")
        self.assertFalse(self.config.exists())
        self.assertFalse(self.library.exists())

    def test_nonempty_destination(self):
        self.library.mkdir()
        note = self.library / "precious.md"
        note.write_text("keep")
        self.setup_library(success=False)
        self.assertEqual(note.read_text(), "keep")
        self.assertFalse(self.config.exists())

    def test_existing_preferences(self):
        self.config.mkdir()
        pointer = self.config / "preferences.txt"
        pointer.write_text("previous")
        self.setup_library(success=False)
        self.assertEqual(pointer.read_text(), "previous")
        self.assertFalse(self.library.exists())

    def test_custom_folder_and_redirect(self):
        folder = self.home / "Études privées"
        self.setup_library("--library", str(folder))
        self.assertTrue((folder / "index.html").exists())
        self.setup_library(success=False)
        self.assertFalse(self.library.exists())

    def test_bad_source_creates_no_pointers(self):
        source = self.skill / "assets/starter-library/sources.jsonl"
        source.write_text('{"url":"file:///example"}')
        self.setup_library(success=False)
        self.assertFalse(self.config.exists())

    def test_shared_destinations(self):
        repo = self.home / "project"
        (repo / ".git").mkdir(parents=True)
        for path in (repo / "notes", self.skill / "notes"):
            self.setup_library("--library", str(path), success=False)
            self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()
