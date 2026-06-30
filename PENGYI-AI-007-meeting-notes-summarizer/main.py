"""
PENGYI-AI-007: FICC Meeting Notes Summarizer
Author: Pengyi | Date: 2026-06-06
"""

import os
import sys
import argparse
from datetime import date
import anthropic

SYSTEM_PROMPT = """You are a senior FICC research assistant specializing in synthesizing research meeting notes.

Given raw meeting notes or transcript, extract and structure:
1. Key market views expressed (bullish/bearish/neutral per asset class)
2. Trade ideas discussed (with rationale and risk parameters if mentioned)
3. Research questions raised (open questions for follow-up)
4. Action items (who needs to do what, by when)
5. Consensus vs. dissenting views
6. Data or model requests

Format as a clean, shareable research meeting summary. Be precise — do not infer views not explicitly stated."""

DEMO_NOTES = """
Meeting: FICC Morning Call — 2026-06-06, 8:30am
Attendees: PM (Sarah), Macro Research (David), Rates (James), FX (Lisa), Commodities (Mike)

Sarah: Quick round-table before the open. James, take us through rates first.

James: Fed minutes last night were more dovish than expected. Market pricing 2 cuts for 2026, which feels right. I think we want to add to our 10Y long position on any backup above 4.20. The 2s10s curve steepener is working — we added last week, target -15bps from current -22bps.

David: Agree on the long end. My worry is the CPI print next week. If core comes in above 3.2%, the whole cut narrative unravels. I'd want some protection on.

James: Fair. We could do a rate swaption to cap the downside.

Lisa: On FX — PBOC is clearly tolerating CNY weakness. The fixing at 7.1850 with no counter-cyclical factor is a signal. I'm watching the offshore spread — 70bps is elevated. If it hits 80bps I think PBOC steps in. Short-dated CNH vol looks cheap to me.

Sarah: How do we play that?

Lisa: Long a 1M CNH straddle, delta-neutral. The IV at 5.2% feels low given the policy uncertainty. If PBOC intervenes you make on the USD/CNH move, if they don't you get the quiet vol of the depreciation path. Both directions profitable.

Mike: Brent looks weak. The inventory build was bigger than expected. I'm trimming our crude long from 6% to 4% NAV. Still like it medium term on geopolitics but don't want to fight the near-term supply data.

David: What's the gold view? Real yields are dipping.

Mike: Constructive. The gold/real yield relationship is intact. Target 2420 if 10Y real yields get to 1.8%. Not adding here but not reducing.

Sarah: OK, action items: James to get swaption pricing from desk. Lisa to structure the CNH straddle — let's see a term sheet by EOD. Mike, you handle the crude trim in the morning. David, build out the CPI scenario analysis — show me what happens to our book at 2.9% vs 3.5% core.

David: Will have it by tomorrow morning.

Sarah: Good. Any research questions outstanding?

David: I want someone to look at whether the curve steepener correlation with credit spreads is holding up this cycle. In the last cycle they decoupled.

James: Good point, I'll flag it to quant research.

Sarah: Perfect, that's it.
"""

DEMO_OUTPUT = f"""
# FICC Meeting Summary — {date.today().isoformat()}

**Meeting:** FICC Morning Call | **Time:** 08:30 | **Prepared by:** AI Summarizer

---

## Market Views

| Asset Class | View | Key Rationale |
|---|---|---|
| US 10Y Rates | Bullish (long) | Fed minutes dovish; buy any backup above 4.20 |
| 2s10s Curve | Steepener | Target -15bps from -22bps; position already on |
| CNH | Bearish near-term, vol long | PBOC tolerating depreciation; offshore spread at 70bps elevated |
| Brent Crude | Neutral (trimmed) | Trimming 6% → 4% NAV on supply build; medium-term long intact |
| Gold | Constructive | Gold/real yield relationship intact; target $2420 on 10Y real ≤ 1.8% |

---

## Trade Ideas

**Trade 1: 10Y UST Long**
- Action: Add to existing position on backup above 4.20
- Rationale: Fed cut pricing intact; 2-cut 2026 scenario supported
- Risk: CPI print next week; core >3.2% unravels cut narrative

**Trade 2: 2s10s Curve Steepener**
- Status: Existing position
- Target: -15bps (from current -22bps)
- Review: Quant research flagged to check credit spread correlation this cycle

**Trade 3: Long CNH 1M Straddle (delta-neutral)**
- Proposed by: Lisa (FX)
- Strike: ATM spot ~7.1920 offshore
- IV: 5.2% (viewed as cheap given policy uncertainty)
- Both-way thesis: PBOC intervention → sharp CNH squeeze (long gamma wins); no intervention → steady depreciation path (long vol still reasonable at low IV)
- Status: Term sheet requested by EOD

**Trade 4: Trim Brent Crude**
- Action: 6% → 4% NAV, execute at market open
- Responsible: Mike
- Retain medium-term bullish view on geopolitics

---

## Action Items

| Owner | Action | Deadline |
|---|---|---|
| James | Get rate swaption pricing from desk (protection on CPI tail risk) | ASAP |
| Lisa | Structure CNH 1M straddle, submit term sheet | EOD today |
| Mike | Execute Brent trim 6% → 4% NAV | Market open |
| David | CPI scenario analysis: book P&L at 2.9% vs 3.5% core CPI | Tomorrow morning |
| James | Flag curve/credit spread correlation question to quant research | Today |

---

## Research Questions

1. **Curve-credit correlation**: Is the 2s10s steepener correlation with IG credit spreads holding up this cycle? (In last cycle they decoupled — David raised this)

---

## Consensus vs. Dissent

- **Consensus**: Long duration, PBOC tolerating CNY weakness, gold constructive
- **Dissent/hedge**: David wants CPI tail protection before adding more duration — prudent counter to James's bullish rates view

---
*Generated by PENGYI-AI-007 | Pengyi Research Factory*
"""


def summarize_notes(notes: str) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set. Use --demo for a no-key demo.")
    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2500,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Summarize these meeting notes:\n\n{notes}"}],
    )
    return message.content[0].text


def main():
    parser = argparse.ArgumentParser(description="PENGYI-AI-007: FICC Meeting Notes Summarizer")
    parser.add_argument("--input", "-i", type=str, help="Path to meeting notes file")
    parser.add_argument("--output", "-o", type=str)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    if args.demo:
        print("\n[DEMO MODE — no API key required]\n")
        output = DEMO_OUTPUT
    else:
        notes = open(args.input, "r", encoding="utf-8").read() if args.input else sys.stdin.read()
        print("\nSummarizing meeting notes...\n")
        output = summarize_notes(notes)

    print(output)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"\nSaved to: {args.output}")


if __name__ == "__main__":
    main()
