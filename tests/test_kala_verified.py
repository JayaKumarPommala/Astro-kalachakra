from unittest import TestCase
from datetime import date
from hashlib import sha256
from kalachakra import *
from test_gati import fixture,Y
from chakra_bitmap import ChakraBitmap
PAYLOAD = dict(birth='1996-07-14T08:15:00+05:30',selected='2026-12-08T12:00:00+05:30',latitude=20.296,longitude=85.824,offset=24)
from integrated_app import calculate

class Verified(TestCase):
 def test_published(self):
    # SHA-256 of sign + space + ISO date joined by |, including the birth major.
    # Kalachakra Dasa Tutorial pp. 8–9, starting 1950-06-01.
    names='Ar Ta Ge Cn Le Vi Li Sc Sg Cp Aq Pi'.split()
    for moon,n,digest in [(93,43,'eccc7cec611ddbe5661b591ed031495a51eabd68ad937a4cdb4677a0c41ae48c'),
                          (F(199,3),64,'ff820d9b66ac0ec5dad0e71c61ca9f86d533133176bf626408757936f0914443')]:
        t=0
        events=[]
        for i in range(n+1):
            r=timing(moon,t,policy='tutorial')
            day=projected_dates(r,date(1950,6,1))['minor'][0] if i else '1950-06-01'
            events.append(names[S.index(r['minor' if i else 'major'][0])]+' '+day)
            t=r['minor'][2]
        self.assertEqual(sha256('|'.join(events).encode()).hexdigest(),digest)
 def test_time(self):
    b=dict(method='mean15',elapsed='58.25',total=F(3571,60))
    r=timing(66,balance=b,policy='repeat')
    self.assertEqual((r['birth_elapsed'],r['remaining']),(F(363,4),F(9,4)))
    self.assertEqual(timing(66,F(77,4),balance=b,policy='repeat')['major'][0],'Scorpio')
    self.assertEqual(timing(66,balance=dict(b,method='actual'))['birth_elapsed'],F(326700,3571))
    for change in (dict(total=0),dict(elapsed=-1),dict(elapsed=60),dict(elapsed=2),dict(method='x'),dict(total=64,elapsed=63)):
        with self.assertRaises(ValueError):timing(66,balance=dict(b,**change))
 def test_occurrences(self):
    checked=0
    for p in range(108):
        seq=fixture(p);rev=p//12%2
        direct=fixture((7-p)%12 if rev else p%12)
        moon=F(10*p,3);t=0
        initial=seq[::-8] if rev else seq[::8]
        for i,a in enumerate(seq):
            for k in range(9):
                r=timing(moon,t,policy='tutorial')
                j=(i+k)%9
                self.assertEqual((r['index'],r['minor_index'],r['minor_offset']),(i,j,k))
                self.assertEqual((direct[r['table_slot']-1],direct[r['minor_table_slot']-1]),(a,seq[j]))
                t+=F(Y[a-1]*Y[seq[j]-1],sum(Y[x-1] for x in seq))
                self.assertEqual(t,r['minor'][2])
                checked+=1
        r=timing(moon,t,policy='tutorial')
        self.assertEqual(r['natal_anchors'],tuple(S[x-1] for x in initial))
        self.assertNotEqual(r['active_anchors'],r['natal_anchors'])
        self.assertEqual((r['deha'],r['jiva']),r['natal_anchors'])
    self.assertEqual(checked,8748)
 def test_mishra(self):
    m=F(4281,60);x=dict.fromkeys(P,0);x['Moon']=m
    st=ChakraBitmap.build(0,x);t=F(6677,200)
    self.assertEqual(timing(m)['remaining'],F(1677,200))
    for sign_name,ref in [('Taurus','64.45'),('Gemini','64.49'),('Taurus','64.45')]:
        r=chart(st,m,t,policy='tutorial',natal=x)
        self.assertEqual((r['table_division'],r['table_slot'],r['index']),('Aquarius',1,8))
        self.assertEqual((r['minor'][0],r['evidence']['reverse_parallel'][0]),(sign_name,ref))
        self.assertIsNone(r['evidence']['ch49'])
        t=r['minor'][2]
    self.assertIsNone(chart(st,m,t)['evidence']['reverse_parallel'])
 def test_integration(self):
    a=calculate(dict(PAYLOAD,kala_policy='family'))
    b=calculate(dict(PAYLOAD,kala_policy='tutorial'))
    self.assertEqual(a['rings'],b['rings'])
    self.assertEqual(a['kalachakra']['vimshottari'],b['kalachakra']['vimshottari'])
    r=b['kalachakra']
    self.assertEqual(r['year_days'],360)
    self.assertEqual(r['elapsed_years']*360,a['kalachakra']['elapsed_years']*CIVIL_YEAR)
    self.assertIn('major',r['projected_dates'])
    x=dict.fromkeys(P,0);st=ChakraBitmap.build(0,x)
    for mode,mask in [('family',0),('tutorial',511)]:
        v=chart(st,0,100,policy=mode)
        self.assertEqual(v['rules']['anchors'][0]['bits'],mask)
 def test_specific_passages(self):
    self.assertTrue(timing(F(10,3),76)['sources']['special_102'])
    self.assertIsNone(timing(F(10,3),50)['sources']['special_102'])
    from kalachakra.rules import anchor_tags
    for mask in range(512):
        self.assertEqual(len(anchor_tags(mask)),(mask&461).bit_count())
 def test_grid_and_successors(self):
    for p in range(108):
        seq=fixture(p)
        k=(7-p)%12 if p//12%2 else p%12
        span=(100,85,83,86)[k%4]
        for u in range(200):
            r=timing(F(p*200+u,60),policy='tutorial')
            rem=F(u*span,200)
            for i,a in enumerate(seq):
                if rem<Y[a-1]:break
                rem-=Y[a-1]
            self.assertEqual((r['index'],r['remaining']),(i,Y[a-1]-rem))
        for mode in ('family','triad','star','zodiac','repeat'):
            t=span
            for i in range(9):
                r=timing(F(p*10,3),t,policy=mode)
                a=r['active_pada']-1
                d=a%12 if r['savya'] else (7-a)%12
                self.assertEqual((r['table_division'],r['table_slot'],r['major'][0]),
                    (S[d],i+1 if r['savya'] else 9-i,S[fixture(d)[i if r['savya'] else 8-i]-1]))
                t=r['major'][2]
