# Sub-word tokenizer choice and character-level prediction of held-out word frequency

## Question and answer

How does the choice of sub-word tokenizer, byte-pair encoding (BPE) versus unigram language model, change how well a character-level interpolated Kneser-Ney (KN) model predicts held-out word frequency? Each word type is represented as its tokenizer pieces joined by pipe symbols, then scored by an interpolated KN model over that character string. The metric is the Spearman rank correlation between the total log-probability score and the log held-out tail count across word types. The difference d = rho(BPE) minus rho(unigram) is negative when unigram correlates better.

The tokenizer does change the correlation. At vocabulary size 16,000, unigram correlates better than BPE by about 0.022 on average across three draws, and all three draws replicate the pre-registered gap. At vocabulary size 8,000, unigram also correlates better, but the mean gap is about 0.009, below the pre-registered 0.02 threshold. At order 5, partial Spearman correlation controlling for piece count and word length removes most of the 8k gap but not the 16k gap. At order 3, the same partial control enlarges the gap to about -0.05 at 8k and -0.07 at 16k. The partial-control result therefore depends on the order, and the piece-count and word-length confound remains an open issue. The per-symbol score comparison reverses sign, so the direction of the gap depends on the normalization used.

## Method

The corpus is Salesforce/wikitext, config wikitext-103-raw-v1, revision b08601e. Text is NFKC-normalized, not lowercased. Articles are split at title lines and shuffled into three disjoint draws with independent random seeds. Each draw provides a language-model training stream of about 20 million normalized characters and a held-out tail of about 5 million word tokens. A word is a maximal run of letters and digits with interior apostrophes.

Both tokenizers are trained with HuggingFace tokenizers 0.21.1, Whitespace pre-tokenization, at matched vocabulary sizes 8,000 and 16,000. Each word type is tokenized, its pieces are joined with pipe symbols, and the resulting character string is scored by an interpolated KN model (absolute discount, end-of-word symbol, beginning-of-string padding) at orders 1, 3, and 5. The primary metric is order-5 total log-probability. The discount is chosen on the official validation split (about 217k word tokens) from a grid of 0.5 to 0.9. Bootstrap intervals use 2,000 paired resamples over word types with percentile 95 percent intervals.

Pre-registration (preregistration.md, SHA-256 f0231fb0...) specifies that a draw replicates the 16k gap if d is at or below -0.02 and its 95 percent interval excludes zero. The 8k verdict compares the mean across draws with 0.02.

## Draws

| Draw | LM stream chars | Tail tokens | Tail word types |
|------|-----------------|-------------|-----------------|
| 0    | 20,018,582      | 5,003,565   | 129,341         |
| 1    | 20,006,083      | 5,007,840   | 131,950         |
| 2    | 20,024,218      | 5,005,593   | 129,649         |

## Primary results: order-5 total score

| Vocab | Draw | d       | 95% interval        | Replicates |
|-------|------|---------|---------------------|------------|
| 8,000 | 0   | -0.0091 | [-0.0112, -0.0071]  | no         |
| 8,000 | 1   | -0.0084 | [-0.0104, -0.0063]  | no         |
| 8,000 | 2   | -0.0083 | [-0.0105, -0.0064]  | no         |
| 16,000| 0   | -0.0214 | [-0.0236, -0.0192]  | yes        |
| 16,000| 1   | -0.0225 | [-0.0244, -0.0204]  | yes        |
| 16,000| 2   | -0.0226 | [-0.0247, -0.0205]  | yes        |

At 8k the mean d is -0.0086 (SD 0.0004), below the 0.02 threshold. Zero of three draws meet the replication rule. At 16k the mean d is -0.0222 (SD 0.0007), and three of three draws replicate.

For draw 0 at 16k, rho(BPE) is 0.508 and rho(unigram) is 0.530. At 8k the values are 0.481 and 0.490.

## Order-3 total score

At 8k the mean d is -0.0140 (SD 0.0005). At 16k the mean d is -0.0275 (SD 0.0008). All six bootstrap intervals exclude zero.

## Partial Spearman correlation (controlling piece count and word length)

| Order | Vocab | Draw | Partial d | 95% interval        |
|-------|-------|------|-----------|---------------------|
| 5     | 8,000 | 0   | -0.0027   | [-0.0072, +0.0015]  |
| 5     | 8,000 | 1   | -0.0048   | [-0.0090, -0.0006]  |
| 5     | 8,000 | 2   | -0.0028   | [-0.0070, +0.0012]  |
| 5     | 16,000| 0   | -0.0218   | [-0.0264, -0.0173]  |
| 5     | 16,000| 1   | -0.0175   | [-0.0221, -0.0127]  |
| 5     | 16,000| 2   | -0.0197   | [-0.0243, -0.0151]  |
| 3     | 8,000 | 0   | -0.0515   |                     |
| 3     | 8,000 | 1   | -0.0526   |                     |
| 3     | 8,000 | 2   | -0.0521   |                     |
| 3     | 16,000| 0   | -0.0694   |                     |
| 3     | 16,000| 1   | -0.0641   |                     |
| 3     | 16,000| 2   | -0.0675   |                     |

At order 5, the mean partial d at 8k is -0.0034 (SD 0.0012), so piece count and word length remove most of the 8k gap. At 16k the mean partial d is -0.0197 (SD 0.0022), so the gap persists after controlling for these variables. At order 3, the partial control enlarges the gap rather than shrinking it: the mean partial d is about -0.052 at 8k (raw -0.0140) and about -0.067 at 16k (raw -0.0275). The partial-control result is therefore order-dependent, and the piece-count and word-length confound is reported as an open issue rather than a single clean adjustment.

## Per-symbol score (order 5)

