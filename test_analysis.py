from fractions import Fraction
from itertools import product
from random import Random
import unittest
from analysis import Pair, analyze, leave_one_out
from scenario import run


class StatsTests(unittest.TestCase):
    def test_gray_code_matches_independent_enumeration(self):
        random = Random(38)
        for size in range(2,9):
            changes = [random.randrange(-9,10) for _ in range(size)]
            pairs = [Pair(str(i),20,20+delta) for i,delta in enumerate(changes)]
            exact = sum(abs(sum(a*b for a,b in zip(signs,changes)))>=abs(sum(changes))
                        for signs in product((-1,1),repeat=size))
            self.assertEqual(analyze(pairs).p_value,Fraction(exact,2**size))

    def test_ties_are_counted_and_bootstrap_is_reproducible(self):
        pairs = [Pair("A",7,7),Pair("B",10,10)]
        self.assertEqual(analyze(pairs).p_value,1)
        self.assertEqual(analyze(pairs).bootstrap,(0,0))
        report = run({"fixture":"consistent","mode":"all"})
        self.assertEqual(dict(report["metrics"])["Exact two-sided p"],"0.0020")
        drop = run({"fixture":"consistent","mode":"drop"})
        self.assertEqual(dict(drop["metrics"])["Included blocks"],9)

    def test_duplicate_blocks_rejected(self):
        with self.assertRaises(ValueError):
            analyze([Pair("A",7,8),Pair("A",1,2)])

    def test_every_leave_one_out_sample_matches_an_independent_refit(self):
        rows = [Pair("A",80,81),Pair("B",120,115),Pair("C",100,140),Pair("D",42,39)]
        center, variants = leave_one_out(rows)
        self.assertEqual(variants[0][0],"C")
        for name,mean,shift,p_value in variants:
            reference = analyze(pair for pair in rows if pair.name != name)
            self.assertEqual((mean,shift,p_value),(reference.mean,reference.mean-center,reference.p_value))
        self.assertEqual(len(run({"fixture":"mixed","mode":"influence"})["table"]["rows"]),10)
