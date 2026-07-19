import tempfile
import unittest
from pathlib import Path

from scripts.validate_notes import validate_repository


ROOT = Path(__file__).resolve().parents[1]


class ResearchNotesTests(unittest.TestCase):
    def test_repository_passes_quality_validation(self):
        self.assertEqual(validate_repository(ROOT), [])

    def test_four_case_studies_are_present(self):
        self.assertEqual(len(list((ROOT / "case-studies").glob("*.md"))), 4)

    def test_case_studies_include_review_dates(self):
        for path in (ROOT / "case-studies").glob("*.md"):
            self.assertIn("2026-07-19", path.read_text(encoding="utf-8"), path.name)

    def test_case_studies_include_false_positive_reasoning(self):
        for path in (ROOT / "case-studies").glob("*.md"):
            self.assertIn("## False-Positive Review", path.read_text(encoding="utf-8"), path.name)

    def test_validator_detects_short_notes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "notes").mkdir()
            (root / "case-studies").mkdir()
            (root / "README.md").write_text("# Test\n", encoding="utf-8")
            (root / "notes" / "short.md").write_text("# Too short\n", encoding="utf-8")
            errors = validate_repository(root)
        self.assertTrue(any("too short" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
