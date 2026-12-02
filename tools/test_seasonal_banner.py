"""Regression tests for the profile seasonal selector."""
import tempfile
import unittest
from datetime import date
from pathlib import Path
from select_seasonal_banner import easter, season, render

HEADER = '<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg"/><img src="assets/banner-light.svg"/></picture></p>'
BODY = '\n\n# Unchanged\nΕλληνικά\nassets/banner-light.svg\n'

class SeasonalTests(unittest.TestCase):
    def test_calendar_boundaries(self):
        cases = {
            '2026-01-01':'christmas','2026-01-06':'christmas',
            '2026-01-07':'standard','2026-04-04':'standard',
            '2026-04-05':'easter','2026-04-12':'easter','2026-04-19':'easter',
            '2026-04-20':'standard','2026-05-31':'standard',
            '2026-06-01':'summer','2026-08-31':'summer',
            '2026-09-01':'standard','2026-11-30':'standard',
            '2026-12-01':'christmas','2026-12-31':'christmas',
            '2027-01-06':'christmas','2027-01-07':'standard',
        }
        for day, expected in cases.items():
            with self.subTest(day=day):
                self.assertEqual(season(date.fromisoformat(day)), expected)

    def test_easter(self):
        for year, day in [(2024,'2024-05-05'),(2025,'2025-04-20'),
                          (2026,'2026-04-12'),(2027,'2027-05-02'),
                          (2028,'2028-04-16')]:
            self.assertEqual(easter(year), date.fromisoformat(day))

    def test_render_all_seasons_and_idempotence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for base in ['assets/banner','assets/seasonal/christmas','assets/seasonal/easter','assets/seasonal/summer']:
                for mode in ['dark','light']:
                    path = root / (base + '-' + mode + '.svg')
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.touch()
            current = HEADER + BODY
            for day, base in [('2026-12-01','assets/seasonal/christmas'),
                              ('2026-01-07','assets/banner'),
                              ('2026-04-12','assets/seasonal/easter'),
                              ('2026-06-01','assets/seasonal/summer')]:
                today = date.fromisoformat(day)
                current = render(current, today, root)
                self.assertEqual(current, HEADER.replace('assets/banner',base) + BODY)
                self.assertEqual(render(current,today,root), current)
            with self.assertRaises(RuntimeError):
                render(HEADER.replace('assets/banner-light.svg','bad.svg',1)+BODY,date(2026,1,7),root)
            (root/'assets/banner-dark.svg').unlink()
            with self.assertRaises(FileNotFoundError):
                render(HEADER+BODY,date(2026,1,7),root)

if __name__ == '__main__':
    unittest.main()
