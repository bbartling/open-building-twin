"""skills/sync.py copies the shared skills exactly and never touches a folder that is not such a copy."""
import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("skills_sync", ROOT / "skills" / "sync.py")
skills_sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(skills_sync)


class SharedSkills(unittest.TestCase):
    def test_copy_matches_and_a_removed_file_goes_away(self):
        with tempfile.TemporaryDirectory() as folder:
            project = Path(folder)
            record = skills_sync.sync(project, "abc")
            self.assertIn("cdl-sequences/SKILL.md", record["files"])
            source = project / "skills" / "SOURCE.json"
            for name, digest in record["files"].items():
                self.assertEqual(skills_sync.digest((project / "skills" / name).read_bytes()), digest)
            old = project / "skills" / "old" / "SKILL.md"
            old.parent.mkdir()
            old.write_text("old", encoding="utf-8")
            record["files"]["old/SKILL.md"] = "x"
            source.write_text(json.dumps(record), encoding="utf-8")
            skills_sync.sync(project, "def")
            self.assertFalse(old.parent.exists())
            self.assertEqual(json.loads(source.read_text(encoding="utf-8"))["commit"], "def")

    def test_a_folder_of_somebody_else_stays(self):
        with tempfile.TemporaryDirectory() as folder:
            mine = Path(folder) / "skills" / "README.md"
            mine.parent.mkdir()
            mine.write_text("mine", encoding="utf-8")
            with self.assertRaises(SystemExit):
                skills_sync.sync(Path(folder), "abc")
            self.assertEqual(mine.read_text(encoding="utf-8"), "mine")

    def test_every_skill_says_when_to_use_it_and_works_outside_this_project(self):
        for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
            text = path.read_text(encoding="utf-8")
            head = re.match(r"---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n", text)
            self.assertIsNotNone(head, path)
            self.assertEqual(head[1], path.parent.name)
            self.assertLessEqual(len(head[2]), 1024)
            for page in path.parent.rglob("*.md"):
                self.assertNotIn("](../../../", page.read_text(encoding="utf-8"), f"{page} links out of the skills folder")


if __name__ == "__main__":
    unittest.main()
