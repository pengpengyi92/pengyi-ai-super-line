# PENGYI-AI-003: Panda Bond Monitor

**ID:** PENGYI-AI-003 | **Author:** Pengyi | **Status:** MVP v1.0

## What it does

Monitors Panda bond (RMB-denominated bonds issued by foreign entities in China's interbank market) issuance and activity, extracting structured deal data with CNY internationalization signals.

## Three North Stars alignment

| North Star | Connection |
|---|---|
| Quant | Panda bond supply/demand as CNY internationalization factor; orderbook cover as domestic demand signal |
| AI Big Tech | Structured deal extraction pipeline; JSON output for downstream factor model integration |
| Academic | Paper seed: "Panda Bond Market Development and CNY Internationalisation: Supply-Demand Dynamics" |

## Quick start

```bash
pip install -r requirements.txt
python main.py --demo
python main.py --demo --json
export ANTHROPIC_API_KEY=<your_anthropic_api_key>
python main.py --input sample_input.md
```

## Output

Structured deal cards with: Issuer, Size, Tenor, Coupon, Orderbook Cover, vs-Offshore comparison, Signal, CNY direction. Plus Market Pulse and CNY Internationalization Signal sections.

## Pitch angle

Panda bond market expertise is rare outside China-specialist desks. This tool signals deep China fixed income knowledge combined with AI automation — differentiator for HKU MFin/PhD, HKMA internship, EM desk applications.
