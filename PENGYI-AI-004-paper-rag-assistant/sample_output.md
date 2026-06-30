# Sample Output — Research Paper RAG Assistant

Run `python main.py --demo` to see full output. Preview:

```
## Paper Summary: Attention Is All You Need

**Core Innovation**: Replaces recurrence (LSTM/GRU) with pure self-attention.
Key math: Attention(Q,K,V) = softmax(QK^T/√d_k)V
Limitation: O(n²) complexity for long sequences.

---

## Your Question: Transformer for Quant Time Series?

**Direct applications**:
1. Alpha factor attention: cross-sectional factor interactions
2. Multi-asset correlation: attention matrix = dynamic pairwise relationships
3. Event-driven returns: arbitrary past positions (vs RNN sequential constraint)
4. Order book dynamics: self-attention on bid-ask sequences

**Key papers**: Temporal Fusion Transformer, Informer, FinBERT

**Research hypothesis seed**:
> Does cross-asset attention weight stability predict factor crowding?
```
