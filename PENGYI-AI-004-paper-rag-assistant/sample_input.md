# Sample Paper Input

## Paper: "Deep Learning for Limit Order Book Forecasting" (Sample)

### Abstract
We propose a deep learning framework for forecasting mid-price movements in limit order book (LOB) data. Using a dataset of 10 liquid stocks from the NASDAQ exchange (2010-2020), we compare LSTM, Transformer, and CNN-LSTM hybrid architectures. Our best model achieves 62.3% directional accuracy at 10-event horizons (vs 53.1% LSTM baseline), with significant improvement in predicting large price movements (>3bps). We introduce a novel attention mechanism that learns to weight order flow imbalance at different price levels, achieving 0.87 Sharpe ratio in paper trading over a 6-month out-of-sample period.

### Key Contributions
1. Multi-level LOB attention mechanism (attends across 10 price levels)
2. Horizon-specific output heads for 1, 5, 10, 20 event forecasts
3. Benchmark dataset: 10 NASDAQ stocks, 4.2bn LOB snapshots
4. First systematic comparison of deep learning architectures on standardized LOB data

### Data
- NASDAQ ITCH 5.0 protocol data (tick-level)
- 10 large-cap stocks (AAPL, GOOGL, AMZN, META, MSFT, NVDA, TSLA, JPM, GS, BAC)
- 10-level order book depth (bid/ask price + volume at each level)
- Sample period: Jan 2010 – Dec 2020; out-of-sample: Jan – Jun 2021

### Results
- 10-event horizon accuracy: 62.3% (proposed) vs 53.1% (LSTM) vs 50.8% (logistic regression)
- Sharpe in paper trading: 0.87 (daily rebalance, no transaction costs)
- Best performance on high-volatility days (VIX > 25): 66.1% accuracy

## Question to answer:
How can this methodology be adapted for FX microstructure (spot USD/CNH) rather than equity LOB?
