# Pre-registration: tokenizer choice and character n-gram recovery of word frequency

Written before the full run. Nothing below changes after results are seen.
(Pilot runs at 1 MB were used only to test the code; their results are not used for any decision here.
Note: the workspace is not a git repository, so this file is not version-committed; its timestamp is the file's mtime.)

## Question
Does the choice of subword tokenizer (BPE vs. unigram LM) change how well a character-level
interpolated Kneser-Ney model predicts held-out English word frequency?

## Data
- Dataset: Salesforce/wikitext, config `wikitext-103-raw-v1`, pinned commit `b08601e04326c79dfdd32d625aee71d232d685c3`.
- Article-level split with seed 0 (numpy default_rng permutation over the training articles):
  - LM_STREAM: articles from the shuffle until about 20M normalized characters (tokenizer training and char-model training).
  - FREQ_TAIL: the next articles in the shuffle until about 5M word tokens. Disjoint from LM_STREAM.
  - DEV: official validation split (discount tuning only).
  - TEST: official test split (descriptive check only).

## Normalization (identical everywhere)
NFKC; no lowercasing; word = maximal run of `[A-Za-z0-9']+`, leading and trailing apostrophes stripped; all other characters dropped.

## Tokenizers (HF `tokenizers` 0.21.1)
- Pre-tokenizer: `Whitespace` for both algorithms.
- BPE: `models.BPE` with `BpeTrainer(vocab_size=V)`; unigram: `models.Unigram` with `UnigramTrainer(vocab_size=V)`.
- V in {8000, 16000}; realized vocabulary size is recorded.
- Replicates: for each (algorithm, V), 3 document-bootstrap resamples of LM_STREAM (seeds 1, 2, 3). Only the tokenizer training corpus is resampled; the char model is trained on the unresampled LM_STREAM.
- No continuation markers are used, so the "remove continuation markers" step is a no-op.
- Unknown pieces are written as a single UNK symbol.

## Character stream
Each word is segmented into pieces; the characters of each piece are concatenated; pieces are separated by PIECE_SEP = `|`; words are followed by WORD_SEP = ` `.
Sensitivity variant: the same without PIECE_SEP.
**Expected by construction (stated before the run):** without PIECE_SEP, both tokenizer arms yield the same character string for every word (the word itself). The sensitivity variant therefore gives d = 0 and cannot show a sign reversal. It is reported as degenerate, not as evidence. It shows that any tokenizer effect in this design passes only through the piece-boundary marker.

## Models
- Interpolated Kneser-Ney, single absolute discount D, orders n in {1, 3, 5} on the four primary streams; order 5 only on the replicates; order 5 on the no-subword reference (whole word as characters, no markers).
- Discount grid {0.5, 0.6, 0.7, 0.8, 0.9}, chosen once per model by DEV bits per symbol. Never tuned on FREQ_TAIL or TEST.

## Target and scores
- y = log(count of the word type in FREQ_TAIL). Analysed types: all types (count >= 1), and types with count >= 2.
- Score = log P of the segmented string plus WORD_SEP under the model, with left context padded by WORD_SEP. Words are never conditioned on neighbours.

## Metrics
- Spearman rho (ties averaged) of score with y.
- Median split: low = count <= median count, high = count > median count (median computed over the tail types).
- Count-bin strata (count 1, 2-3, 4-9, 10+): descriptive; rho is null where y is constant within the bin (count 1). Mean log-probability difference is always reported.
- Partial Spearman controlling for word length (rank-based residuals).
- Mechanism: Spearman of piece count with y, per tokenizer.
- References: order-1 model; no-subword order-5 model; length-only predictor (-length in characters).
- TEST check: Spearman of scores with TEST counts (descriptive, reported separately).

## Inference
- d = rho(BPE) - rho(unigram) at each V, order, and subset.
- Percentile bootstrap over word types, paired (both rho values use the same resampled types), 2000 resamples, seed fixed.
- Concentration test: d(low) - d(high), with independent stratified bootstraps of the two strata, 2000 resamples.

## Pre-registered decision rules
- **Primary comparison:** all-types d at each V, order 5 (the strongest char model). Orders 1 and 3 are secondary.
- **Threshold:** 0.02. A result counts as a difference only if |d| > 0.02 and the 95% CI excludes 0.
- **Inconclusive rule:** if the bootstrap half-width exceeds 0.01, the result at the 0.02 threshold is reported as inconclusive, not as a null.
- **Concentration prediction (stated before the run):** the difference is concentrated among below-median-frequency types, so d(low) - d(high) should be positive and its CI should exclude 0. The test is one-sided in spirit but reported two-sided.
- **Replicate variance:** SD of d across the 3 tokenizer replicates per (V, order 5); "not measured" if fewer than two replicates.
- **Multiple comparisons:** the primary and concentration tests are pre-registered; other subsets and orders are descriptive.

## Known limits (stated before the run)
- The tail is training-distribution text (disjoint articles), not the official test split. TEST is used only as a descriptive check.
- The 0.02 threshold is taken from the artifact plan. It is not derived from a power analysis; the bootstrap half-width is reported to judge it.
- The 4 GB memory target is a self-imposed cap. The slot has 16 GB.
