from unittest import TestCase
from fractions import Fraction as F
from core import P,kalachakra
from chakra_bitmap import ChakraBitmap
from kalachakra.rules import polarity
class TestRules(TestCase):
 def test_house_and_amsa(self):
    for p in range(108):
        x=dict.fromkeys(P,0);x['Moon']=F(10*p,3)
        for lagna in range(12):
            st=ChakraBitmap.build(lagna,x)
            r=kalachakra(st,x['Moon'],natal=x)
            f=r['rules']
            self.assertEqual(f['amsa'][2],120+(p%12)//4)
            self.assertIsNotNone(f['amsa'][1])
            self.assertEqual(f['amsa_status']=='edition-variant',p%12==9)
            if p%12==9:self.assertEqual(f['amsa'],('Capricorn','misconduct motif',122))
            h=((r['row_bits']&15)-lagna)%12+1
            self.assertEqual(f['house'][0],h)
            self.assertEqual(f['house'][2:],(129+2*h,130+2*h))
            self.assertEqual(f['unknown_bits']|f['support_bits']|f['challenge_bits'],511)
 def test_masks(self):
    x=dict.fromkeys(P,0);st=ChakraBitmap.build(0,x)
    f=kalachakra(st,0)['rules']
    self.assertEqual(f['combined'],'mixed')
    self.assertEqual(f['anchors'][0]['count_123'],4)
    self.assertEqual(f['anchors'][0]['named_128'],56)
    self.assertEqual(f['first_house_dignified'],5)
    self.assertEqual(f['unknown_bits'],10)
    with self.assertRaises(ValueError):kalachakra(st,1,natal=x)
    for m in range(512):
        expected='mixed' if m&48 and m&453 else 'unknown' if m&10 else 'support' if m&48 else 'challenge' if m else 'empty'
        self.assertEqual(polarity(m,48,453),expected)
 def test_boundary(self):
    x=dict.fromkeys(P,0);x['Moon']=F(110,3)
    st=ChakraBitmap.build(0,x)
    a=kalachakra(st,x['Moon'],86,policy='triad',natal=x)
    self.assertEqual(a['rules']['amsa'][0],'Pisces')
    self.assertEqual(a['major'][0],'Aries')
