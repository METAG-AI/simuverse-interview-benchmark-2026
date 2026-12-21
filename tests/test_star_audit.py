from __future__ import annotations

import csv
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from star_audit import audit_answer  # noqa: E402


class TestStarAudit(unittest.TestCase):
    def test_strong_answer_passes_all_checks(self) -> None:
        answer = (
            "Before our Q4 billing migration, checkout latency spiked to 4.2 seconds and threatened "
            "$180k in weekend conversion volume. I profiled our Postgres write locks, isolated synchronous "
            "webhook logging as the bottleneck, and rejected a quick cache workaround because stale retries "
            "risked double-billing. Instead, I moved webhook emission onto an async dead-letter worker with "
            "idempotency keys in 6 hours. I cut P95 latency to 310ms, kept error rates under 0.05%, and "
            "documented the runbook for my 5-engineer payments squad."
        )
        res = audit_answer(answer)
        self.assertTrue(res["passed"], f"Expected clean pass, got flags: {res['flags']}")
        self.assertGreater(res["i_count"], res["we_count"])
        self.assertGreaterEqual(res["numeric_proof_count"], 4)
        self.assertEqual(res["hedges"], [])
        self.assertTrue(25 <= res["estimated_seconds_140wpm"] <= 75)

    def test_weak_hedged_we_answer_triggers_flags(self) -> None:
        answer = "We kind of helped our team maybe improve onboarding, and basically we felt it went pretty well."
        res = audit_answer(answer)
        self.assertFalse(res["passed"])
        joined = " ".join(res["flags"])
        self.assertIn("OWNERSHIP_RISK", joined)
        self.assertIn("MISSING_NUMBERS", joined)
        self.assertIn("UNDER_EXPLAINED", joined)
        self.assertIn("HEDGING_FOUND", joined)
        self.assertIn("kind of", res["hedges"])
        self.assertIn("maybe", res["hedges"])

    def test_cli_positional_and_text_flag_and_strict_mode(self) -> None:
        sample = "We maybe worked on a project."
        p1 = subprocess.run(
            [sys.executable, str(ROOT / "star_audit.py"), sample],
            capture_output=True,
            text=True,
            check=True,
        )
        d1 = json.loads(p1.stdout)
        self.assertFalse(d1["passed"])

        p2 = subprocess.run(
            [sys.executable, str(ROOT / "star_audit.py"), "--text", sample, "--strict"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(p2.returncode, 1)
        self.assertEqual(json.loads(p2.stdout)["words"], d1["words"])

    def test_cli_stdin(self) -> None:
        p = subprocess.run(
            [sys.executable, str(ROOT / "star_audit.py")],
            input="I cut API latency by 40% in 2 weeks.",
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(p.stdout)
        self.assertEqual(data["i_count"], 1)
        self.assertGreaterEqual(data["numeric_proof_count"], 2)

    def test_dataset_csv_and_json_integrity(self) -> None:
        csv_path = ROOT / "data" / "benchmark_2026.csv"
        json_path = ROOT / "data" / "benchmark_2026.json"
        self.assertTrue(csv_path.exists())
        self.assertTrue(json_path.exists())

        with csv_path.open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 14)
        for row in rows:
            cnt = int(row["count"])
            den = int(row["denominator"])
            pct = float(row["percent"])
            self.assertGreater(den, 0)
            self.assertAlmostEqual(pct, round(cnt / den * 100.0, 1), places=1)

        obj = json.loads(json_path.read_text(encoding="utf-8"))
        self.assertEqual(obj["sample"]["completed_reports"], 963)
        self.assertEqual(obj["sample"]["unique_participants"], 334)
        self.assertEqual(obj["sample"]["parsed_transcripts"], 901)
        self.assertEqual(obj["sample"]["substantive_english_transcripts_ge_15w"], 560)

    def test_packaging_and_github_pages_demo_integrity(self) -> None:
        pyproject = ROOT / "pyproject.toml"
        demo = ROOT / "docs" / "index.html"
        self.assertTrue(pyproject.exists())
        self.assertTrue(demo.exists())
        self.assertIn('star-audit = "star_audit:main"', pyproject.read_text(encoding="utf-8"))
        html = demo.read_text(encoding="utf-8")
        start = html.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
        end = html.index("</script>", start)
        ld = json.loads(html[start:end])
        types = {node["@type"] for node in ld["@graph"]}
        self.assertEqual(types, {"WebApplication", "Dataset"})


if __name__ == "__main__":
    unittest.main()
