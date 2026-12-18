from unittest import TestCase
from fractions import Fraction as F
from kalachakra import row, at, timing, S, P
from core import kalachakra
from chakra_bitmap import ChakraBitmap
# Independently transcribed rows. A=10, B=11, C=12.
ROWS = ('123456789','ABC876453','21CBA9123','456789ABC',
        '87645321C','BA9123456','789ABC876','45321CBA9',
        '9ABC12354','678CBA987','6543219AB','C12354678',
        'CBA987654','3219ABC12','354678CBA','987654321')
Y=(7,16,9,21,5,9,16,7,10,4,4,10)
GROUPS=((1,3,7,9,13,15,19,21,25,27),(2,8,14,20,26),(4,10,16,22),(5,6,11,12,17,18,23,24))
class TestTiming(TestCase):
 def test_all(self):
    for p in range(108):
        f=next(i for i,g in enumerate(GROUPS) if p//4+1 in g)
        seq=[int(c,16)-1 for c in ROWS[4*f+p%4]]
        self.assertEqual([at(row(p),i) for i in range(9)],seq)
        moon=F(10*p,3)
        span=sum(Y[x] for x in seq)
        self.assertEqual(span,(100,85,83,86)[p%4 if f<2 else 3-p%4])
        t=F(0)
        for i,s in enumerate(seq):
            end=t+Y[s]
            for k in range(9):
                b=seq[(i+k)%9]
                stop=t+F(Y[s]*Y[b],span)
                for age in (t,stop-F(1,10**8)):
                    r=timing(moon,age)
                    self.assertEqual((r['index'],r['major'][2],r['minor']),(i,end,(S[b],t,stop)))
                t=stop
            self.assertEqual(t,end)
        self.assertEqual(timing(moon,t,policy='zodiac')['active_pada'],(p+1)%108+1)
        self.assertEqual(timing(moon-F(1,10**8))['birth_pada'],(p-1)%108+1)
 def test_video(self):
    m=F(153,40)
    x=dict.fromkeys(P,0);x['Moon']=m
    st=ChakraBitmap.build(7,x)
    self.assertEqual(kalachakra(st,m)['remaining'],F(437,80))
    r=kalachakra(st,m,36)
    self.assertEqual((r['major'][0],r['minor'][0],r['houses'][0]),('Virgo','Libra',11))
    self.assertEqual(r['vimshottari'][0][0],'Moon')
    self.assertEqual(r['occupants'],st.occupants(5))
    with self.assertRaises(ValueError):kalachakra(st,33)
 def test_moves(self):
    for age,g in [(18,'simhavalokana'),(50,'manduki'),(71,'markati'),(76,'manduki')]:
        self.assertEqual(timing(F(10,3),age)['entry'],g)
    self.assertEqual(timing(0,53)['entry'],'ordinary')
    self.assertEqual(timing(0,9558,policy='zodiac')['active_pada'],1)
 def test_invalid(self):
    for p in (-1,108,False):
        with self.assertRaises(ValueError):row(p)
    with self.assertRaises(ValueError):timing(1,-1)
