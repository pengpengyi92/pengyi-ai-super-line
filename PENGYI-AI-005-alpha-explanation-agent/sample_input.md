# Sample Alpha Input

## Alpha: Analyst Revision Momentum with Coverage Density Adjustment

**Formula:**
```
REVISION_MOMENTUM_i,t = (EPS_consensus_{t} - EPS_consensus_{t-3m}) / |EPS_consensus_{t-3m}|
  (3-month EPS estimate revision, normalized by absolute level)

COVERAGE_DENSITY_i,t = Number of active analysts covering stock i at time t

ADJUSTED_SIGNAL_i,t = REVISION_MOMENTUM_i,t × log(COVERAGE_DENSITY_i,t + 1)
  (upward revisions from more analysts carry higher weight)
```

**Universe:** Russell 1000
**Rebalance:** Monthly
**Neutralization:** Sector, market cap

**Hypothesis:** Upward EPS revisions are more informative when backed by more analysts because:
1. Higher coverage → more diverse information sources → consensus revision is harder to achieve → more signal when it occurs
2. Low-coverage stocks have noisy estimate revisions (1 analyst changes view ≠ consensus shift)
3. Logarithmic scaling prevents mega-cap (100+ analysts) from dominating

**Related work:** Loh & Mian (2006) — analyst forecasting skill; Livnat & Mendenhall (2006) — earnings surprise and analyst revision interaction.
