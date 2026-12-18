import json, subprocess, sys, unittest
from fractions import Fraction as F
from kalachakra import timing, from_positions, P, row, total, S, at, years

class FamilyDefault(unittest.TestCase):
    def test_all_joins(self):
        # Family pattern A B A C D D, first slots of partner rows B A B D C C.
        for p in range(108):
            m=F(p*10,3)
            t=total(row(p))
            r=timing(m,t)
            self.assertEqual(r,timing(m,t,policy='family'))
            self.assertEqual(r['year_days'],F('365.2425'))
            expected=p+1 if p%4!=3 else (4,0,4,16,12,12)[(p//4)%6]
            self.assertEqual(r['row_bits'],row(expected))
            self.assertEqual(r['savya'],p//12%2==0)
            if p%4==3:self.assertEqual(r['entry'],'simhavalokana')
            self.assertEqual(timing(m,708)['row_bits'],row(p))
            self.assertEqual(timing(m,t,policy='zodiac')['active_pada'],(p+1)%108+1)
    def test_after_transition(self):
        count=0
        for p in range(108):
            m=F(p*10,3)
            t=F(total(row(p)))
            w=timing(m,t)['row_bits']
            for i in range(9):
                length=years(at(w,i))
                end=t+length
                for k in range(9):
                    j=(i+k)%9
                    stop=t+F(length*years(at(w,j)),total(w))
                    r=timing(m,t)
                    self.assertEqual((r['index'],r['minor_index'],r['minor']),(i,j,(S[at(w,j)],t,stop)))
                    count+=1
                    t=stop
                self.assertEqual(t,end)
        self.assertEqual(count,8748)
    def test_cli_and_chart(self):
        x=dict.fromkeys(P,0)
        self.assertEqual(from_positions(0,x,354)['policy'],'family')
        cmd=[sys.executable,'-m','kalachakra','--moon','110/3','--elapsed','86']
        self.assertEqual(json.loads(subprocess.check_output(cmd))['major'][0],'Scorpio')
        self.assertEqual(json.loads(subprocess.check_output(cmd+['--policy','zodiac']))['major'][0],'Sagittarius')
