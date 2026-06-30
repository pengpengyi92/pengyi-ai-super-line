"""
PENGYI-AI-006: WorldQuant-Style Alpha Card Generator
Author: Pengyi | Date: 2026-06-06
"""

import os
import sys
import json
import argparse
from datetime import date
import anthropic

SYSTEM_PROMPT = """You are a senior quantitative researcher at a top systematic fund.

Given a rough alpha idea (a hypothesis, intuition, or partial formula), generate a complete WorldQuant-style Alpha Research Card.

The card must include:
1. Alpha ID and name
2. Economic hypothesis (why should this work?)
3. Formula / signal construction (pseudocode or mathematical notation)
4. Data requirements
5. Universe and constraints
6. Expected performance characteristics (IC, Sharpe range — be conservative, no hallucination)
7. Risk factors and failure modes
8. Correlation with known factors (momentum, value, quality, low vol)
9. Next steps to develop this into a backtest-ready alpha

Output in clean structured markdown."""

DEMO_IDEA = """
Idea: Companies that issue press releases about "AI adoption" or "digital transformation" in their earnings calls, but their R&D spending hasn't actually increased, might be overclaiming and could underperform. The gap between AI talk and actual AI investment could be a negative signal.
"""

DEMO_OUTPUT = f"""
# Alpha Card — PENGYI-ALPHA-042

**Alpha Name:** AI Talk vs. AI Walk Divergence Factor
**Author:** Pengyi | **Date:** {date.today().isoformat()} | **Status:** Hypothesis

---

## 1. Economic Hypothesis

Companies that amplify AI/technology language in earnings communications without corresponding R&D investment are engaged in narrative arbitrage — exploiting market enthusiasm for AI without incurring real transformation costs. This creates a measurable "AI credibility gap" that sophisticated investors should ultimately price in as earnings fail to reflect claimed productivity gains.

Mechanism: Market initially rewards AI narrative (multiple expansion) → R&D/capex data reveals no follow-through → sentiment-driven premium unwinds over 6-18 months.

Counter-argument to stress-test: Some companies genuinely implement AI via software/cloud (low capex) or through vendor relationships that don't appear in R&D. Need to control for industry (software vs manufacturing).

---

## 2. Signal Construction

```
For each company i at quarter q:

AI_TALK_SCORE_i,q = NLP sentiment score of AI/digital terms in earnings call transcript
  (keywords: "AI", "machine learning", "digital transformation", "automation", "generative AI")
  normalized by call length → density metric [0, 1]

AI_WALK_SCORE_i,q = Δ(R&D_spend / Revenue) vs prior 4Q average
  + Δ(Capex / Revenue) if industry is infrastructure-heavy
  normalized by sector z-score

DIVERGENCE_i,q = AI_TALK_SCORE_i,q - AI_WALK_SCORE_i,q (both on comparable scale)

ALPHA_i,q = -1 × DIVERGENCE_i,q  (short high-divergence, long low-divergence)
```

Rebalance: Quarterly (following 10-Q/10-K filings + earnings call transcripts)
Signal look-back: Rolling 4-quarter average for walk score; current quarter for talk score

---

## 3. Data Requirements

| Data | Source | Frequency |
|---|---|---|
| Earnings call transcripts | Bloomberg / Refinitiv / SeekingAlpha | Quarterly |
| R&D expense | Compustat / FactSet | Quarterly |
| Capital expenditure | Compustat | Quarterly |
| Revenue | Compustat | Quarterly |

NLP model: Fine-tuned FinBERT on earnings call AI-topic corpus, or simple keyword density with TF-IDF weighting.

---

## 4. Universe and Constraints

- **Universe**: S&P 500 / Russell 1000 (sufficient transcript availability)
- **Exclusions**: Pre-revenue companies (R&D/Revenue undefined), financials/banks (different capex structure)
- **Sector neutralization**: Required — tech sector legitimately has AI walk; manufacturing does not
- **Market cap neutralization**: Large caps over-represented in AI narrative
- **Min history**: 4 quarters of transcript + financial data

---

## 5. Expected Performance

| Metric | Conservative Estimate |
|---|---|
| Annual IC | 0.03 – 0.06 |
| IC t-stat | 1.5 – 2.5 (with 4yr history) |
| Sharpe (standalone) | 0.3 – 0.7 |
| Decay | 12-18 months (quarterly rebalance slows decay) |
| Correlation with value | Moderate positive (low-talk companies tend to be value) |

**Do not expect high Sharpe standalone** — this is a behavioral/sentiment alpha, valuable as a diversifier.

---

## 6. Risk Factors and Failure Modes

- **AI regime**: If market stays in "AI hype" phase, overclaiming companies may keep outperforming — the premium never unwinds
- **NLP quality**: Transcript parsing errors, boilerplate AI language contamination
- **Accounting flexibility**: R&D can be capitalized vs expensed differently across companies
- **Sample size**: Limited to earnings quarters with transcript — 4 observations/year per stock

---

## 7. Factor Correlations

| Factor | Expected Correlation | Why |
|---|---|---|
| Value (B/P) | +0.2 | Low-divergence firms tend to be real-business, often value-ish |
| Momentum | -0.1 | AI hype stocks often have recent price momentum |
| Quality (ROE) | +0.15 | Walk-aligned firms tend to have better actual financials |
| Low vol | -0.05 | Low divergence firms not necessarily low vol |

---

## 8. Next Steps

- [ ] Collect S&P 500 earnings call transcripts Q1 2020 – Q1 2026
- [ ] Build AI keyword density scorer (start with keyword dict, upgrade to FinBERT)
- [ ] Pull Compustat R&D and capex data
- [ ] Construct divergence signal and run IC time series
- [ ] Sector-neutralized return attribution
- [ ] Check: does signal IC increase post-2022 (ChatGPT era)?

---
*Generated by PENGYI-AI-006 | Pengyi Research Factory*
"""


def generate_alpha_card(idea: str) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set. Use --demo for a no-key demo.")
    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=3000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Generate an alpha card for this idea:\n\n{idea}"}],
    )
    return message.content[0].text


def main():
    parser = argparse.ArgumentParser(description="PENGYI-AI-006: Alpha Card Generator")
    parser.add_argument("--input", "-i", type=str, help="Path to alpha idea file")
    parser.add_argument("--output", "-o", type=str)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    if args.demo:
        print("\n[DEMO MODE — no API key required]\n")
        print("Idea:", DEMO_IDEA.strip()[:80], "...\n")
        output = DEMO_OUTPUT
    else:
        idea_text = open(args.input, "r", encoding="utf-8").read() if args.input else sys.stdin.read()
        print("\nGenerating alpha card...\n")
        output = generate_alpha_card(idea_text)

    print(output)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"\nSaved to: {args.output}")


if __name__ == "__main__":
    main()
