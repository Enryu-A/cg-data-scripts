import unittest

from date_flagger import flagged_dates


class DateFlaggerTest(unittest.TestCase):
    def test_abbreviation_with_matching_publication_year(self):
        short = ['P577', '+0012-00-00T00:00:00Z', 9]
        full = ['P577', '+2012-00-00T00:00:00Z', 9]
        for claims in ([short, full], [full, short]):
            self.assertEqual(list(flagged_dates(claims)), [short[1]])

    def test_unrelated_dates(self):
        claims = [
            ['P569', '+0012-00-00T00:00:00Z', 9],
            ['P577', '+2012-00-00T00:00:00Z', 9],
            ['P577', '-0012-00-00T00:00:00Z', 9],
            ['P577', '+0012-00-00T00:00:00Z', 8],
            ['P577', '+0013-00-00T00:00:00Z', 9],
        ]
        self.assertEqual(list(flagged_dates(claims)), [])

    def test_month_day(self):
        date = '+0013-05-00T00:00:00Z'
        self.assertEqual(list(flagged_dates([['P577', date, 10]])), [date])
