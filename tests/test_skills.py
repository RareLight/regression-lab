import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from regression_lab.skills import snapshots, source


class Snapshots(unittest.TestCase):
    def test_unchanged_candidate_deduplicated_and_new_rules_isolated(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, version in (("a", "a"), ("b", "b"), ("candidate", "a")):
                folder = root / "plugins" / name
                (folder / "skills").mkdir(parents=True)
                (folder / "plugin.json").write_text(json.dumps({"name": version}))
                (folder / "skills" / "SKILL.md").write_text(version)
            original = snapshots(root, ("a", "b"))
            self.assertEqual(snapshots(root, ("a", "b"), folder), original)
            (folder / "skills" / "SKILL.md").write_text("changed")
            arms = snapshots(root, ("a", "b"), folder)
            self.assertEqual(arms["both-candidate"], arms["a-candidate"] + "\n" + arms["b"])
            self.assertEqual(arms["both"], original["both"])
            self.assertEqual(arms["native"], "")
            (folder / "skills" / "linked.md").symlink_to(root / "plugins/b/skills/SKILL.md")
            with self.assertRaises(ValueError):
                source(folder)
