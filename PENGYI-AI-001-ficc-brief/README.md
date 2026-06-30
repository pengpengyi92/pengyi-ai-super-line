# PENGYI-AI-001: Daily FICC Brief Generator

**Author:** Pengyi  
**Date:** 2026-06-06  
**Status:** MVP v1.0

## What is this?

A command-line tool that takes raw FICC market news/data as input and generates a structured daily research brief using Claude AI. Designed to support FICC research teams and quant research workflows.

## Why it matters

FICC (Fixed Income, Currencies, Commodities) research teams spend hours manually reading and summarizing market news. This tool automates the first-pass synthesis, letting researchers focus on judgment and strategy.

Connects to:
- **Quant North Star**: FICC factor generation, macro signal extraction
- **AI Big Tech North Star**: LLM-based workflow automation, AI research assistant
- **Academic North Star**: Paper seed — "LLM-based FICC Research Workflow Automation"

## How to run

```bash
# Install dependencies
pip install -r requirements.txt

# Set your Anthropic API key
export ANTHROPIC_API_KEY=your_key_here   # Mac/Linux
$env:ANTHROPIC_API_KEY="your_key_here"   # Windows PowerShell

# Run with sample input
python main.py --input sample_input.md --output output.md

# Run interactively (paste news, press Ctrl+D when done)
python main.py
```

## Core modules

| Module | Role |
|--------|------|
| `main.py` | CLI entry point + Claude API call |
| `sample_input.md` | Example FICC news input |
| `sample_output.md` | Example structured brief output |
| `project_card.md` | Portfolio/pitch card |

## Output format

The generated brief includes:
- **Market Summary** — key macro moves across rates, FX, commodities
- **Signal Highlights** — potential factor signals extracted from news
- **Risk Flags** — geopolitical or event-driven risks
- **Research Questions** — hypothesis seeds for quant follow-up

## Next steps

- [ ] Add support for multiple input sources (Bloomberg headlines, Reuters RSS)
- [ ] Add factor hypothesis extraction module
- [ ] Add structured JSON output mode for downstream pipeline
- [ ] Paper seed: benchmark brief quality vs human analyst output

## Portfolio description

> PENGYI-AI-001 demonstrates the application of LLM-based workflow automation to FICC research production. Built as the first unit in the Pengyi AI Research Factory — a high-throughput AI project production line inspired by WorldQuant's alpha factory model.
