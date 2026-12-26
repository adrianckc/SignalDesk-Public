import unittest
from coverage import compare, load


class CoverageTests(unittest.TestCase):
    def test_all(self):
        self.assertEqual(compare(load()), dict(total=392, before=59, after=283,
                                               added=224, lost=0, pending=109))

    def test_sources(self):
        for source, expected in [('HKCERT', (197, 18, 140)), ('GovCERT.HK', (195, 41, 143))]:
            results = compare(row for row in load() if row[0] == source)
            self.assertEqual(tuple(results[k] for k in ('total', 'before', 'after')), expected)

    def test_regression(self):
        row = ['HKCERT', '1', '1', '0']
        self.assertEqual(compare([row])['lost'], 1)
        self.assertEqual(compare([row])['pending'], 1)

    def test_missing(self):
        for rows in ([], [['HKCERT','1','1','']], [['GovCERT.HK','2','0']]):
            with self.assertRaises(ValueError):
                compare(rows)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            compare([['HKCERT','1','0','1']] * 2)

    def test_source(self):
        with self.assertRaises(ValueError):
            compare([['Unknown', '1', '0', '1']])
