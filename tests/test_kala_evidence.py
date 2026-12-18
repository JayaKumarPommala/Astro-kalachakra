import unittest
from kalachakra.evidence import *
from kalachakra import timing,years
from fractions import Fraction as F
from integrated_app import calculate
from test_kala_verified import PAYLOAD
class TestEvidence(unittest.TestCase):
 def test_positions(self):
    for p in range(108):
        t=0
        for i in range(9):
            r=timing(F(p*10,3),t)
            s=at(r['row_bits'],i)
            r.update(lord=L[s],occupants=0,rules=dict(support_bits=48,challenge_bits=453))
            e=evidence(r)
            self.assertEqual(e['slot'],i+1)
            self.assertEqual(e['ch65'] is None,(p//12)%2==1)
            t+=years(s)
 def test_tables(self):
    for table,width in ((M49,9),(M65,9),(M64,7)):
        self.assertEqual(len(table),12)
        self.assertTrue(all(len(r)==width for r in table))
    self.assertEqual((M49[0][5],M65[0][5]),('marital strain','marital harmony'))
    self.assertNotEqual(M65[6][0],M65[6][7])
 def test_endpoint(self):
    for mode in ('triad','star','family','zodiac','repeat'):
        v=calculate(dict(PAYLOAD,kala_policy=mode))
        self.assertEqual(v['kalachakra']['policy'],mode)
        self.assertEqual(len(v['rings']),3)
    with self.assertRaises(ValueError):calculate(dict(PAYLOAD,kala_policy='bad'))
 def test_sanskrit_occurrences(self):
    for table in (M49,M65):
        self.assertEqual(table[2][1],'fever')
        self.assertEqual(table[2][6:],('injury','disputes','enjoyment'))
        self.assertEqual(table[7][0],'financial loss')
        self.assertTrue(all(all(line) for line in table))
    self.assertEqual((M49[7][7],M65[7][7]),('illness','financial loss'))
    self.assertEqual(M64[1][P.index('Moon')],'companionship')
    self.assertIsNone(M64[9][P.index('Sun')])
 def test_notes(self):
    for a in (1,9):
        r=timing(F(a*10,3),0)
        r.update(lord=L[at(row(a),0)],occupants=0,rules=dict(support_bits=48,challenge_bits=453))
        r['minor']=(S[4],)
        self.assertEqual(bool(evidence(r)['source_notes']),a==9)
