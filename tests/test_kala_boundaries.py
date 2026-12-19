"""Independent order and duration controls. Run with PYTHONPATH=src."""
from fractions import Fraction as F
from unittest import TestCase

from kalachakra import S, at, row, step, timing, total
from kalachakra.detail import subdivisions

YEARS = (7, 16, 9, 21, 5, 9, 16, 7, 10, 4, 4, 10)


def family_next(p):
    # Third star repeats the first template forward and the second in reverse.
    if p % 4 != 3:
        return p + 1
    base = p - p % 12
    return base + ((4, 0, 4) if base % 24 == 0 else (4, 0, 0))[p % 12 // 4]


def signs(p):
    return [at(row(p), i) for i in range(9)]


def compare_orders():
    different = changed_total = 0
    for p in range(108):
        a, b = signs(p), signs(family_next(p))
        for i in range(9):
            same = a[i:] + a[:i]
            across = a[i:] + b[:i]
            different += same != across
            changed_total += sum(YEARS[x] for x in across) != total(row(p))
    return different, changed_total


class Boundaries(TestCase):
    def test_every_rollover(self):
        for p in range(108):
            moon, end = F(10*p, 3), total(row(p))
            self.assertEqual(step(p, 'family'), family_next(p))
            self.assertEqual(timing(moon, end-F(1, 10**9))['index'], 8)
            result = timing(moon, end)
            self.assertEqual((result['active_pada'], result['index']),
                             (family_next(p)+1, 0))

    def test_every_child_and_first_descendants(self):
        for p in range(108):
            a = signs(p)
            span = sum(YEARS[x] for x in a)
            start = F(0)
            for i, parent in enumerate(a):
                left = start
                for k in range(9):
                    j = (i+k) % 9
                    fraction = F(YEARS[a[j]], span)
                    length = YEARS[parent] * fraction
                    r = timing(F(10*p, 3), left)
                    self.assertEqual((r['index'], r['minor_index']), (i, j))
                    self.assertEqual(r['minor'], (S[a[j]], left, left+length))
                    finer = list(subdivisions(r))
                    self.assertEqual(len(finer), 3)
                    for depth, v in enumerate(finer, 1):
                        self.assertEqual((v['slot'], v['start'], v['end']),
                                         (j+1, left, left+length*fraction**depth))
                        self.assertEqual(set(v), {'level','slot','sign','start','end'})
                    left += length
                start += YEARS[parent]
                self.assertEqual(left, start)
            self.assertEqual(start, span)

    def test_comparison_counts(self):
        self.assertEqual(compare_orders(), (840, 786))

    def test_distinct_denominators(self):
        a, b = signs(0), signs(1)
        self.assertEqual(sum(YEARS[x] for x in a), 100)
        self.assertEqual(sum(YEARS[x] for x in a[-1:] + b[:8]), 86)


if __name__ == '__main__':
    print('Different orders and different denominators among 972 starts:', compare_orders())
