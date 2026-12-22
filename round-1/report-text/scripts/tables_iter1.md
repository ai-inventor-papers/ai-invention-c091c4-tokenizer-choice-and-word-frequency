**Table 1. Order-5 character model, Spearman rho against held-out tail count, by vocabulary and frequency subset (2,000 paired bootstrap resamples).**

| Vocab | Subset | Types | rho BPE | rho unigram | d (BPE minus unigram) | 95% CI | Verdict at 0.02 |
|---|---|---|---|---|---|---|---|
| 8k | all types | 129,438 | 0.4368 | 0.4507 | -0.0139 | [-0.0162, -0.0116] | no difference at threshold 0.02 |
| 8k | count at least 2 | 78,313 | 0.4419 | 0.4707 | -0.0288 | [-0.0319, -0.0259] | difference at |d| > 0.02, CI excludes 0 |
| 8k | count at or below median (2) | 69,224 | 0.1022 | 0.0988 | +0.0034 | [-0.0004, +0.0070] | no difference at threshold 0.02 |
| 8k | count above median (2) | 60,214 | 0.4468 | 0.4826 | -0.0358 | [-0.0392, -0.0324] | difference at |d| > 0.02, CI excludes 0 |
| 16k | all types | 129,438 | 0.4569 | 0.4850 | -0.0281 | [-0.0303, -0.0259] | difference at |d| > 0.02, CI excludes 0 |
| 16k | count at least 2 | 78,313 | 0.4710 | 0.4984 | -0.0274 | [-0.0303, -0.0246] | difference at |d| > 0.02, CI excludes 0 |
| 16k | count at or below median (2) | 69,224 | 0.1045 | 0.1092 | -0.0047 | [-0.0087, -0.0010] | no difference at threshold 0.02 |
| 16k | count above median (2) | 60,214 | 0.4812 | 0.5019 | -0.0208 | [-0.0241, -0.0177] | difference at |d| > 0.02, CI excludes 0 |

**Table 2. All word types at each Kneser-Ney order (1, 3, 5): rho, d and its bootstrap interval.**

| Vocab | Order | rho BPE | rho unigram | d | 95% CI | Verdict at 0.02 |
|---|---|---|---|---|---|---|
| 8k | 1 | 0.1970 | 0.2294 | -0.0324 | [-0.0339, -0.0309] | difference at |d| > 0.02, CI excludes 0 |
| 8k | 3 | 0.2657 | 0.2863 | -0.0205 | [-0.0223, -0.0187] | difference at |d| > 0.02, CI excludes 0 |
| 8k | 5 | 0.4368 | 0.4507 | -0.0139 | [-0.0162, -0.0116] | no difference at threshold 0.02 |
| 16k | 1 | 0.2052 | 0.2373 | -0.0321 | [-0.0335, -0.0306] | difference at |d| > 0.02, CI excludes 0 |
| 16k | 3 | 0.2930 | 0.3254 | -0.0323 | [-0.0342, -0.0304] | difference at |d| > 0.02, CI excludes 0 |
| 16k | 5 | 0.4569 | 0.4850 | -0.0281 | [-0.0303, -0.0259] | difference at |d| > 0.02, CI excludes 0 |

**Table 3. Order 5 by held-out count bin. rho is undefined where the count is constant (count 1). The last column of each vocabulary is the mean per-type log-probability, BPE minus unigram.**

| Count | Types | 8k rho BPE | 8k rho unigram | 8k mean log-prob diff | 16k rho BPE | 16k rho unigram | 16k mean log-prob diff |
|---|---|---|---|---|---|---|---|
| 1 | 51,125 | n/a | n/a | +0.0644 | n/a | n/a | +0.5063 |
| 2 to 3 | 27,965 | 0.0567 | 0.0593 | +0.1405 | 0.0594 | 0.0672 | +0.3283 |
| 4 to 9 | 21,973 | 0.0881 | 0.0957 | +0.1875 | 0.0889 | 0.1156 | +0.0735 |
| 10 or more | 28,375 | 0.4809 | 0.5170 | -0.3220 | 0.5233 | 0.4880 | -0.3758 |

