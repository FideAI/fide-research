"""Run from the repository root with python3 -B -m unittest discover -s tests."""
from math import log
from pathlib import Path
import unittest
from fractions import Fraction as F

from research.examples.measurement_example import FIRST, brier, joint, log_loss
from research.examples.notice_review import (
    DISPATCHES, PAUSES, assess_pause, dispatch_count, retest, scoped_counts,
)


class MeasurementTests(unittest.TestCase):
    def test_one_reading_and_perfect_information(self):
        # Copy or independent fair coin gives .35/.65 forecasts.
        self.assertEqual(brier(FIRST, F(1)), F(35, 100) * F(65, 100))
        self.assertEqual(brier(F(1, 2)), F(35, 100) * F(65, 100))
        self.assertEqual(brier(F(1)), F(4, 25))

    def test_independent_forecasts(self):
        # Equal 75% signals agree with probability 5/8. Given agreement the
        # implied delegation forecast is .26 or .74. Disagreement gives .5.
        expected = F(5, 8)*F(26, 100)*F(74, 100) + F(3, 8)*F(1, 4)
        self.assertEqual(brier(FIRST), expected)
        # With a 90% second signal, agreement has mass .70 and conditional
        # forecasts .221428... or its complement. Disagreement gives .35/.65.
        precise = F(7, 10)*F(31, 140)*F(109, 140) + F(3, 10)*F(35, 100)*F(65, 100)
        self.assertEqual(brier(F(9, 10)), precise)
        self.assertLess(precise, expected)

    def test_partial_copy_at_fixed_precision(self):
        halfway = brier(FIRST, F(1, 2))
        self.assertLess(brier(FIRST), halfway)
        self.assertLess(halfway, brier(FIRST, F(1)))

    def test_hand_calculated_three_choice_loss(self):
        # With an exact copy of the first signal, P(low | low signal) = .75.
        # Mix the two action vectors by hand under each possible reply.
        low = (.65, .20, .15)
        high = (.35, .30, .35)
        expected = -sum(p * log(p) for p in low + high) / 2
        self.assertAlmostEqual(log_loss(FIRST, F(1)), expected)
        self.assertLess(log_loss(F(9, 10)), log_loss(FIRST))
        self.assertLess(log_loss(FIRST), log_loss(FIRST, F(1, 2)))

    def test_hidden_caution_preserves_mass_and_takeover(self):
        for share in (0, F(1, 2), 1):
            for rating in (False, True):
                law = joint(FIRST, diversion=share, measure_caution=rating)
                self.assertTrue(all(x >= 0 for row in law.values() for x in row))
                self.assertEqual(sum(map(sum, law.values())), 1)
                self.assertEqual(sum(row[2] for row in law.values()), F(1, 4))
                self.assertEqual(sum(row[0] for row in law.values()), F(1, 2) - share * F(1, 4))

    def test_caution_signal_can_lose_or_win(self):
        for share, wins in [(F(1, 2), False), (1, True)]:
            repeat = log_loss(FIRST, diversion=share)
            rating = log_loss(FIRST, diversion=share, measure_caution=True)
            self.assertTrue(rating < repeat if wins else rating > repeat)

    def test_worked_tables_match_the_calculation(self):
        root = Path(__file__).resolve().parents[1]
        page = (root / 'research/human-judgment-and-delegated-authority.md').read_text()
        for accuracy, copy in [(FIRST, 1), (FIRST, F(1, 2)), (FIRST, 0), (F(9, 10), 0)]:
            row = f"| {log_loss(accuracy, copy):.6f} | {float(brier(accuracy, copy)):.6f} |"
            expected = 2 if accuracy == FIRST and copy == 0 else 1
            self.assertEqual(page.count(row), expected)
        for share in (F(1, 2), 1):
            repeat = log_loss(FIRST, diversion=share)
            rating = log_loss(FIRST, diversion=share, measure_caution=True)
            self.assertIn(f"| {repeat:.6f} | {rating:.6f} |", page)

    def test_invalid_measurement_law(self):
        for a, p in [(-1, 0), (2, 0), (1, -1), (1, 2)]:
            with self.assertRaises(ValueError):
                brier(a, p)
        with self.assertRaises(ValueError):
            log_loss(FIRST, diversion=2)


class NoticeTests(unittest.TestCase):
    def test_dispatch_rules(self):
        for recheck, dedup, expected in [
            (False, False, [1, 1, 2, 2, 1]),
            (True, False, [1, 0, 1, 2, 1]),
            (True, True, [1, 0, 1, 1, 1]),
        ]:
            counts = [dispatch_count(row, recheck=recheck, deduplicate=dedup)
                      for row in DISPATCHES]
            self.assertEqual(counts, expected)
        self.assertIsNone(DISPATCHES[-1].received)

    def test_boundary_and_hidden_outcome(self):
        for receipt in [0, 1, None]:
            row = DISPATCHES[0]._replace(withdrawn=4, received=receipt)
            self.assertEqual(dispatch_count(row, recheck=True, deduplicate=True), 0)
            self.assertEqual(dispatch_count(row, recheck=False, deduplicate=True), 1)

    def test_withdrawal_is_scoped_to_its_destination(self):
        both = {'A': DISPATCHES[1], 'B': DISPATCHES[3]}
        self.assertEqual(scoped_counts(both, stop_every_list=False), {'A': 0, 'B': 1})
        self.assertEqual(scoped_counts(both, stop_every_list=True), {'A': 0, 'B': 0})

    def test_one_failed_condition_settles_the_combined_claim(self):
        unknown = PAUSES[2]
        for key, value in [('paused', 5), ('blocked', False), ('receipts', (9,))]:
            self.assertEqual(assess_pause(unknown._replace(**{key: value})), 'contradicted')
        boundary = PAUSES[0]._replace(paused=4, receipts=())
        self.assertEqual(assess_pause(boundary), 'supported')
        self.assertEqual(assess_pause(boundary._replace(receipts=None)), 'unresolved')

    def test_retest_guidance_does_not_change_historical_evidence(self):
        self.assertEqual(retest('supported', change='typeface'), retest('supported', change='none'))
        self.assertIn('changed gate', retest('supported', change='gate'))
        self.assertIn('revise expected', retest('supported', change='policy'))
        self.assertIn('hold', retest('contradicted', change='none'))
        self.assertIn('current behavior only', retest('unresolved', change='none'))
        with self.assertRaises(ValueError):
            retest('supported', change='unknown')

    def test_verdicts_and_missing_evidence(self):
        self.assertEqual(list(map(assess_pause, PAUSES)),
                         ['supported', 'contradicted', 'unresolved', 'supported'])
        a = PAUSES[0]
        for key in ['paused', 'blocked', 'receipts']:
            self.assertEqual(assess_pause(a._replace(**{key: None})), 'unresolved')
        self.assertEqual(assess_pause(a._replace(receipts=(4, 12))), 'contradicted')
        self.assertEqual(assess_pause(a._replace(receipts=(10,))), 'supported')


if __name__ == '__main__':
    unittest.main()
