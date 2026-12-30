import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_repo  # noqa: E402

PROMPT = {"name": "prompt", "required": True, "max_length": 2000, "values": None}
RATIO = {"name": "aspect_ratio", "required": False, "max_length": None, "values": ["16:9", "9:16"]}
TABLE = """
## Inputs

| Input | Type | Required | Range | Example |
|---|---|---|---|---|
| `prompt` | string | yes | 1 to 2,000 characters | x |
| `aspect_ratio` | string | no | "16:9" or "9:16" | x |

| `other` | table | yes | ignored | x |
"""


class CheckRepoTests(unittest.TestCase):
    def rows(self):
        return check_repo.table_rows(TABLE, "## Inputs")

    def test_matching_table_has_no_problems(self):
        self.assertEqual(check_repo.compare("m", self.rows(), [PROMPT, RATIO]), [])

    def test_reports_drift(self):
        changed = [dict(PROMPT, max_length=4000, required=False),
                   dict(RATIO, values=["16:9", "1:1"]),
                   {"name": "seed", "required": False, "max_length": None, "values": None}]
        text = "\n".join(check_repo.compare("m", self.rows(), changed))
        for expected in ("`prompt` required should be no", "maximum length is now 4000",
                         "missing the values 1:1", "does not list `seed`"):
            self.assertIn(expected, text)

    def test_reports_removed_input(self):
        self.assertIn("which the API does not have", check_repo.compare("m", self.rows(), [PROMPT])[0])

    def test_this_repo_has_no_broken_links_or_diverged_prompts(self):
        self.assertEqual(check_repo.check_links(ROOT) + check_repo.check_prompts(ROOT), [])


if __name__ == "__main__":
    unittest.main()
