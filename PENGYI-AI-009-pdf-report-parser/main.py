"""
PENGYI-AI-009: PDF Research Report Parser
Author: Pengyi | Date: 2026-06-06
"""

import os
import sys
import argparse
from datetime import date
import anthropic

SYSTEM_PROMPT = """You are a senior financial analyst specializing in parsing and synthesizing research reports.

Given text extracted from a sell-side or academic research report, extract:
1. Executive summary (what is the main thesis?)
2. Key data points and statistics (tables, numbers, figures mentioned)
3. Forecasts and targets (price targets, estimates, projections)
4. Methodology (how was the analysis done?)
5. Bull case / Bear case (what are the key scenarios?)
6. Actionable takeaways (what should a reader DO with this information?)
7. Quant factor seeds (any data or findings that could become a systematic factor)

Be precise. Quote exact numbers where stated. Flag uncertainty where the text is ambiguous."""

DEMO_REPORT_TEXT = """
Goldman Sachs Global Investment Research
Asia Pacific Rates: CNY Internationalisation — The Long Game
June 2026

Executive Summary
We upgrade our view on CNY internationalisation from Gradual to Accelerating, driven by three structural catalysts: (1) record Panda bond issuance in H1 2026 ($42bn equivalent YTD, +68% YoY), (2) PBOC's expanded CIPS network now covering 107 countries vs 89 in 2024, and (3) the first sovereign wealth funds from MENA beginning direct CNY-denominated energy settlement.

Key Findings

Panda Bond Market: 2026 YTD Panda bond issuance reached RMB 302bn ($42bn) by end-May, the strongest H1 on record. Supranationals (ADB, World Bank) accounted for 38% of volume, up from 24% in 2025. Average orderbook cover ratio of 2.9x signals robust domestic demand.

CIPS Network Expansion: Cross-border Interbank Payment System (CIPS) now processes $2.1tn daily vs $1.4tn in 2024, a 50% increase. Real-time settlement availability expanded to 21 hours/day.

Energy Settlement Shift: Saudi Aramco and ADNOC have begun accepting CNY for 8% of oil deliveries to China, up from 0% in 2023. GS estimates this could reach 20% by 2028 if maintained.

Forecasts
- CNY share of global FX reserves: 3.8% by end-2026 (from 2.9% in Q1 2026)
- USD/CNY: 7.05-7.10 by year-end 2026 (mild appreciation vs spot 7.19)
- Panda bond 2026 full-year issuance: RMB 600bn (base case), RMB 700bn (bull), RMB 480bn (bear)

Methodology
Analysis based on PBOC monthly cross-border flow data, SWIFT messaging share data (April 2026), BIS quarterly statistics (Q1 2026), and proprietary GS survey of 40 Asian central bank reserve managers conducted May 2026.

Risks
Bear case triggers: US secondary sanctions expansion targeting CIPS participants; CNY depreciation >3% from current levels undermines reserve demand; onshore capital market liberalisation reversal.

Recommendation
Long duration Panda bonds (5Y+), funded by short CNH offshore bonds. Spread expected to tighten 20-30bps over 6 months as international demand increases. Target entry: CGBs 5Y at 2.65% (current 2.72%).
"""

DEMO_OUTPUT = f"""
# Research Report Summary — {date.today().isoformat()}

**Report:** Goldman Sachs: Asia Pacific Rates — CNY Internationalisation (June 2026)

---

## Main Thesis

GS upgrades CNY internationalisation outlook from "Gradual" to "Accelerating" — the pace of structural change (Panda bond supply, CIPS expansion, energy settlement) has accelerated faster than their prior baseline. This is a multi-year structural call, not a tactical trade.

---

## Key Data Points

| Metric | Value | Context |
|---|---|---|
| Panda bond YTD issuance | RMB 302bn ($42bn) | +68% YoY; strongest H1 on record |
| Supranational share | 38% of volume | Up from 24% in 2025 |
| Orderbook cover | 2.9x average | Signals strong domestic demand |
| CIPS daily volume | $2.1tn | +50% vs $1.4tn in 2024 |
| CIPS coverage | 107 countries | Up from 89 in 2024 |
| CNY energy settlement | 8% of Saudi/ADNOC deliveries | Up from 0% in 2023 |
| CNY FX reserve share | 2.9% (Q1 2026) | vs 2.59% global average (IMF COFER) |

---

## Forecasts and Targets

| Forecast | Value | Horizon |
|---|---|---|
| USD/CNY | 7.05 – 7.10 | Year-end 2026 |
| CNY FX reserve share | 3.8% | Year-end 2026 |
| Panda bond issuance (base) | RMB 600bn | Full-year 2026 |
| Panda bond issuance (bull) | RMB 700bn | Full-year 2026 |
| Panda bond issuance (bear) | RMB 480bn | Full-year 2026 |
| 5Y CGB yield | 2.65% (entry target) | From current 2.72% |
| Spread compression | 20-30bps | 6-month horizon |

---

## Methodology

- PBOC monthly cross-border flow data
- SWIFT messaging share data (April 2026)
- BIS quarterly statistics (Q1 2026)
- Proprietary survey: 40 Asian central bank reserve managers (May 2026)

*Note: Reserve manager survey is proprietary — high-quality primary data that sell-side rarely collects directly.*

---

## Bull Case / Bear Case

**Bull case:** Panda bond issuance reaches RMB 700bn; energy settlement expands to 15%+ by year-end; CNY reserve share hits 4%+

**Bear case triggers:**
- US secondary sanctions targeting CIPS participants (immediate regime shift)
- CNY depreciation >3% (undermines reserve demand case)
- Onshore capital market liberalisation reversal

---

## Actionable Takeaways

1. **Trade:** Long 5Y CGB (target entry 2.65%, current 2.72%) vs short CNH offshore bonds — 20-30bp spread compression expected over 6 months
2. **Monitor:** Monthly SWIFT data (CNY share of payments), PBOC CIPS volume, Panda bond weekly issuance
3. **Scenario trigger:** CIPS secondary sanction risk — maintain tail hedge via USD/CNH options if geopolitical risk elevated

---

## Quant Factor Seeds

1. **Panda Bond Supply Factor**: Weekly Panda issuance vs 4-week moving average → excess supply signal for CNY domestic rates (issuance surge → CGB yield backup)
2. **CIPS Volume Growth**: Monthly CIPS volume growth rate → leading indicator for CNY internationalisation trajectory → potential factor for China-exposed EM asset returns
3. **Energy Settlement Share**: CNY % of Chinese oil imports settled in CNY → structural CNY demand signal; quarterly update

---
*Generated by PENGYI-AI-009 | Pengyi Research Factory*
"""


def parse_report(text: str) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set. Use --demo for a no-key demo.")
    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2500,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Parse this research report:\n\n{text}"}],
    )
    return message.content[0].text


def main():
    parser = argparse.ArgumentParser(description="PENGYI-AI-009: PDF Research Report Parser")
    parser.add_argument("--input", "-i", type=str, help="Path to extracted PDF text file")
    parser.add_argument("--output", "-o", type=str)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    if args.demo:
        print("\n[DEMO MODE — no API key required]\n")
        output = DEMO_OUTPUT
    else:
        text = open(args.input, "r", encoding="utf-8").read() if args.input else sys.stdin.read()
        print("\nParsing research report...\n")
        output = parse_report(text)

    print(output)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"\nSaved to: {args.output}")


if __name__ == "__main__":
    main()
