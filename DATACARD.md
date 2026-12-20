---
license: cc-by-4.0
task_categories:
  - text-classification
  - conversational
language:
  - en
  - zh
  - es
  - ja
tags:
  - interview-prep
  - salary-negotiation
  - behavioral-interview
  - star-method
  - voice-ai
  - benchmark
  - career-readiness
pretty_name: "Simuverse 2026 Voice Mock Interview & Negotiation Benchmark (N=963)"
size_categories:
  - n<1K
---

# Dataset Card: Simuverse 2026 Voice Mock Interview & Negotiation Benchmark (N = 963)

## Dataset Summary

This dataset provides strictly anonymized, aggregate empirical statistics from **963 completed live AI voice mock interviews and high-stakes negotiation rehearsals** conducted on [Simuverse](https://simuverse.ai/) through December 2026 (`334` unique participants, `901` parsed transcripts, `560` substantive English transcripts ≥ 15 words).

It quantifies the most frequent spoken failure modes candidates exhibit under live conversational interruption and skeptical follow-up pressure.

- **Canonical Study:** https://simuverse.ai/research/ai-mock-interview-benchmark-2026/
- **Permanent Academic DOI (Zenodo):** https://doi.org/10.5281/zenodo.25441517
- **GitHub Repository & CLI:** https://github.com/METAG-AI/simuverse-interview-benchmark-2026
- **Hugging Face Dataset:** https://huggingface.co/datasets/tony-meta/benchmark_2026
- **Live CSV:** https://simuverse.ai/research/ai-mock-interview-benchmark-2026/dataset.csv
- **Live JSON:** https://simuverse.ai/research/ai-mock-interview-benchmark-2026/dataset.json
- **License:** CC BY 4.0 (`data/*`), MIT (`star_audit.py`)

## Privacy & Zero-PII Guarantee

- **No raw audio, no raw user transcripts, no user IDs, no names, no employers, and no emails** are included.
- Only aggregate cohort counts, denominators, and percentages computed server-side from completed session diagnostics are published.
- Simuverse does not train third-party foundation models on customer recordings.

## Dataset Structure

### `data/benchmark_2026.csv`

| Column | Type | Description |
|---|---|---|
| `category` | string | Metric group (`failure_mode`, `scenario_share`) |
| `metric` | string | Standardized name of the measured spoken failure mode or scenario |
| `count` | integer | Numerator count of sessions exhibiting the pattern |
| `denominator` | integer | Cohort denominator (`963` completed reports, `901` parsed transcripts, or `560` EN transcripts ≥ 15w) |
| `percent` | float | Percentage `(count / denominator) * 100` rounded to 1 decimal place |

### `data/benchmark_2026.json`

Top-level keys: `title`, `published`, `license`, `source_url`, `privacy`, `sample`, `failure_modes`, `scenarios`.

## Intended Uses

- Benchmarking spoken interview coaching tools, rubric graders, and university career-readiness curricula.
- Grounding career-center workshops, journalism, and HR/recruiting research in measured spoken (rather than written) candidate behavior.
- Calibrating automated feedback heuristics such as [`star_audit.py`](star_audit.py).

## Limitations

- Participants self-selected into live voice practice on Simuverse (primarily English `75.8%`, Chinese `19.5%`, Spanish `3.5%`, Japanese `1.1%`).
- Aggregate counts capture simulated high-pressure rehearsals (~3-minute live rounds) rather than longitudinal hiring outcomes at specific employers.
- Lexical heuristics (e.g., `"I"` vs. `"We"` counts, numeric proof regex, softener lists) measure surface spoken signals and should complement—not replace—domain-specific human or rubric evaluation.
