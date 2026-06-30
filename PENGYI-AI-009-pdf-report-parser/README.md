# PENGYI-AI-009: PDF Research Report Parser

**ID:** PENGYI-AI-009 | **Author:** Pengyi | **Status:** MVP v1.0

## What it does

Parses sell-side or academic research report text into structured output: main thesis, key data points (table), forecasts/targets, methodology, bull/bear cases, actionable takeaways, and quant factor seeds.

## Three North Stars alignment

| North Star | Connection |
|---|---|
| Quant | Extracts quant factor seeds from research reports — accelerates idea sourcing |
| AI Big Tech | Document parsing pipeline — extensible to real-time report processing |
| Academic | Literature review acceleration: parse 10 papers in the time it takes to read 1 |

## Quick start

```bash
pip install -r requirements.txt
python main.py --demo
export ANTHROPIC_API_KEY=<your_anthropic_api_key>
# First extract PDF text (e.g. pdfplumber), then:
python main.py --input report_text.txt --output parsed.md
```

## V1.1 roadmap

Add `pdfplumber` integration for direct PDF-to-parsed pipeline without manual text extraction step.

## Pitch angle

Research productivity multiplier: parse a Goldman Sachs 40-page report into a structured 1-page brief with factor seeds in under 30 seconds. Shows both FICC knowledge and AI infra thinking.
