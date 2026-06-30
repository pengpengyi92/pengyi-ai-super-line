# Project Card — PENGYI-AI-001

**Project Name:** Daily FICC Brief Generator  
**Project ID:** PENGYI-AI-001  
**Author:** Pengyi  
**Date:** 2026-06-06  
**Status:** MVP v1.0 — Runnable

---

## One-line pitch

An LLM-powered tool that transforms raw FICC market news into structured daily research briefs with signal highlights, risk flags, and research hypotheses — in under 10 seconds.

## Three North Stars alignment

| North Star | How this connects |
|---|---|
| Quant | Extracts quantitative signal seeds and factor hypotheses from news |
| AI Big Tech | Demonstrates LLM-based research workflow automation at MVP level |
| Academic | Paper seed: "Automated FICC Research Synthesis with Large Language Models" |

## Technical stack

- Python 3.10+
- Anthropic Claude API (claude-sonnet-4-6)
- CLI interface (argparse)
- Input: Markdown/text news | Output: Structured Markdown brief

## What it does

1. Takes raw FICC news headlines or paragraphs as input
2. Calls Claude API with a structured FICC analyst system prompt
3. Returns a 4-section daily brief: Market Summary / Signal Highlights / Risk Flags / Research Questions

## Minimum runnable demo

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=<your_anthropic_api_key>
python main.py --input sample_input.md
```

## Next iteration (v1.1)

- Multi-source input (Bloomberg RSS, Reuters feed)
- JSON output mode for downstream factor pipeline
- Batch mode: generate 5-day brief history at once

## Portfolio usage

> Use this card when pitching to: FICC quant teams, AI Infra roles, PhD/RA applications (AI for Finance direction), LLMQuant community demos.
