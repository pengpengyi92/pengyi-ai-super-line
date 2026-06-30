# PENGYI-AI-002: RMB/CNH Policy Timeline Tracker

**ID:** PENGYI-AI-002 | **Author:** Pengyi | **Status:** MVP v1.0

## What it does

Parses raw FICC/macro news and extracts all PBOC and RMB/CNH policy-relevant events into a structured timeline with:
- Event classification (FIXING / INTERVENTION / RATE_POLICY / COMMUNICATION / MARKET_MOVE / ...)
- CNY direction tagging (BULLISH / BEARISH / NEUTRAL)
- Quant signal implication per event
- Daily Policy Pulse summary + Signal of the Day

## Three North Stars alignment

| North Star | Connection |
|---|---|
| Quant | PBOC policy event calendar as factor timing signal — fixing sequences, intervention thresholds |
| AI Big Tech | Demonstrates structured NLP extraction → JSON pipeline for financial event classification |
| Academic | Paper seed: "Central Bank Communication and CNH Dynamics: An Event-Driven NLP Approach" |

## Quick start

```bash
pip install -r requirements.txt

# Demo mode (no API key)
python main.py --demo

# Live mode
export ANTHROPIC_API_KEY=<your_anthropic_api_key>
python main.py --input sample_input.md

# JSON output for downstream pipeline
python main.py --demo --json
```

## Output format

```
# RMB/CNH Policy Timeline — 2026-06-06

## Policy Events
**2026-06-06 | FIXING | ▼**
- PBOC fixes USD/CNY at 7.1850, weakest since March 2026
- Signal: Sequential CNY weakening → managed depreciation active

## Policy Pulse
PBOC is executing a controlled depreciation path...

## Signal of the Day
> Onshore-offshore CNH spread at 70bps → Watch for PBOC intervention...
```

## Why this matters (pitch angle)

PBOC policy events are noisy, fragmented across sources, and require China macro expertise to interpret correctly. This tool compresses hours of policy monitoring into a structured signal feed — useful for EM FX desks, CNH carry books, and any quant strategy with China exposure.
