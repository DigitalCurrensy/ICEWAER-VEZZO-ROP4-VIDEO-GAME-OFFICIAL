import pathlib
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class ManifestPinsTest(unittest.TestCase):
    def test_check_record(self):
        result = subprocess.run(
            ["python3", "scripts/check_record.py"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.strip(),
            "ok concept_id=55 houses=11 peers=11 price_cents=0",
        )

    def test_alignment_names_unknowns(self):
        text = (ROOT / "docs" / "ALIGNMENT.md").read_text(encoding="utf-8")
        self.assertIn("UNKNOWN", text)
        self.assertIn("operations.ts", text)
        self.assertIn("game.js", text)
        self.assertIn("not a `dci-check` pass", text)


if __name__ == "__main__":
    unittest.main()
