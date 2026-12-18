from unittest import TestCase
from fractions import Fraction as F
from kalachakra import timing,chart,S,P,years,at,row,total
from kalachakra.detail import children,subdivisions,compare,parallels
from kalachakra.rules import anchor_reading
from chakra_bitmap import ChakraBitmap
from test_gati import fixture,Y
from test_kala_verified import PAYLOAD
from integrated_app import calculate

class Detail(TestCase):
 def test_subdivisions(self):
    count=0
    for p in range(108):
        w=row(p)
        for i in range(9):
            period=years(at(w,i))
            seq=list(children(w,i,F(0),F(period),total(w)))
            self.assertEqual((seq[0][2],seq[-1][3]),(0,period))
            for j,(idx,name,start,end) in enumerate(seq):
                self.assertEqual(name,S[fixture(p)[(i+j)%9]-1])
                self.assertTrue(start<end)
                if j:self.assertEqual(start,seq[j-1][3])
                r=dict(minor=(name,start,end),minor_index=idx,row_bits=w,row_years=total(w))
                for t in (start,end-F(1,10**14)):
                    path=list(subdivisions(dict(r,elapsed_years=t)))
                    self.assertEqual(len(path),3)
                    lo,hi=start,end
                    for v in path:
                        self.assertTrue(lo<=v['start']<=t<v['end']<=hi)
                        self.assertEqual(v['end']-v['start'],(hi-lo)*F(years(S.index(v['sign'])),total(w)))
                        lo,hi=v['start'],v['end']
                count+=1
    self.assertEqual(count,8748)
 def test_policy_preview(self):
    for p in range(108):
        m=F(10*p,3)
        r=timing(m)
        c=compare(r)
        self.assertEqual(c['at_year'],total(row(p)))
        for policy,v in c['options'].items():
            actual=timing(m,c['at_year'],policy=policy)
            self.assertEqual((v['pada'],v['first'],v['entry']),(actual['active_pada'],actual['major'][0],actual['entry']))
            self.assertEqual(v['second'],timing(m,actual['major'][2],policy=policy)['major'][0])
 def test_repeated(self):
    found=set()
    for p in range(108):
        seq=fixture(p)
        for i,x in enumerate(seq):
            if seq.index(x)==i:continue
            found.add(S[x-1])
            self.assertNotEqual(seq[(i+1)%9],seq[(seq.index(x)+1)%9])
    self.assertEqual(found,{'Aries','Taurus','Scorpio','Libra'})
 def test_tables(self):
    missing=[0,0]
    for p in range(24):
        m=F(p*10,3)
        x=dict.fromkeys(P,0);x['Moon']=m
        state=ChakraBitmap.build(0,x)
        t=0
        for i in range(9):
            r=chart(state,m,t,natal=x)
            v=r['detail']['table']
            self.assertEqual(v['slot'],i+1 if p<12 else 9-i)
            self.assertEqual(r['evidence']['ch49'] is None,p>=12)
            if v['ch64'][1] is None:
                self.assertEqual((v['division'],r['evidence']['minor_lord']),('Capricorn','Sun'))
                missing[p//12]+=1
            if v['saturn_variants']:self.assertEqual(len(v['saturn_variants']),2)
            t=r['major'][2]
    self.assertEqual(missing,[1,1])
 def test_anchor_and_yoga(self):
    for angle,expected in [(0,'unassessed'),(180,'unassessed'),(60,'waxing'),(220,'waning proxy')]:
        a=anchor_reading(2,0,0,2,dict(Sun=0,Moon=angle))
        self.assertEqual(a['diminished_moon'],expected)
    v=calculate(dict(PAYLOAD,kala_policy='tutorial'))
    self.assertEqual(v['kalachakra']['detail']['yoga_context']['qualified'],v['classical8']['yoga'])
 def test_published_rotations(self):
    # Derived offsets from complete 5+4 event lines in the tutorial.
    # Source line, numeric sequence, day deltas from each first listed date.
    examples=[[774,"4678CBA35",[0,1867,2668,4091,4713,5603,5959,6314,7115]],
              [793,"54678CBA3",[0,105,550,741,1080,1228,1440,1524,1609]],
              [820,"123456789",[0,176,579,806,1335,1461,1688,2091,2268]],
              [824,"234567891",[0,921,1440,2649,2937,3456,4377,4781,5357]],
              [1350,"123549ABC",[0,205,674,938,1085,1700,1993,2110,2227]],
              [919,"4678CBA35",[0,1867,2668,4091,4714,5603,5959,6315,7115]],
              [916,"54678CBA3",[0,106,550,741,1080,1228,1440,1524,1609]],
              [943,"54678CBA3",[0,106,551,742,1080,1229,1440,1525,1610]],
              [965,"3219AB654",[0,344,953,1220,1601,1754,1906,2249,2440]],
              [968,"219AB6543",[0,1085,1559,2237,2508,2779,3389,3728,5151]],
              [993,"321CBA912",[0,352,976,1250,1640,1796,1952,2343,2616]],
              [1016,"453ABC876",[0,1868,2313,3113,3469,3825,4714,5337,6760]],
              [1037,"789ABC456",[0,1072,1540,2210,2478,2746,3416,4822,5157]],
              [1182,"456789ABC",[0,1846,2285,3076,4483,5098,5977,6329,6681]],
              [1141,"CBA912321",[0,434,608,781,1215,1518,2212,2603,3297]],
              [1145,"BA912321C",[0,70,139,313,434,712,868,1145,1267]],
              [1149,"A912321CB",[0,70,243,365,642,798,1076,1197,1371]],
              [1152,"912321CBA",[0,434,738,1432,1822,2516,2820,3253,3427]],
              [1202,"9123456BA",[0,424,720,1398,1779,2668,2880,3261,3431]],
              [1225,"54678C123",[0,90,468,630,918,1044,1224,1350,1638]],
              [1249,"BC876453A",[0,68,237,356,627,780,1135,1220,1373]],
              [1272,"C123219AB",[0,434,737,1431,1822,2516,2819,3253,3426]],
              [1275,"123219ABC",[0,212,698,971,1457,1670,1973,2095,2216]],
              [1299,"432198765",[0,1587,2268,3477,4007,4763,5292,6501,7182]],
              [1302,"321987654",[0,291,810,1037,1361,1587,2106,2397,2559]],
              [1347,"C123549AB",[0,419,712,1382,1759,1968,2847,3265,3433]],
              [1372,"CBA987678",[0,433,607,780,1214,1518,2212,2602,3296]],
              [1481,"BC876789A",[0,70,243,365,642,798,1076,1197,1371]],
              [1519,"234567891",[0,922,1440,2650,2938,3456,4378,4781,5357]]]
    self.assertEqual(len(examples),29)
    self.assertEqual(len({e[1] for e in examples}),25)
    for line,code,days in examples:
        signs=tuple(int(x,16) for x in code)
        candidates=[(p,i) for p in range(24) for i in range(9) if (fixture(p)*2)[i:i+9]==signs]
        self.assertTrue(candidates,line)
        if line==1275:
            self.assertTrue(all(fixture(p).index(1)<i for p,i in candidates))
        for p,i in candidates:
            w=row(p)
            offsets=[start*360-day for (_,_,start,_),day in zip(
                children(w,i,F(0),F(Y[signs[0]-1]),total(w)),days)]
            # A single unknown within-day start phase must fit all nine dates.
            self.assertLess(max(offsets)-min(offsets),1,line)
