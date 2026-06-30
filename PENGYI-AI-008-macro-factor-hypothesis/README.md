# PENGYI-AI-008: Macro News → Factor Hypothesis Agent

**ID:** PENGYI-AI-008 | **Author:** Pengyi | **Status:** MVP v1.0

## What it does

Takes daily macro news and generates rigorous, testable quantitative factor hypotheses — each with economic mechanism, signal construction, testable prediction, data requirements, confounds, and priority score.

## Three North Stars alignment

| North Star | Connection |
|---|---|
| Quant | Core alpha generation tool: macro news → structured factor hypotheses → backtest queue |
| AI Big Tech | Demonstrates systematic idea generation via LLM + domain expertise |
| Academic | Each hypothesis is a mini research proposal — paper seed factory |

## Quick start

```bash
pip install -r requirements.txt
python main.py --demo
export ANTHROPIC_API_KEY=<your_anthropic_api_key>
python main.py --input todays_news.md --output hypotheses.md
```

## Pipeline position

008 feeds directly into 006 (Alpha Card Generator) and eventually into a backtest queue. 001 (FICC Brief) → 008 (Hypotheses) → 006 (Alpha Card) → backtest → 010 (Dashboard).

## Pitch angle

This is systematic macro research: not discretionary intuition, but a repeatable pipeline from news observation to testable hypothesis. Shows quant research methodology at its core.
