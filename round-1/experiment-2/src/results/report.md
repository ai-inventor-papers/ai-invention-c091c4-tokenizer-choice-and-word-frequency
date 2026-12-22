# Tokenizer pieces vs word frequency (BPE vs unigram, 8k and 16k)

## Question and scope

Does the choice of tokenizer (BPE or unigram) at vocabulary 8k or 16k change how much word-frequency information the segmentation carries? The signal measured is the piece count a tokenizer assigns to each held-out word. No character n-gram language model was trained, so this artifact does not test an n-gram model's own prediction. The per-word table (`results/word_table.csv`) is the handoff for a later step that adds that model.

Data: WikiText-103 raw (`Salesforce/wikitext`, revision `b08601e04326c79dfdd32d625aee71d232d685c3`). Tokenizers were trained on a 20M-word window of the train split (seed 0), with two further windows (seeds 1 and 2) for repeats. Word counts come from the full validation split, which is disjoint from training. Word types are alphabetic lowercase words of length 1 to 30: n = 16,432 types, of which 9,235 have count at least 2 and 7,197 have count 1. The kept token mass is 175,628, equal to the normalized validation token count.

## Results (primary seed 0, all 16,432 types, bootstrap 95% intervals, 2000 resamples)

| Tokenizer | R² of ln(count) on pieces | Spearman rho | Partial rho (length controlled) |
|---|---|---|---|
| BPE 8k | 0.250 [0.239, 0.261] | −0.553 [−0.565, −0.541] | −0.536 [−0.548, −0.524] |
| Unigram 8k | 0.133 [0.125, 0.140] | −0.432 [−0.444, −0.419] | −0.417 [−0.430, −0.404] |
| BPE 16k | 0.181 [0.172, 0.190] | −0.513 [−0.525, −0.502] | −0.494 [−0.506, −0.482] |
| Unigram 16k | 0.088 [0.081, 0.094] | −0.347 [−0.360, −0.333] | −0.331 [−0.345, −0.317] |
| Length-only baseline (piece = character length) | 0.042 [0.036, 0.048] | −0.167 [−0.182, −0.153] | undefined (see note) |

Paired differences (same resamples):

| Contrast | ΔR² [95% CI] | Δrho [95% CI] | Δpartial rho [95% CI] |
|---|---|---|---|
| BPE − unigram, 8k | +0.117 [0.108, 0.125] | −0.121 [−0.133, −0.110] | −0.119 [−0.130, −0.107] |
| BPE − unigram, 16k | +0.093 [0.086, 0.100] | −0.166 [−0.179, −0.154] | −0.163 [−0.176, −0.150] |
| BPE, 8k → 16k | −0.069 [−0.076, −0.062] | +0.040 [0.030, 0.049] | +0.042 [0.032, 0.052] |
| Unigram, 8k → 16k | −0.045 [−0.050, −0.041] | +0.085 [0.076, 0.094] | +0.086 [0.077, 0.096] |

Note on the length-only partial rho: when the piece count equals character length, the length-controlled partial correlation is identically undefined, so no value is reported.

## Robustness: types with count at least 2 (n = 9,235)

| Tokenizer | R² | rho | partial rho |
|---|---|---|---|
| BPE 8k | 0.204 | −0.552 | −0.529 |
| Unigram 8k | 0.094 | −0.368 | −0.350 |
| BPE 16k | 0.099 | −0.404 | −0.384 |
| Unigram 16k | 0.056 | −0.272 | −0.249 |
| Length-only | 0.053 | −0.188 | undefined |

## Within-length-bin slopes

Count-weighted mean of the OLS slope of ln(count) on piece count, over length bins with at least 50 types: BPE 8k −0.76, unigram 8k −0.30, BPE 16k −0.70, unigram 16k −0.28. Within the bins with a single fixed length (4 to 10 and 11 or more), the length-only slope is undefined, so the length-only weighted value (−0.27) comes from the 1–3 bin alone.

## Median stratification (descriptive, from the same CSV)

Split at the median count (2): for the 6,548 types above the median, rho is −0.49 (BPE 8k), −0.31 (unigram 8k), −0.31 (BPE 16k), −0.23 (unigram 16k). For the 9,884 types at or below the median, rho is −0.14, −0.14, −0.20, −0.13 in the same order.

## Repeats (tokenizer retraining on seeds 1 and 2)

Across the three training windows, R² and rho change by at most 0.004 for every tokenizer, so the variation from tokenizer training is small relative to the BPE-versus-unigram gap. Full values are in `results/method_out.json` under `repeats`.

## Outcome

The hypothesis threshold of 0.02 applies to the rho difference. Both bootstrap intervals for BPE minus unigram lie entirely below −0.02: −0.133 to −0.110 at 8k and −0.179 to −0.154 at 16k. So the tokenizer choice measurably changes the frequency signal that piece counts carry, in the direction of BPE carrying the stronger signal. This holds at both vocabulary sizes and with length partialled out.

The planned confirmation sign was that the length-only baseline has the largest R² for unigram. This did not hold: the length-only R² (0.042) is below every piece-count R², including 0.133 for unigram 8k. Piece counts therefore carry frequency information beyond word length. The unigram partial rho (−0.42 at 8k) is well away from zero.

## Deviations and limits

- Tokenizers: `tokenizers` 0.21.4 was used because 1.0.0 has no `trainers` module. Corpus loading uses `datasets` 3.6.0 with `huggingface_hub` below 1.0.
- Normalization: non-letter characters were replaced by spaces and text lowercased, so "don't" yields "don" and "t". The validation split has 175,628 normalized tokens, not the roughly 217k raw whitespace tokens.
- Training text is a 20M-word prefix (seed 0), not the full train split.
- Tokenizer repeats: 3 training windows (seeds 0, 1, 2). The spread across these is small, so the variance estimate is based on only three replicates.
- Unknown pieces ([UNK]) count as one piece. The 16k BPE model segments "the" as a single piece.
- Ties: most types have count 1 or 2, so the rank-based statistics involve many ties, handled by average ranks (scipy).
- Word-level statistics treat each type as an independent observation, so the bootstrap intervals assume types are exchangeable; this is a standard simplification and is not verified here.
- A character n-gram language model was not trained, so this report does not answer whether the tokenizer changes that model's prediction of word frequency.
