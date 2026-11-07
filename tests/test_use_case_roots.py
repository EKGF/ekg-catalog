"""Source-owned independent roots required by DIAGRAMS.md rule 6."""
from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1] / "docs" / "use-case"


class UseCaseRoots(unittest.TestCase):
    def test_collection_overview_is_not_an_ownership_parent(self):
        pages = sorted(ROOT.glob("*/index.md")) + sorted(ROOT.glob("*.md"))
        for path in pages:
            if path.name == "index.md" and path.parent == ROOT:
                continue
            if path.name.startswith("_"):
                continue
            with self.subTest(source=str(path.relative_to(ROOT))):
                text = path.read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"))
                metadata = yaml.safe_load(text[4:].split("\n---\n", 1)[0])
                self.assertEqual(metadata["is-part-of"], [],
                                 "Top-level use cases are independent roots; "
                                 "the collection overview is not a UseCase")


if __name__ == "__main__":
    unittest.main()
