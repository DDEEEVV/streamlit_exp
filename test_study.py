import unittest
import study


class StudyTests(unittest.TestCase):
    def test_report(self):
        import report
        rows = study.analyze()
        report.validate(rows)
        self.assertGreater(len(rows), 0)

    def test_monthly_totals(self):
        self.assertEqual(sum(int(r['cases']) for r in study.monthly()),sum(r[1] for r in study.analyze()))
