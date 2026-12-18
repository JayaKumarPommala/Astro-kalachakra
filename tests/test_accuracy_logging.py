import json, logging, unittest
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from kalachakra import accuracy_trace,timing,projected_dates,from_positions,P,F
from kalachakra.diagnostics import compare_boundary

class AccuracyLogging(unittest.TestCase):
    def test_comparison(self):
        birth=datetime.fromisoformat('1980-06-15T20:00:00+05:30')
        moon=(28+F(623813,1000000))*F(10,3)
        expected=timing(moon,100,policy='family')
        with self.assertLogs('kalachakra.accuracy',level='INFO') as logs,accuracy_trace() as trace:
            r=timing(moon,100,policy='family')
            self.assertEqual(r,expected)
            self.assertEqual(projected_dates(r,birth)['major'][1],'2089-01-26')
            v=compare_boundary(r,birth,-1,fraction_digits=6)
            self.assertEqual(v['seconds_to_midnight'],F('97.7976'))
            self.assertEqual(v['uncertainty_seconds'],F('1577.8476'))
            self.assertTrue(v['within_rounding_window'])
            self.assertFalse(compare_boundary(r,birth,-1,fraction_digits=8)['within_rounding_window'])
        self.assertTrue(all(json.loads(x.msg)['trace']==trace for x in logs.records))
        self.assertNotIn('1980-06-15',str(logs.output))
        self.assertEqual(logs.records[-1].levelno,logging.WARNING)

    def test_parallel(self):
        def one(i):
            with accuracy_trace() as trace:
                from_positions(0,dict.fromkeys(P,i),0)
                return trace
        with self.assertLogs('kalachakra.accuracy',level='INFO') as logs,ThreadPoolExecutor(4) as pool:
            traces=list(pool.map(one,range(40)))
        self.assertEqual(len(set(traces)),40)
        records=[json.loads(x.msg) for x in logs.records]
        for i,trace in enumerate(traces):
            events=[e for e in records if e['trace']==trace]
            self.assertEqual(sum(e['event']=='subdivision' for e in events),3)
            self.assertEqual(events[0]['birth_pada'],1+i*3//10)

    def test_failure(self):
        with self.assertLogs('kalachakra.accuracy',level='INFO') as logs:
            with self.assertRaises(ValueError):timing('private-input')
        self.assertNotIn('private-input',str(logs.output))
        self.assertEqual(json.loads(logs.records[0].msg)['error_type'],'ValueError')
        with self.assertNoLogs('kalachakra.accuracy',level='WARNING'):
            with self.assertRaises(ValueError):timing('private-input')

    def test_precision_window(self):
        birth=datetime.fromisoformat('1980-06-15T20:00:00+05:30')
        def calc(part, digits=None):
            moon=(28+F(part))*F(10,3)
            return projected_dates(timing(moon,100,policy='family'),birth,
                                   fraction_digits=digits)['major'][1]
        r=calc('0.623813',6)
        self.assertIsNone(r['date'])
        self.assertTrue(r['ambiguous'])
        self.assertEqual(r['earliest'],calc('0.6238130'))
        self.assertEqual(r['latest'],calc('0.6238129'))
        self.assertEqual(r['latest'],'2089-01-27')
        self.assertEqual(calc('0.62381300',8)['date'],'2089-01-26')
        self.assertEqual(calc('0.62381290',8)['date'],'2089-01-27')
        for invalid in (-1,31,True,1.5):
            with self.assertRaises(ValueError):calc('0.623813',invalid)
