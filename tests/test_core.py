import unittest
from release_note_smith.__main__ import parse, render
class Tests(unittest.TestCase):
    def test_categories_breaking_and_credit(self):
        groups,breaking=parse(["abc|ada|feat(api)!: add v2","def|lin|fix: handle empty input"])
        text=render(groups,breaking,"v2.0.0"); self.assertIn("Breaking changes",text); self.assertIn("@lin",text); self.assertIn("## Fixes",text)
if __name__ == "__main__": unittest.main()
