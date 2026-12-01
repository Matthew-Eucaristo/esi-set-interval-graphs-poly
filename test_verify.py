import random
import unittest

import verify


class TestESISetIntervalGraphs(unittest.TestCase):
    def test_non_proper_nested_intervals(self):
        # Deeply nested non-proper interval graph
        intervals = [(0, 20), (1, 3), (2, 10), (4, 6), (7, 9), (11, 13), (12, 19), (14, 16), (17, 18)]
        val, witness = verify.esi_dp(intervals)
        self.assertEqual(val, verify.esi_bruteforce(intervals))
        self.assertTrue(verify.is_valid_esi(intervals, witness))

    def test_random_matches_bruteforce(self):
        rng = random.Random(99)
        for _ in range(100):
            n = rng.randint(4, 11)
            pts = list(range(2 * n))
            rng.shuffle(pts)
            intervals = [
                (min(pts[2 * i], pts[2 * i + 1]), max(pts[2 * i], pts[2 * i + 1]))
                for i in range(n)
            ]
            val, witness = verify.esi_dp(intervals)
            self.assertEqual(val, verify.esi_bruteforce(intervals))
            self.assertEqual(len(witness), val)
            self.assertTrue(verify.is_valid_esi(intervals, witness))

    def test_complete_graph_zero(self):
        # K_5 has no nonempty ESI-set (every vertex dominates all others, so V \ N[B] = empty)
        intervals = [(0, 10), (1, 11), (2, 12), (3, 13), (4, 14)]
        val, witness = verify.esi_dp(intervals)
        self.assertEqual(val, 0)
        self.assertEqual(witness, [])


if __name__ == "__main__":
    unittest.main()
