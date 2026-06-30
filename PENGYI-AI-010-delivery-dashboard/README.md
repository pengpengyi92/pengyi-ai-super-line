# PENGYI-AI-010: AI Research Delivery Dashboard

**ID:** PENGYI-AI-010 | **Author:** Pengyi | **Status:** MVP v1.0

## What it does

Tracks the production and delivery status of all PENGYI-AI-xxx projects across the three North Stars production line. Shows: built / sent / feedback received — the core metrics of the delivery chain.

## Three North Stars alignment

| North Star | Connection |
|---|---|
| Quant | Same production discipline as WorldQuant alpha tracking: 140+ alphas → now 10+ AI projects |
| AI Big Tech | Meta-tool: AI infrastructure monitoring its own production pipeline |
| Academic | Research project management system — extensible to paper tracking |

## Quick start

```bash
python main.py              # text dashboard (no API key needed)
python main.py --format json  # machine-readable output
```

## Dashboard columns

| Column | Meaning |
|---|---|
| STATUS | DONE / WIP / TODO |
| SENT | Project sent to at least one recipient |
| FB | Feedback received |

## Core philosophy

> "今天有没有一个东西可以发？今天有没有一个东西进入审批链/反馈链？"

This dashboard answers that question in 3 seconds. Every morning: open this, see what's NOT sent yet, send one thing.

## Next iteration (v1.1)

- YAML-based project registry (edit status without code change)
- Delivery log with timestamps and recipient tracking
- Weekly delivery rate calculation and trend
