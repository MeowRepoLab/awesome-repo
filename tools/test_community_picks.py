"""Run with python -m unittest discover -s tools."""
import unittest
from pathlib import Path
import update_catalog as catalog


class CommunityPicks(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).resolve().parents[1]
        self.data = catalog.load_catalog(self.root / "catalog/repositories.json")
        self.rows = catalog.master_rows(self.root / "README.md")
        self.entries = self.data["repositories"]

    def test_issue_validation(self):
        for issue in (0, -1, True, "1", None):
            self.entries[0]["community_issue"] = issue
            self.assertTrue(catalog.validate(self.root, self.data, self.rows))
        self.entries[0]["community_issue"] = self.entries[1]["community_issue"] = 42
        self.assertTrue(catalog.validate(self.root, self.data, self.rows))

    def test_picks_share_the_guide_link(self):
        footer = catalog.render_footer(self.data, self.rows)
        for entry in self.entries:
            if "community_issue" in entry:
                link = self.rows[entry["episode"]]["guide"]
                self.assertTrue((self.root / link).is_file())
                self.assertEqual(footer.count(f"]({link})"), 1)
                self.assertIn(f"/issues/{entry['community_issue']})", footer)
        self.assertIn(footer, (self.root / "README.md").read_text(encoding="utf-8"))
