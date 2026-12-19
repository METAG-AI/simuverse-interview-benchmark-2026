#!/usr/bin/env python3
"""Zero-dependency CLI & library to audit spoken STAR behavioral interview answers.

Checks estimated spoken duration (140 WPM), 'I' vs. 'We' ownership ratio,
numeric proof points, and hedging softeners against Simuverse's 2026 N=963 benchmark.

Interactive web version (no sign-up): https://simuverse.ai/tools/star-answer-builder/
Full 2026 empirical study (N=963):   https://simuverse.ai/research/ai-mock-interview-benchmark-2026/
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HEDGES = re.compile(
    r"\b(kind of|sort of|maybe|basically|probably|just|pretty|hopefully|i guess|um|uh)\b",
    re.I,
)
WORD_RE = re.compile(r"[A-Za-z0-9'%$-]+")
I_RE = re.compile(r"\b(i|my|me|i'd|i've|i'm|myself)\b", re.I)
WE_RE = re.compile(r"\b(we|our|us|we're|we've|ourselves)\b", re.I)
NUM_RE = re.compile(r"\d[\d.,%$kKmMbB]*")


def audit_answer(text: str) -> dict:
    """Audit a spoken behavioral interview answer against N=963 failure modes."""
    cleaned = text.strip()
    words = WORD_RE.findall(cleaned)
    wc = len(words)
    secs = round(wc / 2.33)  # ~140 WPM calm spoken interview pace
    i_cnt = len(I_RE.findall(cleaned))
    we_cnt = len(WE_RE.findall(cleaned))
    nums = NUM_RE.findall(cleaned)
    hedges = sorted({m.group(0).lower() for m in HEDGES.finditer(cleaned)})

    flags: list[str] = []
    if i_cnt <= we_cnt:
        flags.append(
            "OWNERSHIP_RISK: 'We' >= 'I' (50.7% of mock interviews lose leverage on unclear individual ownership)."
        )
    if not nums:
        flags.append(
            "MISSING_NUMBERS: Zero concrete numeric proof points (40.4% of EN answers omit all numbers)."
        )
    if secs > 75:
        flags.append(f"RAMBLE_RISK: ~{secs}s at 140 WPM (target 35-65s before the first follow-up).")
    elif secs < 25:
        flags.append(f"UNDER_EXPLAINED: ~{secs}s at 140 WPM (add one rejected tradeoff or measurable result).")
    if hedges:
        flags.append(f"HEDGING_FOUND: {', '.join(hedges)} (23.6% of EN transcripts soften claims audibly).")

    return {
        "words": wc,
        "estimated_seconds_140wpm": secs,
        "i_count": i_cnt,
        "we_count": we_cnt,
        "numeric_proof_count": len(nums),
        "hedges": hedges,
        "passed": len(flags) == 0,
        "flags": flags or ["PASS: Strong ownership, concrete metrics, and crisp spoken pacing."],
        "benchmark_url": "https://simuverse.ai/research/ai-mock-interview-benchmark-2026/",
    }


def _parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        prog="star_audit.py",
        description="Offline STAR behavioral interview answer auditor benchmarked against N=963 live AI voice calls.",
    )
    p.add_argument("answer", nargs="*", help="Spoken STAR answer text (positional).")
    p.add_argument("--text", "-t", default="", help="Spoken STAR answer text (flag).")
    p.add_argument("--file", "-f", type=Path, help="Path to a UTF-8 text file containing your STAR answer.")
    p.add_argument(
        "--strict",
        action="store_true",
        help="Exit with status code 1 if any benchmark failure flag is triggered.",
    )
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(sys.argv[1:] if argv is None else argv)
    if args.file is not None:
        text = args.file.read_text(encoding="utf-8").strip()
    elif args.text:
        text = args.text.strip()
    elif args.answer:
        text = " ".join(args.answer).strip()
    elif not sys.stdin.isatty():
        text = sys.stdin.read().strip()
    else:
        text = ""

    if not text:
        print(
            'Usage: python3 star_audit.py "Your spoken STAR answer..."\n'
            '   or: python3 star_audit.py --file answer.txt\n'
            '   or: echo "Your answer" | python3 star_audit.py',
            file=sys.stderr,
        )
        return 2

    result = audit_answer(text)
    print(json.dumps(result, indent=2))
    if args.strict and not result["passed"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
