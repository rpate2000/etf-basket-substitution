import unittest
import numpy as np
from basket import *
class BasketTests(unittest.TestCase):
    def test_scalar_vector_parity(self):
        for d in (0,17,79,119):
            a=facts(d)
            for b in (0,15,99):
                for e in (0,17,499):
                    self.assertEqual(tuple(x[b,e].item() for x in a[1:]),scalar(d,b,e))
    def test_scale_and_conservation(self):
        x=audit()
        self.assertEqual(x['observations'],6_000_000)
        self.assertEqual(x['same_sector'],1_200_000)
        self.assertLess(x['baseline_candidates'],x['same_sector'])
    def test_demo_is_subset(self):
        xs=sample();self.assertEqual(len(xs),1800)
        self.assertEqual(len({(r['day'],r['basket'],r['equity']) for r in xs}),1800)
if __name__=='__main__':unittest.main()
