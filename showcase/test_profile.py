"""Offline checks for source parsing, metric definitions and generated output."""
from datetime import date, timedelta
import json
import re
from unittest import TestCase
from unittest.mock import patch
from xml.etree import ElementTree

import build
import metrics


class DataTests(TestCase):
    def test_streak_is_consecutive_days(self):
        self.assertEqual(metrics.streak([0, 3, 6, 0, 7, 2, 1]), 3)
        self.assertEqual(metrics.streak([0] * 365), 0)
        self.assertEqual(metrics.streak([3] * 365), 365)

    def test_calendar_uses_dates_and_ignores_extra_days(self):
        first = date(2024, 2, 28)
        cells = [f'<td id="k{i}" data-date="{first + timedelta(days=i)}"></td>' for i in reversed(range(366))]
        tips = [f'<tool-tip for="k{i}">No contributions on this date</tool-tip>' for i in range(364)]
        tips += ['<tool-tip for="k364">1 contribution</tool-tip>', '<tool-tip for="k365">1,000 contributions</tool-tip>']
        data = metrics.calendar_data("".join(cells + tips))
        self.assertEqual(data, {"start": "2024-02-29", "days": [0]*363+[1, 1000]})

    def test_incomplete_refresh_fails(self):
        with self.assertRaises(ValueError):
            metrics.calendar_data("<table></table>")
        with patch("metrics.fetch", return_value='{"incomplete_results":true}'), self.assertRaises(ValueError):
            metrics.pull_data()

    def test_pull_requests_are_external_and_grouped_by_repo(self):
        def sample(repo, number):
            return dict(user=dict(login=metrics.LOGIN), pull_request=dict(merged_at="2026-11-01"),
                        html_url=f"https://github.com/{repo}/pull/{number}")
        result = {"items":[sample("a/b", 2), sample("a/b", 3), sample("b/b", 8)], "total_count":3}
        with patch("metrics.fetch", return_value=json.dumps(result)):
            self.assertEqual(metrics.pull_data(), {"merged":3, "repos":2})
        result["items"][0] = sample(metrics.LOGIN + "/example", 9)
        with patch("metrics.fetch", return_value=json.dumps(result)), self.assertRaises(ValueError):
            metrics.pull_data()

    def test_reject_mixed_npm_periods(self):
        result = {k: dict(package=k, start="2026-11-01", end="2026-11-30", downloads=42)
                  for k in metrics.PACKAGES}
        self.assertEqual(metrics.downloads(result)["packages"]["claim-once"], 42)
        result["claim-once"]["start"] = "2026-10-31"
        with self.assertRaises(ValueError):
            metrics.downloads(result)

    def test_daily_total_and_dates_must_match(self):
        values = [dict(day=str(date(2026, 11, 1)+timedelta(days=i)), downloads=i) for i in range(30)]
        npm = dict(packages={"claim-once":sum(range(30))}, start="2026-11-01")
        data = dict(package="claim-once", downloads=values)
        self.assertEqual(metrics.verify_history(npm, data), list(range(30)))
        values[0]["downloads"] = 1
        with self.assertRaises(ValueError):
            metrics.verify_history(npm, data)
        values[0]["downloads"] = 0
        values[0]["day"] = "2026-12-01"
        with self.assertRaises(ValueError):
            metrics.verify_history(npm, data)


class ProfileTests(TestCase):
    def setUp(self):
        self.readme = build.README.read_text()
        self.data = json.loads(build.STATS.read_text())

    def test_snapshot(self):
        self.assertEqual(len(self.data["github"]["days"]), 365)
        npm = self.data["npm"]
        for name in metrics.PACKAGES:
            self.assertEqual(len(npm["daily"][name]), 30)
            self.assertEqual(sum(npm["daily"][name]), npm["packages"][name])

    def test_preserve_handwritten_sections_and_require_markers(self):
        custom = self.readme + "\nA new link\n"
        self.assertEqual(build.render(custom, self.data), custom)
        with self.assertRaises(ValueError):
            build.render(self.readme.replace("<!-- profile:npm -->",""), self.data)

    def test_all_linked_images_are_local_and_valid(self):
        urls = re.findall(r'(?:src|srcset)="([^"]+)"', self.readme)
        self.assertEqual(len(urls), 4*4 + 2*(len(build.PROJECTS)+len(metrics.PACKAGES)))
        self.assertEqual(len(set(urls)), len(urls))
        self.assertEqual(self.readme.count("<picture>"), self.readme.count(' alt="'))
        for url in urls:
            self.assertTrue(url.startswith("./assets/profile/"))
            src = (build.art.ROOT / url).read_text()
            self.assertNotIn("<script", src)
            self.assertNotIn("href=", src)
            self.assertTrue(ElementTree.fromstring(src).tag.endswith("}svg"))
