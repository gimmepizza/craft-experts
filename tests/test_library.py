"""Run with: python -m unittest discover tests"""
import contextlib
import io
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_library
import library
import search

TIP = """---
id: ANI-TIM
---
# Timing

### ANI-TIM-01 · Hold the pose
**Rule:** Hold it.
**Why:** It reads.
**Apply:** Count frames.
**Source:** Someone, [link](https://example.com) · verified
"""
INDEX = """---
id: INDEX
---
1 tips in 1 skillsets, drawn from 1 sources.

| Skillset | Code | Tips | Open when |
|---|---|---|---|
| [Animation](animation/README.md) | ANI | 1 | moving things |

1 verified, 0 secondary, 0 community and 0 unverified sources.
"""
HUB = "---\nid: ANI\n---\n[timing](timing.md)\n"
SOURCES = "---\nid: ANI-SRC\n---\n- [ANI-S001] Someone, *Talk*. https://example.com · verified\n"


class TinyLibrary(unittest.TestCase):
    def problems(self, **changes):
        files = {"INDEX.md": INDEX, "animation/README.md": HUB, "animation/timing.md": TIP, "animation/sources.md": SOURCES}
        files.update({k.replace("__", "/") + ".md": v for k, v in changes.items()})
        with tempfile.TemporaryDirectory() as root:
            for rel, text in files.items():
                path = os.path.join(root, rel)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(text)
            return dict(check_library.check(root)[0])

    def test_a_correct_library_passes(self):
        self.assertEqual(self.problems(), {})

    def test_broken_link(self):
        self.assertIn("broken_link", self.problems(animation__README=HUB + "[x](gone.md)\n"))

    def test_duplicate_tip_id(self):
        self.assertIn("duplicate_tip", self.problems(animation__more=TIP))

    def test_tip_without_a_source(self):
        found = self.problems(animation__timing=TIP.split("**Source:**")[0])
        self.assertIn("missing_field", found)
        self.assertIn("missing_label", found)

    def test_made_up_confidence_label(self):
        self.assertIn("missing_label", self.problems(animation__timing=TIP.replace("· verified", "· trust me")))

    def test_index_count_that_is_not_true(self):
        self.assertIn("index_count", self.problems(INDEX=INDEX.replace("| ANI | 1 |", "| ANI | 2 |")))
        self.assertIn("index_count", self.problems(INDEX=INDEX.replace("1 verified", "9 verified")))

    def test_file_too_long_to_open_safely(self):
        self.assertIn("size", self.problems(animation__long="---\nid: X\n---\n" + "line\n" * 400))


class RealLibrary(unittest.TestCase):
    def test_the_library_passes_its_own_check(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(check_library.main([ROOT]), 0, out.getvalue())

    def test_no_tip_rests_only_on_an_unverified_source(self):
        weak = [t["id"] for t in library.tips(ROOT) if set(t["labels"]) == {"unverified"}]
        self.assertEqual(weak, [])

    def test_search_puts_title_matches_first(self):
        hits = search.search(ROOT, ["silence"], skillset="sound-design")
        self.assertIn("silence", hits[0]["title"].lower())

    def test_search_filters_and_misses(self):
        self.assertTrue(all("verified" in t["labels"] for t in search.search(ROOT, ["weight"], label="verified")))
        self.assertEqual(search.search(ROOT, ["zzzznotaword"]), [])

    def test_search_by_id(self):
        self.assertEqual(search.search(ROOT, ["ANI-TIM-06"])[0]["id"], "ANI-TIM-06")


if __name__ == "__main__":
    unittest.main()
