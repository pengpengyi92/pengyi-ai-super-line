"""
PENGYI-AI-008: Macro News → Factor Hypothesis Agent
Author: Pengyi | Date: 2026-06-06
"""

import os
import sys
import argparse
from datetime import date
import anthropic

SYSTEM_PROMPT = """You are a quantitative macro researcher who specializes in converting macro news and economic events into testable quantitative factor hypotheses.

Your job: given raw macro news, generate rigorous, testable factor hypotheses that a quant researcher could implement and backtest.

Each hypothesis must include:
1. Factor name and construction
2. Economic mechanism (WHY should this work?)
3. Testable prediction (specific, falsifiable)
4. Data requirements
5. Confounds and controls needed
6. Priority score (High/Medium/Low) based on novelty and economic plausibility

Output as a structured list of factor hypotheses, ordered by priority."""

DEMO_NEWS = """
- Fed minutes signal two more rate cuts possible in 2026; 10Y UST yields -8bps to 4.12%
- PBOC fixes USD/CNY at 7.1850, weakest since March; offshore CNH spread widens to 70bps
- Brent crude -2.3% to $78.4/bbl on surprise US inventory build
- Japan CPI beats at 2.9% YoY; BOJ rate decision next week
- 2Y-10Y UST curve steepens 4bps to -22bps
- Gold at $2,380/oz on real yield dip; TIPS breakevens stable
- EM FX mixed: BRL -0.8% on fiscal concerns; INR stable
"""

