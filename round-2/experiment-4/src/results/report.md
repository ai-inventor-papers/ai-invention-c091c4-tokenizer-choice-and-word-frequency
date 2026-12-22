# Tokenizer gap with tuned smoothing: results

## Verdict (pre-registered headline: order-5, 16k vocabulary, discount D* chosen on validation)

- d = rho_BPE - rho_unigram = **-0.0226**, paired word-type bootstrap 95% CI [-0.0247, -0.0203] (2000 resamples, 128,681 tail word types).
- Chosen discounts are interior to the grid: D*_BPE = 0.90, D*_unigram = 0.85.
- The pre-registered rule gives label **effect-present** (|d| > 0.02 and the interval excludes zero). This is one data draw only, and it does not generalise on its own; see caveats.
- **Calibration failed.** Against the prior fixed-grid values, order-5 d differs by 0.0066 (8k; ours -0.0073 vs prior -0.0139) and 0.0056 (16k; ours -0.0225 vs prior -0.0281). Both exceed the 0.002 tolerance, so the extended-grid numbers are **not comparable** to the prior run. Both are reported side by side; no scoring convention was tried to close the gap.
- **Sign check on the official test split (descriptive, D* from validation):** at 16k, order 5 gives d = +0.0223 (CI [+0.0175, +0.0270]), the opposite sign to the tail result. At 8k, order 5 gives d = -0.0109 (CI [-0.0159, -0.0059]), which agrees with the tail. The test split has 60 articles and 20,978 types, so the sign disagreement is not resolved here.

## Interpretation

The tokenizer effect on character n-gram ranking of word frequencies is non-zero on the tail sample at both vocabulary sizes and most orders, but it is small (|d| roughly 0.01-0.03 on Spearman scale) and its sign is not stable across the two article samples at 16k. The honest reading is that the tokenizer effect is measurable in one draw and sign-unstable across draws. It does not establish a population-level direction.

## Calibration (fixed grid {0.5,...,0.9}, D chosen on validation within that grid)

| vocab | order | d (fixed grid) | prior d | abs diff | comparable (tol 0.002) |
|---|---|---|---|---|---|
| 8000 | 5 | -0.00727 | -0.0139 | 0.0066 | no |
| 16000 | 5 | -0.02252 | -0.0281 | 0.0056 | no |

Order-5 values under the extended-grid D* are nearly identical (-0.00727 and -0.02259), so the grid choice is not the cause of the gap. The gap is likely from unstated prior conventions (split procedure, word regex, scoring context, tokenizer library version: 0.23.1 used, plan named 0.21.1).

## Tables (tail sample, 128,681 word types, Spearman rho with log tail count)

| vocab | order | D* BPE / uni | rho BPE | rho uni | d [95% CI] | d, types with count >= 2 |
|---|---|---|---|---|---|---|
| 8000 | 1 | 0.995 / 0.995 | 0.2590 | 0.2854 | -0.0265 [-0.0280, -0.0249] | -0.0341 |
| 8000 | 3 | 0.995 / 0.995 | 0.3053 | 0.3135 | -0.0082 [-0.0099, -0.0063] | -0.0227 |
| 8000 | 5 | 0.80 / 0.80 | 0.4511 | 0.4584 | -0.0073 [-0.0095, -0.0051] | -0.0236 |
| 16000 | 1 | 0.995 / 0.995 | 0.2896 | 0.3101 | -0.0205 [-0.0221, -0.0189] | -0.0101 |
| 16000 | 3 | 0.995 / 0.995 | 0.3260 | 0.3504 | -0.0244 [-0.0262, -0.0225] | -0.0271 |
| 16000 | 5 | 0.90 / 0.85 | 0.4670 | 0.4896 | -0.0226 [-0.0247, -0.0203] | -0.0258 |

Test split (descriptive, same D*): 8000 order 5 d = -0.0109; 16000 order 5 d = +0.0223; order 3 at 16k d = +0.0258; order 1 at 16k d = +0.0465.

Placebo (tail counts permuted across types, order 5, D*): 8k d = -0.0018 [-0.0043, +0.0008]; 16k d = -0.0016 [-0.0043, +0.0011]. Both |d| < 0.005, so the pipeline passes the placebo check.

## Discount selection (validation only)

- Order 1: D* hits the grid edge (0.995) for both tokenizers at both sizes. The curve is flat, with a bit-difference margin below 2e-5, so order 1 is not informative about D.
- Order 3: D* = 0.995 (edge-bound) for both tokenizers at both sizes. Order-3 values are therefore bound by the grid and are reported only as such.
- Order 5: D* is interior (0.80-0.90), with margins to the second-best D of 0.0001-0.0010 bits per character. The argmin is not a single noisy point, but the margins are small.

## Tokenizer statistics

| tokenizer | vocab | LM symbols | val symbols | mean pieces per tail type | tail types with unk |
|---|---|---|---|---|---|
| BPE | 8000 | 25,028,421 | 1,131,781 | 3.02 | 625 |
| unigram | 8000 | 25,588,713 | 1,161,840 | 3.61 | 0 |
| BPE | 16000 | 24,484,395 | 1,104,966 | 2.67 | 625 |
| unigram | 16000 | 25,194,511 | 1,142,825 | 3.13 | 0 |

Validation words are identical across tokenizers (183,690). Symbol counts differ, and they are reported above.

## Caveats

1. **One data draw.** The bootstrap resamples word types, not articles. The article sample (1,164 LM, 1,740 tail) is fixed. The test split gives a different sign at 16k, which means article-level variance is not captured by the reported intervals.
2. **Piece count is not controlled.** A total log-probability tracks piece count mechanically. BPE produces fewer pieces per word, so part of d may reflect length, not segmentation quality. A per-symbol or length-matched analysis belongs to a sibling artifact.
3. **Scoring convention.** Each word is scored in isolation with a leading space as the only history. Character-level KN is trained on the continuous rendered LM stream with pieces separated by '|' and words by spaces.
4. **Calibration mismatch** (see above). The extended-grid numbers are reported, but they are not comparable to the prior run.
5. **Edge-bound order-3 discounts.** Order-3 D* sits at the grid edge for all four configurations. The grid was not extended in this round.
6. **Unknown symbols.** BPE leaves 625 tail types with '<unk>' pieces (no byte fallback); unigram has none. This is a small but real asymmetry.