**Table 4a. Tokenizer retraining only: order 5, d per tokenizer replicate (three resampled corpora) and its standard deviation.**

| Vocab | d per replicate | SD |
|---|---|---|
| 8k | -0.0130, -0.0126, -0.0146 | 0.0010 |
| 16k | -0.0265, -0.0267, -0.0273 | 0.0004 |

**Table 4b. Independent re-derivation from the saved per-type table (scipy, 200 resamples) and permuted-label placebo (target permuted across types, same permutation for both tokenizers).**

| Vocab | d published | d re-derived | d placebo | placebo 95% CI | placebo CI excludes 0 |
|---|---|---|---|---|---|
| 8k | -0.0139 | -0.0139 | -0.0010 | [-0.0035, +0.0011] | False |
| 16k | -0.0281 | -0.0281 | -0.0002 | [-0.0030, +0.0019] | False |

**Table 4c. Reference predictors and the boundary-marker control (all types).**

| Predictor or control | rho | d |
|---|---|---|
| Length-only predictor (characters), all types | 0.1011 | n/a |
| Whole-word character model, order 5, no subword markers | 0.4945 | n/a |
| Boundary marker removed, both tokenizers, order 5 | 0.4945 | +0.0000 |

**Table 4d. Descriptive check on the official WikiText-103 test split, order 5 (not used for any decision).**

| Vocab | rho BPE (test) | rho unigram (test) |
|---|---|---|
| 8k | 0.3462 | 0.3648 |
| 16k | 0.3630 | 0.3801 |

**Table 5. Pre-registered concentration statistic, d(low) minus d(high), order 5. The sign is the literal test; the components show where the difference lies.**

| Vocab | d low | d high | d(low) minus d(high) | 95% CI |
|---|---|---|---|---|
| 8k | +0.0034 | -0.0358 | +0.0393 | [+0.0341, +0.0445] |
| 16k | -0.0047 | -0.0208 | +0.0161 | [+0.0108, +0.0210] |

**Table 6. Chosen absolute discount D (from the validation split) and dev-set bits per symbol at that D. Bits per symbol are not comparable across tokenizers: the two streams have different symbol counts, shown in the last column.**

| Vocab | Order | Tokenizer | D | Dev bits per symbol | Dev symbols |
|---|---|---|---|---|---|
| 8k | 1 | BPE | 0.5 | 4.9449 | 1,125,593 |
| 8k | 1 | unigram | 0.5 | 4.9843 | 1,157,734 |
| 8k | 3 | BPE | 0.5 | 2.9654 | 1,125,593 |
| 8k | 3 | unigram | 0.5 | 2.9282 | 1,157,734 |
| 8k | 5 | BPE | 0.9 | 2.0549 | 1,125,593 |
| 8k | 5 | unigram | 0.9 | 1.9779 | 1,157,734 |
| 16k | 1 | BPE | 0.5 | 5.1118 | 1,102,314 |
| 16k | 1 | unigram | 0.5 | 5.1598 | 1,142,224 |
| 16k | 3 | BPE | 0.5 | 2.9871 | 1,102,314 |
| 16k | 3 | unigram | 0.5 | 2.9481 | 1,142,224 |
| 16k | 5 | BPE | 0.9 | 2.0616 | 1,102,314 |
| 16k | 5 | unigram | 0.9 | 1.9900 | 1,142,224 |

**Table 7. Piece counts of the tail word types under each tokenizer, and their Spearman correlation with log tail count.**

| Vocab | Tokenizer | Mean pieces per type | Median pieces | Spearman, pieces vs log count |
|---|---|---|---|---|
| 8k | BPE | 2.893 | 3 | -0.3560 |
| 8k | unigram | 3.447 | 3 | -0.3807 |
| 16k | BPE | 2.586 | 2 | -0.4197 |
| 16k | unigram | 3.016 | 3 | -0.4405 |

