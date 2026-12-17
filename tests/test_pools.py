from io import StringIO
from unittest import TestCase

from pools import audit, FIELDS


def check(*rows):
    return audit(StringIO(",".join(FIELDS) + "\n" + "\n".join(rows)))


class Comparisons(TestCase):
    row = "a,x,adult,d1,c,endpoint,visit"

    def test_disjoint_comparisons(self):
        self.assertFalse(check(self.row, "a,x,adult,d2,d3,endpoint,visit"))

    def test_reused_comparator(self):
        self.assertEqual(check(self.row, "a,x,adult,d2,C,endpoint,visit"),
                         [(3, "arm shared with record 2")])

    def test_inverted_arms(self):
        self.assertEqual(len(check(self.row, "a,x,adult,c,d1,endpoint,visit")), 2)

    def test_separate_pools(self):
        self.assertFalse(check(self.row, "b,x,adult,d1,c,endpoint,later"))

    def test_window(self):
        self.assertIn("inconsistent", check(self.row, "a,y,adult,d1,c,endpoint,later")[0][1])

    def test_same_arm(self):
        self.assertTrue(check("a,x,adult,d1,D1,endpoint,visit"))

    def test_duplicate(self):
        self.assertEqual(check(self.row, self.row.upper()), [(3, "duplicate comparison")])

    def test_invalid(self):
        for rows in [(), ("a,b",), ("a,x,,d,c,endpoint,visit",)]:
            with self.assertRaises(ValueError):
                check(*rows)
