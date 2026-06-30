# PENGYI-AI-007: FICC Meeting Notes Summarizer

**ID:** PENGYI-AI-007 | **Author:** Pengyi | **Status:** MVP v1.0

## What it does

Transforms raw FICC morning call or research meeting notes into structured summaries: Market Views table, Trade Ideas (with entry/target/risk), Action Items (owner + deadline), Research Questions, and Consensus vs. Dissent.

## Three North Stars alignment

| North Star | Connection |
|---|---|
| Quant | Extracts trade ideas and action items from meeting notes into structured format |
| AI Big Tech | Research workflow automation — from raw transcript to shareable summary in seconds |
| Academic | Meeting note synthesis as NLP task; research communication efficiency |

## Quick start

```bash
pip install -r requirements.txt
python main.py --demo
export ANTHROPIC_API_KEY=<your_anthropic_api_key>
python main.py --input meeting_notes.txt --output summary.md
```

## Output format

- Market Views table (asset class, direction, rationale)
- Trade Ideas (structured with entry, target, risk parameters)
- Action Items (owner, task, deadline)
- Research Questions raised
- Consensus vs. dissent summary

## Use case

Drop in raw meeting notes (voice transcript, messy typed notes) → get a shareable, structured document ready to distribute to the team in 30 seconds.
