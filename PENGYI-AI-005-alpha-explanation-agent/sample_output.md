# Sample Output — Quant Alpha Explanation Agent

Run `python main.py --demo` to see full output. Preview:

```
## Alpha Explanation: Momentum-Reversal Interaction Factor

### Economic Intuition
Enhanced momentum signal filtering crowded stocks.
Signal = MOM12_1 × sign(-REV1)
→ Winners with recent pullback: cleanest momentum signals

### Decay Analysis
- Raw MOM half-life: 6-12 months
- This interaction: 3-6 months (pullback filter reduces crowding → extends decay)

### Risk Regimes
| Regime | Behavior |
|---|---|
| Trend-following | Works well |
| Momentum crash | FAILS — correlation with crowded MOM during unwind |
| Choppy/mean-reverting | REV signal dominates, noisy |

### Research Hypothesis Seed
> Test whether IC is higher during high VIX regimes vs low VIX — pullback filter's
> value is largest when macro uncertainty is high (VIX > 20).
```
