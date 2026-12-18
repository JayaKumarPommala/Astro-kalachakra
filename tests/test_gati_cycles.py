"""Compare recurring paths against the independently transcribed rows."""
from test_gati import fixture, audit, Y
from unittest import TestCase
from fractions import Fraction as F
from kalachakra import timing
from kalachakra.gati import annotations
from collections import Counter

def counts(edges):
    c=Counter(edges)
    return tuple(c[k] for k in ('ordinary','manduki','markati','simhavalokana','unresolved'))

def period(seq):
    return next(i for i in range(1,len(seq)+1) if seq[i:]+seq[:i]==seq)

class TestCycles(TestCase):
 def test_closed_paths(self):
    for policy,n,pattern,length in [('triad',12,(88,8,4,8,0),108),('family',8,(57,6,3,6,0),24)]:
        data=list(audit(policy))
        for start in range(0,108,12):
            seq=sum((fixture(p) for p in range(start,start+n)),())
            moves=[x[-1] for x in data[9*start:9*(start+n)]]
            self.assertEqual(counts(moves),pattern)
            self.assertEqual(period(seq),length)
            self.assertEqual(sum(Y[s-1] for s in seq[:length]),236 if n==8 else 1062)
            if n==8:
                self.assertEqual(period(moves),24)
                self.assertEqual(counts(moves[:24]),(19,2,1,2,0))
                self.assertEqual(Counter(seq[:24]),Counter({i:2 for i in range(1,13)}))
            else:
                self.assertEqual(sum(1 for i in range(0,108,9) if 'markati' in moves[i:i+9]),4)
 def test_family_phase(self):
    for p in range(108):
        moon=F(p*10,3)
        t=0
        for s in fixture(p):
            a,b,c=(timing(moon,t+k,policy='family') for k in (0,236,708))
            for other in (b,c):
                self.assertEqual((a['major'][0],a['remaining']),(other['major'][0],other['remaining']))
                if t:self.assertEqual(a['entry'],other['entry'])
            self.assertEqual(a['row_bits'],c['row_bits'])
            self.assertNotEqual(a['index'],b['index'])
            t+=Y[s-1]
 def test_direction(self):
    a=annotations(3,4,'ordinary',True)
    b=annotations(4,3,'ordinary',False)
    self.assertTrue(a['sanskrit_parallel'])
    self.assertIsNone(b['sanskrit_parallel'])
    self.assertEqual(a['sanskrit_110'],b['pair_109_111'])
