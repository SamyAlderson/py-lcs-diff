from __future__ import annotations

import unittest

from lcs_diff import lcs, lcs_length, diff, similarity

def apply_operations(left: str, operations) -> tuple:
    kept = "".join(text for operation, text in operations if operation != "insert")
    added = "".join(text for operation, text in operations if operation != "delete")
    return kept, added


class TestLcsDiff(unittest.TestCase):
    def test_lcs_length_and_value(self) -> None:
        self.assertEqual(lcs_length("AGGTAB", "GXTXAYB"), 4)
        self.assertEqual(lcs("AGGTAB", "GXTXAYB"), "GTAB")
        self.assertEqual(lcs("", "abc"), "")
        self.assertEqual(lcs("abc", "abc"), "abc")

    def test_diff_reconstructs_both_sides(self) -> None:
        operations = diff("kitten", "sitting")
        kept, added = apply_operations("kitten", operations)
        self.assertEqual(kept, "kitten")
        self.assertEqual(added, "sitting")
        for previous, current in zip(operations, operations[1:]):
            self.assertNotEqual(previous[0], current[0])

    def test_diff_merges_runs(self) -> None:
        operations = diff("abc", "abd")
        self.assertEqual(operations, [("equal", "ab"), ("delete", "c"), ("insert", "d")])
        self.assertEqual(diff("", "abc"), [("insert", "abc")])
        self.assertEqual(diff("abc", ""), [("delete", "abc")])
        self.assertEqual(diff("", ""), [])

    def test_similarity(self) -> None:
        self.assertEqual(similarity("", ""), 1.0)
        self.assertEqual(similarity("abc", "abc"), 1.0)
        self.assertEqual(similarity("abc", "xyz"), 0.0)
        self.assertAlmostEqual(similarity("kitten", "sitting"), 8.0 / 13.0)

if __name__ == '__main__':
    unittest.main()
