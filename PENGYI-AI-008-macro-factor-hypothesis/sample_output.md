# Sample Output — Macro Factor Hypothesis Agent

Run `python main.py --demo` to see full output. Preview:

```
# Macro Factor Hypotheses — 2026-06-06

## Hypothesis 1 [HIGH PRIORITY]
**Factor:** Fed Minutes Sentiment Score × Multi-Asset Returns
SIGNAL = NLP dovishness score × 30-day forward [UST/SPX/Gold/DXY]
Prediction: Dovish minutes → 10Y -5 to -15bp, SPX +1-3%, DXY -1 to -2%

## Hypothesis 2 [HIGH PRIORITY]
**Factor:** CNH Onshore-Offshore Spread → EM FX Vol Regime
SIGNAL = spread >60bps → EM FX vol basket next 5-10 days
Prediction: >60bp spread → +0.5-2 vol pts in EM FX implied vol basket

## Hypothesis 3 [MEDIUM PRIORITY]
**Factor:** Curve Steepening × Credit Spread Co-movement Breakdown
SIGNAL = 60-day rolling corr(curve, credit) < 20th percentile
Prediction: Decorrelation → higher cross-asset realized vol +0.5-1 units
```
