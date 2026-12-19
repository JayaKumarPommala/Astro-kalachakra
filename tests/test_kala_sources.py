"""Controls derived from printed tables and commentary, not manuscript readings."""
from fractions import Fraction as F
from unittest import TestCase

from kalachakra import timing
from kalachakra.detail import subdivisions


class SourceExamples(TestCase):
    def check_sequence(self, moon, start, names, weights, parent, span):
        t = start
        for slot, (name, weight) in enumerate(zip(names.split(), weights, strict=True)):
            r = timing(moon, t)
            self.assertEqual(r['row_years'], span)
            self.assertEqual(r['minor_offset'], slot)
            stop = t + F(parent * weight, span)
            self.assertEqual(r['minor'], (name, t, stop))
            t = stop
        self.assertEqual(t, start + parent)

    def test_subodhini_386_fourth_table(self):
        # Last major sign of the forward Aries formula.
        self.check_sequence(0, F(90),
            'Sagittarius Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio',
            [10,7,16,9,21,5,9,16,7], 10, 100)

    def test_subodhini_416_last_table(self):
        # Mrigashirsha 4 is an instance of this reverse formula.
        self.check_sequence(F(190,3), F(93),
            'Aries Sagittarius Scorpio Libra Virgo Leo Cancer Gemini Taurus',
            [7,10,7,16,9,5,21,9,16], 7, 100)

    def test_jataka_parijata_17_comment_on_105(self):
        # Sravana 2, printed p. 1001. Sign names reconstructed from sign
        # numbers. The extracted text corrupts some names in this passage.
        moon = 284 + F(29,60) + F(39,3600)
        r = timing(moon)
        self.assertEqual(r['birth_pada'], 86)
        self.assertEqual(r['birth_elapsed'], F('28.90475'))
        self.assertEqual(r['major'][0], 'Scorpio')
        self.assertEqual(r['major'][2], F('3.09525'))
        self.check_sequence(moon, F('3.09525'),
            'Pisces Aquarius Capricorn Sagittarius Scorpio Libra Virgo Libra Scorpio',
            [10,4,4,10,7,16,9,16,7], 10, 83)

    def test_non_initial_finer_weights(self):
        # Calculated control for 17.109–110. Rotation is an implementation
        # assumption. Choose different weights at three successive depths.
        minor = F(49,100)
        third = minor * F(16,100)
        fourth = third * F(9,100)
        t = minor * F(7,100) + third * F(16,100)
        a, b, _ = subdivisions(timing(0, t))
        self.assertEqual((a['sign'], a['end']-a['start']), ('Taurus', third))
        self.assertEqual((b['sign'], b['start'], b['end']-b['start']),
                         ('Gemini', t, fourth))
