import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'scripts'))
from download import annual_url

ROOT = 'https://portal.cisjr.cz/pub/draha/celostatni/szdc/2027/'


class AnnualURLTest(unittest.TestCase):
    def test_lowercase_extension(self):
        urls = [ROOT + '2026-12/', ROOT + 'JR2027.zip']
        self.assertEqual(annual_url(urls, ROOT, 2027), ROOT + 'JR2027.zip')

    def test_uppercase_extension_as_published_for_2027(self):
        urls = [ROOT + '2026-12/', ROOT + 'JR2027.ZIP']
        self.assertEqual(annual_url(urls, ROOT, 2027), ROOT + 'JR2027.ZIP')

    def test_other_year_or_missing(self):
        self.assertIsNone(annual_url([ROOT + 'JR2026.zip'], ROOT, 2027))
        self.assertIsNone(annual_url([ROOT + '2026-12/'], ROOT, 2027))

    def test_ambiguous_listing_fails_closed(self):
        self.assertIsNone(annual_url([ROOT + 'JR2027.zip', ROOT + 'JR2027.ZIP'], ROOT, 2027))


if __name__ == '__main__':
    unittest.main()