| Vocab | Draw | d        | 95% interval        |
|-------|------|----------|---------------------|
| 8,000 | 0   | +0.0179  |                     |
| 8,000 | 1   | +0.0190  |                     |
| 8,000 | 2   | +0.0183  |                     |
| 16,000| 0   | +0.0013  | [-0.0014, +0.0039]  |
| 16,000| 1   | +0.0044  | [+0.0017, +0.0071]  |
| 16,000| 2   | +0.0027  | [+0.0002, +0.0054]  |

The sign reverses compared with the total-score comparison. At 8k the mean per-symbol d is +0.0184, with BPE scoring higher per symbol. At 16k the mean is +0.0028, and the interval includes zero for draw 0. Partial per-symbol d (controlling piece count and word length) is -0.0144 (mean) at 16k and -0.0053 at 8k.

## Pilot results (draw 0, order-5 total)

| Stream size | Vocab  | d       | 95% interval        |
|-------------|--------|---------|---------------------|
| 1 MB        | 8,000  | -0.0004 | [-0.0025, +0.0017]  |
| 1 MB        | 16,000 | +0.0075 | [+0.0053, +0.0098]  |
| 5 MB        | 8,000  | -0.0110 | [-0.0131, -0.0090]  |
| 5 MB        | 16,000 | -0.0176 | [-0.0198, -0.0154]  |

The gap is small or reversed at 1 MB and grows with more data. The 16k cell at 1 MB is unreliable because the unigram vocabulary reached only 10,993 pieces, not the target 16,000.

## Discount grid sensitivity

A wide grid (0.10 to 0.95 in steps of 0.05, plus 0.99) produced d values within 0.0005 of the primary d at both vocabulary sizes across all draws. The optimum shifted for some fits (for example, 0.75 instead of 0.8 for unigram at 16k in some draws), but both verdicts are unchanged. The order-5 optimum sat in the interior of the primary grid for every fit (values 0.7 or 0.8). Order-1 and order-3 optima sat on the upper boundary 0.9 for several fits.

Order-1 point estimates (no interval) range from about -0.017 to -0.025 across draws at both sizes, so the tokenizer effect is visible already at order 1.

## Count >= 2 subset (order-5 total, point estimate)

At 8k: -0.0237, -0.0224, -0.0232 (draws 0, 1, 2). At 16k: -0.0252, -0.0267, -0.0283. The gap grows when hapax legomena are excluded.

## Placebo

Tail counts permuted across word types (fixed seed, draw 0, 16k, order-5 total): d = -0.0020, bootstrap interval [-0.0044, +0.0004]. The interval contains zero, as expected for a null relationship.

## Audit

An independent re-derivation (audit_rederive.py, using scipy spearmanr on the saved per-type table) recovered draw 0 16k order-5 d = -0.0214279, matching the stored value to 1.1e-10 (tolerance 1e-6).

## Reproduction check

A comparison against the prior run's reference values (-0.0139 at 8k, -0.0281 at 16k, tolerance 0.005) found the 8k observed d of -0.0091 within tolerance (difference 0.0048, close to the edge) and the 16k observed d of -0.0214 outside tolerance (difference 0.0067). The 16k comparison is a miss. The pipeline was not tuned toward the reference values. Possible reasons include different article draws, different unknown-character handling, and different end-symbol and padding choices.

## Sanity checks

KN probabilities over the predicted character vocabulary sum to 1 within 2.2e-16 for 20 contexts per model. Pieces concatenate back to words (asserted). Pipe count equals piece count minus one (asserted). Scored symbols equal string length plus one (asserted). The partial Spearman computation matches a direct least-squares residual computation (scipy, smoke test). The weighted-rank bootstrap engine matches a re-ranking of the expanded resample (max gap 1.9e-16). Peak memory was about 1.75 GB per fit, under the 4 GB guard.

## Deviations and choices

1. Both trainers include a special "<unk>" token so that out-of-alphabet characters can be encoded. The plan did not name this token.
2. The end-of-word symbol plays the role of the separating space. No literal space symbol occurs because words contain no spaces.
3. Word length used for the partial control is the number of characters in the word itself. String length (with pipes) is recorded separately in the per-type CSVs.
4. Unseen characters (not in the language-model alphabet) are mapped to one UNK symbol in the character model for both tokenizers. BPE represents them as an "<unk>" piece mapped to a private-use character, while unigram keeps the raw character as a piece. Between 452 and 687 BPE word types carry an "<unk>" piece per fit. Unigram has none. This is a representation difference, reported and not corrected.
5. The bootstrap ran at 2,000 resamples as planned. An earlier attempt at 200 resamples (due to machine load) was discarded. The run log records the change and reversal.
6. The wide discount grid was run for every fit, not only draw 0.
7. The pre-registration was not edited after the first draw ran.

## Caveats

Results are from WikiText-103 (English Wikipedia) only. Three draws give only a rough spread of the effect. The 0.02 threshold was inherited from the prior plan without a power analysis. The 1 MB pilot cell at 16k is unmatched because the unigram vocabulary did not reach 16,000 pieces. No external corpus was tested. The partial-control result is order-dependent; the order-5 and order-3 partial results point in different directions relative to the raw gap.

## Files

- preregistration.md (pre-registration, hash in run_log.txt)
- method.py (all stages)
- audit_rederive.py (independent re-derivation)
- run_log.txt (timestamped log)
- results/draws.json (article ids and sizes per draw)
- results/draw{k}_V{V}.json (per-draw metrics, discount selection, sensitivity)
- results/draw{k}_V{V}_pertype.csv (per word type scores, 6 files)
- results/summary.csv (d, interval, replication flag)
- results/aggregate.json (mean, SD, replication count)
- results/pilot.json
- results/placebo.json
- results/audit_rederive.json
- results/smoke.json
