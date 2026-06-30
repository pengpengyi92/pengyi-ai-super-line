# Pengyi AI Super Line

Pengyi AI Super Line is a public-facing AI project production line for small, interview-ready AI workflow tools.

The line is organized as ten compact projects:

| ID | Project | Focus |
|---|---|---|
| 001 | Daily FICC Brief Generator | FICC news to structured market memo |
| 002 | CNH Policy Tracker | RMB/CNH policy timeline and event notes |
| 003 | Panda Bond Monitor | Panda bond and cross-border financing monitor |
| 004 | Paper RAG Assistant | Paper reading and retrieval-assisted summary |
| 005 | Alpha Explanation Agent | Quant alpha explanation and research note generation |
| 006 | Alpha Card Generator | WorldQuant-style alpha idea to research card |
| 007 | Meeting Notes Summarizer | Meeting transcript to action memo |
| 008 | Macro Factor Hypothesis | Macro news to factor hypothesis queue |
| 009 | PDF Report Parser | Research report text to structured fields |
| 010 | Delivery Dashboard | Production line status dashboard |

## Positioning

This repository is a public-safe showcase of:

- fast AI workflow prototyping;
- finance-aware research automation;
- LLM-assisted document and memo generation;
- AI + Quant project packaging for interviews and collaboration.

It does not include private datasets, proprietary prompts, real client material, or production alpha expressions.

## Usage

Each project is self-contained:

```powershell
cd PENGYI-AI-001-ficc-brief
py main.py --demo
```

Some projects call hosted LLM APIs. For those, set:

```powershell
$env:ANTHROPIC_API_KEY="<your_anthropic_api_key>"
```

## Public Boundary

This is a public representation layer. Private alpha research, private application material, raw conversations, and sensitive strategy notes are intentionally excluded.

## Copyright

© 2026 Pengyi Peng. All rights reserved.

Original concept, architecture, writing, and implementation by Pengyi Peng.

Unauthorized copying, scraping, redistribution, or derivative use without attribution is prohibited.
