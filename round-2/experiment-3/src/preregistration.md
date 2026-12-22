# Preregistration: tokenizer gap under piece-count control (gen_art_experiment_3)

Written before any tail-type count or statistic was computed.

## Data pin
- Dataset: Salesforce/wikitext, config wikitext-103-raw-v1, resolved commit b08601e04326c79dfdd32d625aee71d232d685c3
  (files: train-00000/00001-of-00002.parquet, validation, test). Record of the hash is in results/method_out.json.
- Normalization: NFKC applied to each article before any word extraction. No lowercasing.
- Article boundary: a line whose text starts with " = " and ends with " = " and whose character after the leading " = " is not "=" (single-equals level-1 heading; " = = X = = " subheadings are not boundaries).
  The article text runs from one boundary to the next, title line included.
- Word: maximal run of letters/digits (regex `[^\W_]+(?:'[^\W_]+)*`, ASCII apostrophe only, interior only).

## Slices (seeded permutation)
- Article index permutation: numpy default_rng(0).permutation(n_articles).
- LM draw A = perm[0:1164]; LM draw B = perm[1164:2328]; tail A = perm[2328:4068]; tail B = perm[4068:5808].
- Assert pairwise disjointness of the four slices. Validation split: discount selection only. Test split: descriptive check only.

## Tokenizers
- HF tokenizers 0.21.1; Whitespace pre-tokenizer; BPE and Unigram trainers; unk token "[UNK]" (also a special token); vocab sizes 8000 and 16000.
- Each tokenizer trained on the LM draw slice only.
- Word segmentation: tokenizer.encode(word).tokens joined by "|".
- Exclusion (union rule): a tail or validation type is excluded if its segmentation contains "[UNK]" under either tokenizer. Same set for both tokenizers. Counts logged.
- In the LM stream only, a "[UNK]" piece is written as a single reserved symbol "#" (never scored; no tail type reaches it after exclusion).

## Character model
- Alphabet: all characters in the normalized words of the full train, validation and test splits, plus "|", " " and "#". Fixed across draws and tokenizers.
- LM stream: segmented words joined by " ".
- Interpolated Kneser-Ney, orders 3 and 5, single absolute discount D, lowest order interpolated with a uniform base over the alphabet.
- D grid: 0.30 to 0.98 in steps of 0.02, chosen by per-symbol cross-entropy on validation word types (validation counts as weights).
  If the optimum lies within 0.04 of a grid edge, the grid is extended once (0.02 to 0.98) and the edge is reported as a finding.
- Whole-word reference (sanity check only): the same character 5-gram on unsegmented words, LM draw A.

## Scores
- For each tail type s (segmented string): scored string = " " * (n-1) + s + " " ; scored symbols = characters of s (including "|") plus one terminal space.
- Total score S = sum of natural-log probabilities over scored symbols. Per-symbol score P = S / (len(s) + 1).
- Frequency y = ln(tail count). Word length = characters of the unsegmented word. Piece count = len(tokens) per tokenizer.

## Statistics (per draw, vocab, order, quantity)
- Spearman rho with average ranks.
- Partial Spearman: rank score, y, piece count and length; regress ranked score and ranked y on [1, rank(piece), rank(length)] by OLS; partial = Pearson correlation of the residuals. If the design is rank-deficient in a resample, the length column is dropped for that computation and this is counted.
- Piece-count-stratified rho: strata = piece-count values, sparse values pooled into consecutive bins with at least 200 types (bins fixed from the full-sample type table). Stratified rho per tokenizer = size-weighted mean of within-stratum Spearman rho. d_strat = stratified rho (BPE) minus stratified rho (Unigram).
- Quantities: total score, per-symbol score, partial total, partial per-symbol, stratified total, stratified per-symbol. d = value(BPE) minus value(Unigram).
- Bootstrap: 2000 paired resamples of word types (same indices for both tokenizers); every statistic recomputed inside each resample; percentile 95% CI.
- Placebo: y shuffled across types 200 times; d for each quantity; percentile 95% interval of the permuted d values must include zero.
- Descriptive only: R^2 of piece count predicting y per tokenizer; median-split d (total score, types split at the median of y, computed separately in lower and upper halves); test-split check (total score d with y = ln of official-test counts, restricted to types present in the test split).

## Decision rule (16k headline; 8k reported with the same rule)
- "survives control": partial d and per-symbol d each have magnitude at least 0.02, their 95% CIs exclude zero, both share the sign of total d, AND on at least one replication draw the total d has magnitude at least 0.02 with the same sign as the primary total d.
- "piece-count or symbol-count artifact": total d holds but partial or per-symbol d has magnitude below 0.02 (or its CI includes zero).
- Otherwise: not supported.
- Replication draws: LM draw B with tail A, and LM draw A with tail B. Order 5 is the headline; order 3 is reported.

## Replication check
- Seed-0 order-5 total d compared with reference values -0.0139 (8k) and -0.0281 (16k). Differences reported; not used as inputs. If the difference exceeds 0.005, the word and per-symbol definitions are checked first and the pipeline is not tuned to match.
