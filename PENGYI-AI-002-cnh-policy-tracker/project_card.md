# Project Card — PENGYI-AI-002

**Project Name:** RMB/CNH Policy Timeline Tracker
**Project ID:** PENGYI-AI-002
**Author:** Pengyi
**Date:** 2026-06-06
**Status:** MVP v1.0 — Runnable

---

## One-line pitch

An LLM-powered tool that classifies PBOC policy events from raw news into a structured CNH signal timeline — compressing hours of China macro monitoring into a daily actionable brief.

## Three North Stars alignment

| North Star | How this connects |
|---|---|
| Quant | Policy event calendar as factor signal: CCF presence/absence, spread thresholds, vol expansion combos |
| AI Big Tech | Structured NLP extraction → JSON event classification pipeline; extensible to real-time news feeds |
| Academic | Paper seed: "PBOC Communication and CNH Dynamics: NLP-Based Event Study" |

## Technical stack

- Python 3.10+
- Anthropic Claude API (claude-sonnet-4-6)
- JSON-structured output for downstream pipeline compatibility
- CLI: `--demo`, `--json`, `--output` flags

## What makes this different from 001

- PENGYI-AI-001: General FICC → brief synthesis (breadth)
- PENGYI-AI-002: China FX policy → structured event extraction (depth + JSON output)
- 002 feeds downstream into 008 (Macro News → Factor Hypothesis) and 010 (Delivery Dashboard)

## Minimum runnable demo

```bash
pip install -r requirements.txt
python main.py --demo
python main.py --demo --json  # machine-readable output
```

## Next iteration (v1.1)

- Historical PBOC fixing database: automated CCF detection algorithm
- Spread alert mode: real-time threshold monitoring (70bp / 80bp / 100bp)
- Combine with PENGYI-AI-008 for automatic factor hypothesis generation from policy events

## Portfolio usage

> Use this card when pitching to: EM FX desks, CNH/RMB strategy teams, China macro hedge funds, HKU/NUS FinTech PhD programs, HKMA/PBOC policy research internships.
