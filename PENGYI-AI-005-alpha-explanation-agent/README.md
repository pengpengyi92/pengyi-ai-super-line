# PENGYI-AI-005: Quant Alpha Explanation Agent

**ID:** PENGYI-AI-005 | **Author:** Pengyi | **Status:** MVP v1.0

## What it does

Takes a quant alpha formula or strategy description and generates a complete explanation: economic intuition, signal construction walkthrough, decay analysis, regime risks, implementation notes, and related literature.

## Three North Stars alignment

| North Star | Connection |
|---|---|
| Quant | Core quant research tool — turns any alpha sketch into a fully documented research note |
| AI Big Tech | Demonstrates domain-specific LLM reasoning for quantitative finance |
| Academic | Research communication: translates math into economic intuition for papers and presentations |

## Quick start

```bash
pip install -r requirements.txt
python main.py --demo
export ANTHROPIC_API_KEY=<your_anthropic_api_key>
python main.py --input my_alpha.txt
```

## Pitch angle

WorldQuant-style systematic research workflow: 140+ alphas → this tool explains any of them in plain English without losing rigor. Shows both quant depth AND communication ability — rare combination for interviews.
