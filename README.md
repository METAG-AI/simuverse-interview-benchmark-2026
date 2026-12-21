# 2026 Voice Mock Interview & Negotiation Benchmark (N = 963) + Local STAR Answer Auditor

[![CI](https://github.com/METAG-AI/simuverse-interview-benchmark-2026/actions/workflows/ci.yml/badge.svg)](https://github.com/METAG-AI/simuverse-interview-benchmark-2026/actions/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25441517.svg)](https://doi.org/10.5281/zenodo.25441517)
[![Hugging Face Dataset](https://img.shields.io/badge/🤗%20Hugging%20Face-tony--meta%2Fbenchmark__2026-FFD21E.svg)](https://huggingface.co/datasets/tony-meta/benchmark_2026)
[![License: MIT (Code)](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![License: CC BY 4.0 (Data)](https://img.shields.io/badge/Data-CC%20BY%204.0-gold.svg)](https://creativecommons.org/licenses/by/4.0/)

Strictly anonymized, zero-PII first-party empirical benchmark of **963 completed live AI voice mock interviews & salary negotiations** (`334` unique participants, `901` parsed transcripts, `560` substantive English transcripts ≥ 15 words), paired with a lightweight, zero-dependency Python CLI (**`star_audit.py`**) to audit spoken STAR behavioral answers offline.

- **Full Interactive Study & Charts:** https://simuverse.ai/research/ai-mock-interview-benchmark-2026/
- **Permanent Academic DOI (Zenodo):** https://doi.org/10.5281/zenodo.25441517 (`10.5281/zenodo.25441517`)
- **Hugging Face Dataset (`CC BY 4.0`, ML Croissant):** https://huggingface.co/datasets/tony-meta/benchmark_2026
- **Press, Open Data & `.edu` Career Resource Kit:** https://simuverse.ai/press/
- **Embeddable Free `.edu` / Blog Career Widgets (`<iframe>`):** https://simuverse.ai/embed/
- **Browser STAR Builder & 140-WPM Auditor (Free, No Sign-Up):** https://simuverse.ai/tools/star-answer-builder/
- **Free 60-Second Spoken Interview Readiness Score:** https://simuverse.ai/tools/interview-readiness-score/
- **Free Salary Counteroffer Calculator & Spoken Script:** https://simuverse.ai/tools/salary-counteroffer-script/
- **60fps Live Voice Demo Video (YouTube):** https://www.youtube.com/watch?v=J1UKHx2MtzU
- **Live Voice Rehearsal (iPhone App & Browser, 1st Call Free):** https://simuverse.ai/ · [Apple App Store](https://apps.apple.com/app/id6756171550)

---

## Headline Empirical Findings (N = 963 Live AI Voice Calls)

| Failure Mode / Spoken Pattern | Rate | Count / Denominator | Practical Takeaway |
|---|---:|---:|---|
| **Unclear individual ownership ("we" vs. "I")** | **50.7%** | 488 / 963 | Interviewers challenge team-level framing until you state what *you* decided. |
| **Weak anchoring, tradeoff, or next-step clarity** | **47.9%** | 461 / 963 | Negotiation and leadership answers frequently hedge asks or omit fallback milestones. |
| **Lacked concrete metrics or specific examples** | **42.3%** | 407 / 963 | Qualitative summaries lose credibility under live probing. |
| **Zero numeric proof in English transcripts (≥15w)** | **40.4%** | 226 / 560 | Adding even 1 verified `%`, `$`, latency, or timeline beats 4 in 10 peers. |
| **Softened or hedged under live pushback** | **29.6%** | 285 / 963 | **23.6%** (`132 / 560`) used audible softeners (`maybe`, `kind of`, `I guess`). |
| **Under-explained (<12 words/turn average)** | **56.8%** | 512 / 901 | Median call was 3 user turns / 31 words—under live pressure, candidates under-explain until probed. |

---

## Quick Start: Local Offline STAR Answer Auditor (`star_audit.py`)

Zero external dependencies (Python 3.10+ stdlib only):

```bash
# 1-line instant run with uvx (no clone needed)
uvx --from git+https://github.com/METAG-AI/simuverse-interview-benchmark-2026 star-audit \
  "Checkout latency spiked to 4.2s before Q4 launch. I traced the lock to synchronous webhook writes, moved logging to an async queue, and cut P95 latency to 310ms in 6 hours, protecting $180k in weekend checkout volume."

# Or install via pip
pip install git+https://github.com/METAG-AI/simuverse-interview-benchmark-2026
star-audit --file my_star_answer.txt --strict

# Or run directly from checkout
python3 star_audit.py "Checkout latency spiked to 4.2s before Q4 launch. I traced the lock to synchronous webhook writes, moved logging to an async queue, and cut P95 latency to 310ms in 6 hours, protecting $180k in weekend checkout volume."

# Flag or file or stdin
python3 star_audit.py --text "Last quarter I owned..."
python3 star_audit.py --file my_star_answer.txt --strict
echo "I cut build times by 45%..." | python3 star_audit.py
```

**Live Zero-Dependency Browser Auditor (GitHub Pages):** https://metag-ai.github.io/simuverse-interview-benchmark-2026/ (source: [`docs/index.html`](docs/index.html)).

Or import in Python:

```python
from star_audit import audit_answer

report = audit_answer("I led the Postgres migration and reduced p95 latency by 42% across 180k monthly orders...")
print(report["estimated_seconds_140wpm"], report["flags"])
```

Checks performed:
- **Estimated spoken duration at 140 WPM** (flags `<25s` under-explained or `>75s` ramble risk)
- **"I" vs. "We" ownership ratio** (benchmarked against the 50.7% ownership leak rate)
- **Concrete numeric proof count** (benchmarked against the 40.4% zero-number rate)
- **Audible hedge / softener detector** (`maybe`, `kind of`, `sort of`, `basically`, `I guess`, `hopefully`)

---

## Dataset Files (`CC BY 4.0`)

- [`data/benchmark_2026.csv`](data/benchmark_2026.csv) — Flat CSV of failure modes and scenario shares (`N = 963`, 14 aggregate rows)
- [`data/benchmark_2026.json`](data/benchmark_2026.json) — Structured JSON with sample metadata, language distribution (`EN 75.8%`, `ZH 19.5%`, `ES 3.5%`, `JA 1.1%`), failure modes, and scenario shares
- [`DATACARD.md`](DATACARD.md) — Full dataset card (collection methodology, privacy guarantees, limitations, schema)

Canonical live download endpoints:
- `https://simuverse.ai/research/ai-mock-interview-benchmark-2026/dataset.csv`
- `https://simuverse.ai/research/ai-mock-interview-benchmark-2026/dataset.json`

## Embeddable Career Tools for `.edu` Portals & Blogs (Free, Zero-Login)

University career centers, LibGuides, and career educators can embed the interactive browser versions of these tools directly via `<iframe>`:
- STAR Answer Builder: `https://simuverse.ai/embed/star-answer-builder/`
- Salary Counteroffer Script Calculator: `https://simuverse.ai/embed/salary-counteroffer-script/`
- 60-Second Interview Readiness Score: `https://simuverse.ai/embed/interview-readiness-score/`

Copy-paste iframe snippets & live widget gallery: https://simuverse.ai/embed/ (press & academic citation kit: https://simuverse.ai/press/).

---

## Running Tests

```bash
python3 -m unittest discover -s tests -v
```

---

## Citation

Use GitHub's **"Cite this repository"** sidebar button (powered by [`CITATION.cff`](CITATION.cff)) or:

```bibtex
@misc{simuverse2026voicebenchmark,
  author       = {{Simuverse Research}},
  title        = {2026 Voice Mock Interview \& Negotiation Benchmark: Analysis of 963 Live AI Rehearsals},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo / Simuverse},
  doi          = {10.5281/zenodo.25441517},
  url          = {https://doi.org/10.5281/zenodo.25441517},
  howpublished = {\url{https://simuverse.ai/research/ai-mock-interview-benchmark-2026/}},
  note         = {Anonymized aggregate dataset (N=963), CC BY 4.0}
}
```

## License

- Code (`star_audit.py`, `tests/*`): **MIT License** ([LICENSE](LICENSE))
- Aggregate Benchmark Dataset (`data/*`): **Creative Commons Attribution 4.0 International (CC BY 4.0)** — free to cite, chart, and redistribute with attribution to [Simuverse Research](https://simuverse.ai/research/ai-mock-interview-benchmark-2026/).
