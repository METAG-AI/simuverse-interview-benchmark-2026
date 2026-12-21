"""Protect the standalone worksheet and the scope of the public evidence."""
import csv
import json
from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
URL = "https://metag-ai.github.io/simuverse-interview-benchmark-2026/"


class Tags(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.tags = []
        self.feed(page)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def values(self, tag, key, **filters):
        return [a[key] for t, a in self.tags if t == tag and key in a
                and all(a.get(k) == v for k, v in filters.items())]


class WorksheetTests(unittest.TestCase):
    html = (ROOT / "docs/index.html").read_text(encoding="utf8")
    tags = Tags(html)

    def test_distinct_tool(self):
        self.assertEqual(self.tags.values("link", "href", rel="canonical"), [URL])
        self.assertEqual(self.tags.values("meta", "content", property="og:url"), [URL])
        data = json.loads(self.html.split('type="application/ld+json">')[1].split('</script>')[0])
        data = next(x for x in data["@graph"] if x["@type"] == "WebApplication")
        self.assertEqual(data["url"], URL)
        self.assertEqual(data["@type"], "WebApplication")
        self.assertIn('id="worksheet"', self.html)
        self.assertIn("@media print", self.html)
        self.assertIn("utm_source=github_pages", self.html)

    def test_sample_scope(self):
        with (ROOT / "data/benchmark_2026.csv").open(encoding="utf8") as f:
            rows = {r["metric"]: r for r in csv.DictReader(f)}
        interviews = rows["Job & Behavioral Interviews"]
        self.assertIn(f'{interviews["count"]} of {interviews["denominator"]}', self.html)
        for key in ["unclear_individual_ownership", "zero_numeric_proof_in_en_transcript"]:
            row = rows[key]
            self.assertIn(f'{row["count"]}/{row["denominator"]}', self.html)
        for phrase in ("Empirical Failure Rates", "lose leverage", "PASS:", "audible hedging"):
            self.assertNotIn(phrase, self.html)

    def test_local_draft(self):
        self.assertFalse(self.tags.values("script", "src"))
        self.assertFalse(self.tags.values("form", "action"))
        self.assertIn("connect-src 'none'", self.html)
        self.assertIn("form-action 'none'", self.html)
        self.assertNotIn("localStorage", self.html)
