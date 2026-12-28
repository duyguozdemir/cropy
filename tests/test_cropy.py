import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import cropy  # noqa: E402


class CropyTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dest = Path(temp.name) / "installed"
        self.root = Path(temp.name) / "repo"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.skill = self.root / "skills/bug-hunter/SKILL.md"

    def edit(self, old, new):
        text = self.skill.read_text(encoding="utf-8")
        self.assertIn(old, text)
        self.skill.write_text(text.replace(old, new), encoding="utf-8")

    def errors(self):
        return "\n".join(cropy.check(self.root)[3])

    def test_repo_is_valid_and_generated_files_are_current(self):
        self.assertEqual(self.errors(), "")
        self.assertEqual(cropy.main(["build", "--check"], self.root), 0)

    def test_name_must_match_folder(self):
        self.edit("name: bug-hunter", "name: other")
        self.assertIn("name must match", self.errors())

    def test_unknown_risk_is_rejected(self):
        self.edit("risk: read-only", "risk: harmless")
        self.assertIn("risk must be", self.errors())

    def test_missing_reference_is_rejected(self):
        (self.root / "skills/bug-hunter/references/bug-patterns.md").unlink()
        self.assertIn("does not exist", self.errors())

    def test_removed_skill_breaks_bundles_and_workflows(self):
        shutil.rmtree(self.root / "skills/bug-hunter")
        self.assertIn("bundle manual-qa: unknown skill", self.errors())
        self.assertIn("workflow verify-a-pull-request: unknown skill", self.errors())

    def test_changed_description_makes_catalog_stale(self):
        self.edit("Read a code change", "Study a code change")
        self.assertEqual(cropy.main(["build", "--check"], self.root), 1)
        cropy.main(["build"], self.root)
        self.assertEqual(cropy.main(["build", "--check"], self.root), 0)

    def test_install_bundle(self):
        args = ["install", "--bundle", "automation", "--dest", str(self.dest)]
        self.assertEqual(cropy.main(args + ["--dry-run"], self.root), 0)
        self.assertFalse(self.dest.exists())
        self.assertEqual(cropy.main(args, self.root), 0)
        self.assertEqual(sorted(p.name for p in self.dest.iterdir()),
                         ["test-automation-writer", "test-case-generator"])

    def test_install_keeps_existing_skill_unless_forced(self):
        mine = self.dest / "bug-hunter" / "mine.md"
        mine.parent.mkdir(parents=True)
        mine.write_text("mine")
        args = ["install", "--skill", "bug-hunter", "--dest", str(self.dest)]
        self.assertEqual(cropy.main(args, self.root), 1)
        self.assertTrue(mine.exists())
        self.assertEqual(cropy.main(args + ["--force"], self.root), 0)
        self.assertFalse(mine.exists())


if __name__ == "__main__":
    unittest.main()