**Table 8. Piece count as a predictor of ln(validation count), all 16,432 word types. Point estimate and 95% bootstrap interval (2,000 resamples).**

| Tokenizer | R squared | Spearman rho | Partial rho (length controlled) |
|---|---|---|---|
| BPE 8k | 0.250 [0.239, 0.261] | -0.553 [-0.565, -0.541] | -0.536 [-0.548, -0.524] |
| Unigram 8k | 0.133 [0.125, 0.140] | -0.432 [-0.444, -0.419] | -0.417 [-0.430, -0.404] |
| BPE 16k | 0.181 [0.172, 0.190] | -0.513 [-0.525, -0.502] | -0.494 [-0.506, -0.482] |
| Unigram 16k | 0.088 [0.081, 0.094] | -0.347 [-0.360, -0.333] | -0.331 [-0.345, -0.317] |
| Length only (piece = character) | 0.042 [0.036, 0.048] | -0.167 [-0.182, -0.153] | undefined |

**Table 9. Paired differences on the same bootstrap resamples: R squared, rho and partial rho, with 95% intervals.**

| Contrast | Delta R squared | Delta rho | Delta partial rho |
|---|---|---|---|
| BPE minus unigram, 8k | +0.117 [+0.108, +0.125] | -0.122 [-0.132, -0.110] | -0.119 [-0.130, -0.107] |
| BPE minus unigram, 16k | +0.093 [+0.086, +0.100] | -0.166 [-0.179, -0.154] | -0.163 [-0.176, -0.150] |
| BPE, 16k minus 8k | -0.069 [-0.076, -0.062] | +0.040 [+0.030, +0.049] | +0.042 [+0.032, +0.052] |
| Unigram, 16k minus 8k | -0.045 [-0.050, -0.040] | +0.085 [+0.076, +0.094] | +0.086 [+0.077, +0.096] |

**Table 10. Robustness: word types with count at least 2 (9,235 types), point estimates.**

| Tokenizer | R squared | Spearman rho | Partial rho |
|---|---|---|---|
| BPE 8k | 0.204 | -0.552 | -0.529 |
| Unigram 8k | 0.094 | -0.368 | -0.350 |
| BPE 16k | 0.099 | -0.404 | -0.384 |
| Unigram 16k | 0.056 | -0.272 | -0.249 |
| Length only | 0.053 | -0.188 | undefined |

**Table 11. Spearman rho by stratum split at the median count (2): above median (6,548 types) and at or below median (9,884 types).**

| Tokenizer | rho, count above median | rho, count at or below median |
|---|---|---|
| BPE 8k | -0.491 | -0.143 |
| Unigram 8k | -0.309 | -0.142 |
| BPE 16k | -0.308 | -0.202 |
| Unigram 16k | -0.230 | -0.132 |

**Table 12. Tokenizer retraining on three training windows (seeds 0, 1, 2): R squared / Spearman rho for each tokenizer.**

| Window | BPE 8k | Unigram 8k | BPE 16k | Unigram 16k |
|---|---|---|---|---|
| seed 0 (primary) | 0.250 / -0.553 | 0.133 / -0.432 | 0.181 / -0.513 | 0.088 / -0.347 |
| seed 1 | 0.251 / -0.554 | 0.134 / -0.433 | 0.183 / -0.517 | 0.087 / -0.344 |
| seed 2 | 0.250 / -0.553 | 0.135 / -0.434 | 0.182 / -0.517 | 0.088 / -0.348 |

**Table 13. Count-weighted mean within-length-bin OLS slope of ln(count) on piece count (length bins with at least 50 types).**

| Tokenizer | Count-weighted mean slope |
|---|---|
| BPE 8k | -0.761 |
| Unigram 8k | -0.300 |
| BPE 16k | -0.696 |
| Unigram 16k | -0.276 |