DEMO_OUTPUT = f"""
# Macro Factor Hypotheses — {date.today().isoformat()}

---

## Hypothesis 1 [HIGH PRIORITY]
**Factor:** Fed Minutes Sentiment Score × Subsequent Multi-Asset Returns

**Construction:**
```
SENTIMENT_t = NLP dovishness score of Fed meeting minutes (t)
FACTOR_t = SENTIMENT_t × 30-day forward return of [10Y UST / SPX / Gold / DXY]
```

**Economic Mechanism:** Fed communication is the dominant macro factor for multi-asset returns. Minutes release contains information beyond what's in the decision itself — committee-level discussion reveals future rate path uncertainty. A structured sentiment score should have predictive power over 30-90 day horizons before the next meeting.

**Testable Prediction:** Minutes dovishness score (>0.5 normalized) predicts: 10Y yield -5 to -15bp over 30 days (via term premium compression), SPX +1-3% (via discount rate effect), DXY -1 to -2% (via rate differential). All effects should be statistically significant at 5% level over 2005-2026 sample.

**Data Requirements:** Fed meeting transcripts/minutes (FRED, full archive since 1997), daily asset prices (Bloomberg), FOMC meeting calendar

**Confounds/Controls:** Control for concurrent economic data releases, VIX level (sentiment effect amplified in high-vol regimes)

---

## Hypothesis 2 [HIGH PRIORITY]
**Factor:** CNH Onshore-Offshore Spread → EM FX Volatility Regime

**Construction:**
```
SPREAD_t = |USD/CNH_t - USD/CNY_t|  (offshore minus onshore)
SIGNAL_t = SPREAD_{t-1} > 60bps  (threshold indicator)
ALPHA_t = SIGNAL_t × EM FX vol basket (next 5-10 trading days)
```

**Economic Mechanism:** CNH spread reflects capital flow pressure and PBOC tolerance for CNY weakness. When spread exceeds historical thresholds, it signals EM contagion risk or imminent PBOC intervention — both are regime changes for EM FX. This spread "leaks" information about upcoming EM vol spikes before they show up in EM price action.

**Testable Prediction:** CNH spread >60bps on day t predicts: EM FX implied vol basket +0.5-2vol points over 5-10 trading days (vs baseline of 0.1 expansion in <30bp regime), AND predicts higher frequency of BRL/ZAR/MYR tail events.

**Data Requirements:** Daily CNH/CNY fixings (Bloomberg, PBOC), EM FX options vol surfaces (Bloomberg), CNH spot (Reuters)

**Confounds/Controls:** VIX level, DXY momentum, China data calendar (PMI, CPI releases)

---

## Hypothesis 3 [MEDIUM PRIORITY]
**Factor:** Curve Steepening × Credit Spread Co-movement Breakdown

**Construction:**
```
CURVE_DELTA_t = Δ(10Y-2Y UST spread)_t
CREDIT_DELTA_t = Δ(IG OAS)_t
DECORRELATION_t = 60-day rolling corr(CURVE_DELTA, CREDIT_DELTA)
SIGNAL_t = DECORRELATION_t < historical 20th percentile
```

**Economic Mechanism:** In normal cycles, curve steepening accompanies credit spread tightening (both signal growth expectations). When this correlation breaks down (curve steepens but credit doesn't tighten, or vice versa), it signals a regime anomaly — likely an intervention-driven (Fed QE) or supply-driven dynamic. These regime anomalies are historically predictive of subsequent volatility or trend reversals.

**Testable Prediction:** DECORRELATION_t < 20th pctile predicts: higher cross-asset realized vol over next 30 days (+0.5-1 vol unit), and predicts credit underperformance vs equity (+2-5% equity/credit return spread) over 60 days.

**Data Requirements:** Daily 2Y/10Y UST (FRED), daily IG OAS (FRED/ICE BofA), SPX returns

**Confounds/Controls:** Fed balance sheet expansion periods; crisis dummies (2008, 2020)

---

## Hypothesis 4 [MEDIUM PRIORITY]
**Factor:** Japan CPI Surprise × BOJ Rate Decision → Carry Unwind Signal

**Construction:**
```
JP_CPI_SURPRISE_t = Actual CPI_t - Consensus CPI_t
BOJ_WINDOW = [t, t+7] (week of/before BOJ meeting)
SIGNAL_t = JP_CPI_SURPRISE_t > 0.2% AND t ∈ BOJ_WINDOW
ALPHA_t = SIGNAL_t × USD/JPY forward return (short JPY carry, long USD/JPY puts)
```

**Economic Mechanism:** Japan CPI beats during BOJ meeting week creates maximum hawkish surprise risk. The BOJ is already at an inflection point (moving from ZIRP); CPI surprise amplified by meeting proximity forces a binary: BOJ stays (JPY falls further) or BOJ hikes (JPY sharp rally, carry unwind, EM risk-off cascade). The optionality value of this binary is not priced at typical vol levels.

**Testable Prediction:** CPI beat + BOJ window → USD/JPY 10-day realized vol +3-5 vol points vs non-window periods; AND USD/JPY 1M 25-delta RR cheapens (market prices more JPY appreciation tail) within 3 trading days.

**Data Requirements:** Bloomberg Japan CPI actuals/consensus, JPY options data, BOJ meeting calendar, USD/JPY spot

---

## Hypothesis 5 [LOW PRIORITY]
**Factor:** Gold/TIPS Breakeven Divergence → Short-term Gold Reversal

**Construction:**
```
GOLD_RETURN_t = (Gold_t / Gold_{t-5}) - 1  (5-day momentum)
TIPS_BE_CHANGE_t = Δ(10Y TIPS breakeven)_t,5d
DIVERGENCE_t = GOLD_RETURN_t > +1% AND TIPS_BE_CHANGE_t < 0.05%
SIGNAL_t = DIVERGENCE_t (gold rallied but inflation expectations didn't confirm)
```

**Economic Mechanism:** Gold's primary driver is real yields and inflation expectations. When gold rallies but TIPS breakevens are flat (today's data: gold at $2380, TIPS stable), the gold move is likely driven by safe-haven flow or technical factors rather than inflation repricing. Historically, gold moves not confirmed by TIPS mean-revert faster than moves that are confirmed.

**Testable Prediction:** DIVERGENCE_t = True predicts gold -1 to -3% over next 10 trading days (vs confirmed moves which continue +0.5% on average). Sample: 2010-2026 gold/TIPS daily data.

---
*Generated by PENGYI-AI-008 | Pengyi Research Factory*
"""


def generate_hypotheses(news: str) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set. Use --demo for a no-key demo.")
    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=3000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Generate factor hypotheses from this macro news:\n\n{news}"}],
    )
    return message.content[0].text


def main():
    parser = argparse.ArgumentParser(description="PENGYI-AI-008: Macro News → Factor Hypothesis Agent")
    parser.add_argument("--input", "-i", type=str)
    parser.add_argument("--output", "-o", type=str)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    if args.demo:
        print("\n[DEMO MODE — no API key required]\n")
        output = DEMO_OUTPUT
    else:
        news = open(args.input, "r", encoding="utf-8").read() if args.input else sys.stdin.read()
        print("\nGenerating factor hypotheses...\n")
        output = generate_hypotheses(news)

    print(output)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"\nSaved to: {args.output}")


if __name__ == "__main__":
    main()
