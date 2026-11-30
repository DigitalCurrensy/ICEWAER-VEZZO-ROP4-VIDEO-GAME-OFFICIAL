import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOUCHED = [
    "README.md",
    "index.html",
    "llms.txt",
    "robots.txt",
    "sitemap.xml",
    "receipts/aio-geo-2026-11-30.json",
    "tests/test_public_surface.py",
]


class PublicSurfaceTest(unittest.TestCase):
    def test_no_typographic_dashes_in_touched_files(self):
        for rel in TOUCHED:
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, rel)
            self.assertNotIn("\u2013", text, rel)

    def test_readme_does_not_claim_game_js_is_present(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("which is not in this tree", text)
        self.assertNotIn("| `game.js` | The racer |", text)
        self.assertIn("https://blue-cloud-787.higgsfield.gg/", text)

    def test_shell_still_loads_game_module(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('<script type="module" src="./game.js"></script>', html)
        self.assertIn("background:#07060c", html)
        self.assertIn('<link rel="canonical" href="https://blue-cloud-787.higgsfield.gg/">', html)
        self.assertIn('property="og:image"', html)
        start = html.index('<script type="application/ld+json">')
        end = html.index("</script>", start)
        data = json.loads(html[start + len('<script type="application/ld+json">') : end])
        self.assertEqual(data["@type"], "VideoGame")
        self.assertTrue(data["isAccessibleForFree"])
        self.assertNotIn("aggregateRating", data)
        self.assertNotIn("offers", data)

    def test_crawlers_open_without_training_grant(self):
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("User-agent: *\nAllow: /", robots)
        self.assertIn("User-agent: GPTBot\nAllow: /", robots)
        self.assertIn("User-agent: ClaudeBot\nAllow: /", robots)
        self.assertNotIn("ai-train=yes", robots)
        self.assertNotIn("aiogeoprotocol.com", robots)
        llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
        self.assertIn("does not sell LLM rankings", llms)
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://blue-cloud-787.higgsfield.gg/", sitemap)
        self.assertIn("https://richoffpints.com/", sitemap)

    def test_receipt_is_not_a_false_pass(self):
        receipt = json.loads(
            (ROOT / "receipts" / "aio-geo-2026-11-30.json").read_text(encoding="utf-8")
        )
        self.assertEqual(receipt["status"], "not_run")
        self.assertEqual(receipt["tool"], "@aio-geo/cli")
        self.assertIn("not this tree", receipt["reason"])

    def test_license_lock_unchanged(self):
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8").lower()
        self.assertIn("all rights reserved", license_text)


if __name__ == "__main__":
    unittest.main()
