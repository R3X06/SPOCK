### Results (measured, 10 questions per model)

Setup: one model loaded at a time (`keep_alive: 0`), temperature 0, seed 42, `num_predict: 800`.
Full answers and per-answer scores: [results/answers.md](results/answers.md).

| Quant | Size | Predicted tok/s | Measured tok/s | Prediction error | Mean quality (1-5) |
|---|---|---|---|---|---|
| Q4_K_M | 1.9 GB | ~11 | 11.7 | +6% | 3.7 |
| Q5_K_M | 2.2 GB | ~9.5 | 11.3 | +19% | 3.7 |
| Q8_0 | 3.3 GB | ~6.3 | 6.0 | −5% | 3.8 |

Speed varied 10–20% between runs (an earlier run measured 10.8 / 10.1 / 7.6), so treat these as approximate.

Quality scoring rubric: 5 = correct, complete, clear · 4 = correct, small gaps · 3 = mostly right, missing something important · 2 = partly wrong · 1 = wrong or made up.

### Findings

1. **Quality is a tie.** 3.7 / 3.7 / 3.8 is within the noise of 10 questions and one human judge. Higher precision did not give noticeably better answers.
2. **All three models hallucinate Singapore-specific facts the same way.** Every model invented a wrong NRIC format (real format: letter + 7 digits + check letter, e.g. S1234567D). None mentioned that the Model AI Governance Framework is voluntary or that Singapore's PDPA applies to AI training data. A better quantisation does not fix missing knowledge; giving the model the source documents (RAG, Week 2) should.
3. **Repetition loop.** Q4 got stuck repeating the same line in the NRIC answer and only stopped at the 800-token cap. This shows why the gateway needs a `max_tokens` cap (OWASP LLM10: Unbounded Consumption).
4. **Q5 runs nearly as fast as Q4.** The size rule predicted Q5 about 14% slower; measured, it was about 4% slower. Q4's tighter packing costs extra compute to unpack, which offsets part of its memory saving.

### Known limitations

- **RAM pressure:** with all three models loaded at once, Q8 dropped to 3.9 tok/s (vs 9.2 alone). Fixed by loading one model at a time.
- **Thermal throttling:** speed fell during long runs (Q4: about 13 → 9 tok/s) as the laptop heated up. Models tested later in a run are at a disadvantage. Better: alternate the order, or pause between models.
- **Small sample:** 10 questions, one judge. Week 2 replaces this with an automated test set (DeepEval).

### Decision

I chose **Q4_K_M** because quality tied across all three quantisations, Q4 was the fastest, and it uses the least RAM, which leaves headroom for the embedding model and vector store added in Week 2.