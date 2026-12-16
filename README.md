# Sovereign RAG Assistant

A small assistant that answers questions about Singapore's public AI governance documents, running entirely on my own machine.

## Week 1: Quantisation comparison

**Machine:** Dell Latitude, i7-1355U, 16 GB RAM, CPU only
**Model:** qwen2.5:3b-instruct, 10 questions (`scripts/questions.txt`), temperature 0, seed 42

### Prediction (before measuring)

Rule: on CPU, every token needs all weights read from RAM, so speed ≈ 1 ÷ model size.

| Quant | Size | Size vs Q4 | Predicted tok/s |
|---|---|---|---|
| Q4_K_M | 1.9 GB | 1.0× | ~11 |
| Q5_K_M | 2.2 GB | 1.1578× | ~9.5 |
| Q8_0 | 3.3 GB | 1.7368× | ~6.333|

### First check (2 questions, Q4 vs Q8)

Same question for both models, temperature 0, seed 42. Speed = `eval_count ÷ eval_duration` (generation only, excludes model load time).

| Question | Q4_K_M tok/s | Q8_0 tok/s | Q8 ÷ Q4 |
|---|---|---|---|
| What does IMDA stand for? | 9.9 | 7.5 | 0.76 |
| What year was the PDPA passed? | 9.0 | 7.6 | 0.84 |

**Prediction vs reality:** the size rule predicted Q8 at about 0.57× Q4's speed (1 ÷ 1.74). I measured about 0.8×, so Q8 is faster than predicted.

**Why:** the rule assumes the CPU only waits for memory. But Q4 weights must be unpacked (dequantised) before use, which costs extra compute. Q8's simpler format is cheaper to unpack. Real CPU speed is partly memory-bound and partly compute-bound.

**Noise:** Q4 alone ranged from 9.0 to 11.8 tok/s across runs (same settings), so single runs are unreliable. The full test averages 10 questions per model.

### Results (measured)

| Quant | Measured tok/s | Prediction error | Mean quality (1-5) |
|---|---|---|---|
| Q4_K_M | ___ | ___ | ___ |
| Q5_K_M | ___ | ___ | ___ |
| Q8_0 | ___ | ___ | ___ |

### Decision

I chose ______ because ______.