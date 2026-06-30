# PENGYI-AI-004: Research Paper RAG Assistant

**ID:** PENGYI-AI-004 | **Author:** Pengyi | **Status:** MVP v1.0

## What it does

Takes a research paper (abstract or full text) and answers questions about it with deep analytical capability — summary, methodology, quant implications, and follow-up research directions.

## Three North Stars alignment

| North Star | Connection |
|---|---|
| Quant | Extracts quant-applicable methods from academic papers; identifies factor/strategy ideas in literature |
| AI Big Tech | Demonstrates RAG-style document Q&A for research workflows |
| Academic | Paper productivity tool — accelerates literature review for PhD research |

## Quick start

```bash
pip install -r requirements.txt
python main.py --demo
export ANTHROPIC_API_KEY=<your_anthropic_api_key>
python main.py --paper paper.txt --question "How does this apply to equity factor investing?"
```

## Use case

Drop in any finance/ML paper text → get instant summary + quant implications + follow-up reading list. Useful for keeping up with arxiv, SSRN, and sell-side research simultaneously.
