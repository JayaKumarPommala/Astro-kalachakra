from unittest import TestCase
from fractions import Fraction
from collections import Counter
from test_kalachakra import ROWS,GROUPS,Y
from kalachakra import timing,S
from kalachakra.gati import transition

def fixture(p):
    return tuple(int(c,16) for c in ROWS[4*next(i for i,g in enumerate(GROUPS) if p//4+1 in g)+p%4])

def audit(policy):
    for p in range(108):
        n={'family':8,'zodiac':108,'triad':12,'star':4,'repeat':1}[policy]
        q=p+1 if (p+1)%n else p+1-n
        nxt=q+1 if (q+1)%n else q+1-n
        if policy=='family':
            def adjacent(u,delta):
                base=u//12*12
                group=next(k for k,v in enumerate(GROUPS) if u//4+1 in v)
                if 0<=u%4+delta<4:return u+delta
                return base+4*(1-group%2)+(u+delta)%4
            q=adjacent(p,1)
            nxt=adjacent(q,1)
        seq=fixture(p)+fixture(q)+fixture(nxt)
        t=0
        for i in range(9):
            a,b=seq[i:i+2]
            t+=Y[a-1]
            r=timing(Fraction(p*10,3),t,policy=policy)
            assert r['major'][0]==S[b-1] and r['active_pada']==(q if i==8 else p)+1
            assert r['sources']['pair']==(a,b)
            expected='ordinary' if (a-b)%12 in (1,11) else 'unresolved'
            if abs(a-b)==2:expected='manduki'
            if (a-b)%12 in (4,8) and (a,b) in ((12,8),(8,12),(9,1),(1,9)):expected='simhavalokana'
            if {a,b}=={4,5}:
                prev=seq[i-1] if i else fixture(adjacent(p,-1) if policy=='family' else (p-1 if p%n else p+n-1))[-1]
                hops=(abs(prev-a)==2)+(abs(b-seq[i+2])==2)
                expected=('ordinary','unresolved','markati')[hops]
            assert expected==r['entry'],(policy,p,i,a,b,expected,r)
            yield policy,p+1,i+1,a,b,r['active_pada'],expected

class TestGati(TestCase):
 def test_modes(self):
    for policy in ('family','triad','star','repeat','zodiac'):
        c=Counter(x[-1] for x in audit(policy))
        self.assertEqual(sum(c.values()),972)
        if policy=='triad':self.assertEqual(c['unresolved'],0)
        if policy=='zodiac':self.assertEqual(c['unresolved'],8)
 def test_family(self):
    for p in range(108):
        for age in (0,1,101,353,707):
            a=timing(Fraction(10*p,3),age,policy='family')
            b=timing(Fraction(10*p,3),age+708,policy='family')
            self.assertEqual((a['major'][0],a['remaining'],a['row_bits']),(b['major'][0],b['remaining'],b['row_bits']))
    self.assertEqual(timing(Fraction(190,3),100,policy='family')['active_pada'],13)
    self.assertTrue(transition(3,4,5,2)=='markati')
 def test_context(self):
    self.assertEqual(transition(3,4,2,5),'ordinary')
    self.assertEqual(transition(3,4,5,2),'markati')
    self.assertEqual(transition(4,3,2,5),'markati')
    self.assertEqual(transition(4,3),'unresolved')
    self.assertEqual(transition(0,4),'unresolved')
    with self.assertRaises(ValueError):timing(0,policy='unknown')
 def test_cycles(self):
    for mode,n in [('zodiac',9558),('triad',1062),('star',354),('repeat',85)]:
        self.assertEqual(timing(Fraction(10,3),n,policy=mode)['active_pada'],2)
if __name__=='__main__':
    import csv
    with open('gati_audit.csv','w') as f:
        w=csv.writer(f);w.writerow(('policy','pada','slot','from','to','target_pada','entry'))
        for mode in ('zodiac','triad','star','repeat','family'):
            c=Counter()
            for item in audit(mode):
                w.writerow(item);c[item[-1]]+=1
            print(mode,c)
