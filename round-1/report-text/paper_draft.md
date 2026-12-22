# Subword tokenizer choice and character n-gram prediction of word frequency

## Framing

Word frequency is one of the most stable statistical properties of natural language. Predicting a word's frequency from its written form is a problem in quantitative linguistics, and character-level language models offer one approach to such predictions. Subword tokenization changes the written form a model sees by splitting each word into smaller pieces before training. The two main algorithms for building a subword vocabulary are byte pair encoding (BPE) [1] and the unigram language model [2]. BPE merges the most frequent adjacent symbol pair at each step, so common substrings become single pieces early. The unigram model starts from a large candidate set, scores every piece by a unigram log-likelihood, and prunes the pieces with the lowest likelihood iteratively. Because these procedures grow and decrease the vocabulary by different rules, the segmented form of a word depends on the algorithm.

This run asks how the choice of subword tokenizer affects the Spearman correlation between a character 5-gram's per-word score and held-out word frequency. The hypothesis is that the correlation differs between tokenizers at matched vocabulary size, with the absolute difference exceeding 0.02 on the Spearman scale. The mechanism is that BPE merges follow corpus pair counts, so the number of pieces BPE uses for a word tracks its corpus frequency, while unigram segmentation follows likelihood under a unigram model, so its piece count tracks word length and morphology more than frequency. Under this mechanism the gap should be larger among rare words. If the gap is large, the choice of segmentation algorithm matters for any downstream task whose results rest on character-model frequency estimates. Whether the gap is larger among rare words is therefore the test of the mechanism.

# Iteration 1

## Strategy

The iteration began with a literature analysis for the target comparison. That comparison is a per-word Spearman correlation between a character n-gram score and held-out word frequency, computed under both BPE and unigram segmentation at matched vocabulary size. The analysis found no published instance [ARTIFACT:art_5WvPJKPSLobZ], so the iteration ran two experiments.

Experiment 1 tests the hypothesis directly. It trains BPE and unigram tokenizers at vocabulary sizes 8,000 and 16,000, segments word types under each, and trains interpolated Kneser-Ney character models on each segmented sequence. The Spearman correlation between each word type's character-model score and its held-out count is the primary metric. The statistic d, defined as rho(BPE) minus rho(unigram), is negative when unigram segmentation produces a higher correlation. Pre-registered thresholds, including a test for whether the gap is larger among rare words, were set before the run.

Experiment 2 tests the mechanism. The hypothesis claims that piece count, the number of subword pieces a tokenizer assigns to a word, tracks word frequency more closely under BPE than under unigram. Experiment 2 measures R squared and Spearman rho between piece count and log word count directly, without training a character n-gram. If the mechanism holds, BPE piece counts explain more variance in log frequency than unigram piece counts.

## Literature analysis

The literature analysis read seven works in full text and examined seven more through search snippets [ARTIFACT:art_5WvPJKPSLobZ]. None reports a per-word Spearman correlation between a character n-gram score and held-out word frequency under both tokenizers at matched vocabulary size.

The closest partial results are drawn from three sources. Bostrom and Durrett [4] compare BPE and unigram at a vocabulary size of 20,000 on English Wikipedia but report only token-level statistics. Their figures are 4.721 tokens per word type for BPE and 4.633 for unigram, showing similar segmentation granularity but no connection to frequency through a correlation [ARTIFACT:art_5WvPJKPSLobZ]. The Languini Kitchen paper compares BPE and unigram at 32,768 tokens with rank-frequency plots and no correlation statistic. Zhemchuzhina, Filippov and Yamshchikov [5] show that token-frequency distributions follow Zipf's law regardless of tokenization on WikiText-103, but fit no character model and compute no per-word correlation.

The closest method is in "Revisiting the Optimality of Word Lengths," which computes a word-level Spearman correlation between per-word surprisal from a 32,000-vocabulary unigram model and word frequency [ARTIFACT:art_5WvPJKPSLobZ]. That work does not compare BPE and unigram segmentation, so the target comparison remains open.

The analysis also gathered methodological norms [ARTIFACT:art_5WvPJKPSLobZ]. Unigram initialization retains substrings occurring more than once, SentencePiece's hard_vocab_limit option affects the final vocabulary, and reported vocabulary-size differences are attributed to a final pruning step. No standard bootstrap convention, minimum count threshold, tie-handling rule, or length control was found across the surveyed works. Confidence in the analysis is moderate, as the literature survey was not systematic, and the conclusion would change if a paper reporting this correlation under both tokenizers were found.

## Experiment 1: character 5-gram scored against held-out frequency

The experiment uses WikiText-103 (wikitext-103-raw-v1) [3], fixed to revision b08601e [ARTIFACT:art_YgcIXIsN6vAr]. Text is normalized with NFKC and not lowercased. A word is defined as a maximal run of letters, digits and inner apostrophes. The training partition is split at the article level with seed 0 into two separate sets. The language-model sequence contains 1,164 articles (about 20.0 million normalized characters, 3.46 million word tokens) and trains both tokenizers and character models. The frequency tail contains 1,740 articles (5.01 million word tokens, 129,438 word types) and provides held-out counts. No article contributes to both model training and frequency estimation.

Tokenizers are trained with the Hugging Face tokenizers library (version 0.21.1) [7] using a Whitespace pre-tokenizer, at vocabulary sizes 8,000 and 16,000 [ARTIFACT:art_YgcIXIsN6vAr]. Both reached the specified size. Each word type is segmented into pieces joined by a "|" boundary marker, with words separated by spaces. Interpolated Kneser-Ney [6] character models of orders 1, 3 and 5 are trained on each segmented sequence. Each model uses one absolute discount chosen on the official validation split from the set 0.5, 0.6, 0.7, 0.8, 0.9. The discount is never selected on the frequency tail.

The score for each word type is its total log-probability under the character model [ARTIFACT:art_YgcIXIsN6vAr]. The evaluation metric is Spearman rho between this score and the log of the held-out count. The statistic d equals rho(BPE) minus rho(unigram), so negative d means unigram segmentation correlates better. Confidence intervals come from 2,000 paired bootstrap resamples over word types.

Pre-registered rules were written before the run [ARTIFACT:art_YgcIXIsN6vAr]. The primary comparison is all-types d at each vocabulary size and order 5. A difference requires |d| above 0.02 and an interval excluding zero. A bootstrap half-width above 0.01 makes the call uncertain. The 0.02 threshold was set by the plan and not derived from a power analysis. For the test of whether the gap is larger among rare words, word types are split at the median held-out count. Types with count at or below 2 are "low frequency" (69,224 types) and types with count above 2 are "high frequency" (60,214 types). The pre-registered prediction is that d(low) minus d(high) is positive with an interval excluding zero, meaning the gap is larger among low-frequency types.

Table 1 reports d at order 5 for each vocabulary size and frequency subset.

**Table 1. Order-5 character model, Spearman rho against held-out tail count, by vocabulary and frequency subset (2,000 paired bootstrap resamples).**

| Vocab | Subset | Types | rho BPE | rho unigram | d (BPE minus unigram) | 95% CI | Conclusion at 0.02 |
|---|---|---|---|---|---|---|---|
| 8k | all types | 129,438 | 0.4368 | 0.4507 | -0.0139 | [-0.0162, -0.0116] | no difference at threshold 0.02 |
| 8k | count at least 2 | 78,313 | 0.4419 | 0.4707 | -0.0288 | [-0.0319, -0.0259] | difference at |d| > 0.02, CI excludes 0 |
| 8k | count at or below median (2) | 69,224 | 0.1022 | 0.0988 | +0.0034 | [-0.0004, +0.0070] | no difference at threshold 0.02 |
| 8k | count above median (2) | 60,214 | 0.4468 | 0.4826 | -0.0358 | [-0.0392, -0.0324] | difference at |d| > 0.02, CI excludes 0 |
| 16k | all types | 129,438 | 0.4569 | 0.4850 | -0.0281 | [-0.0303, -0.0259] | difference at |d| > 0.02, CI excludes 0 |
| 16k | count at least 2 | 78,313 | 0.4710 | 0.4984 | -0.0274 | [-0.0303, -0.0246] | difference at |d| > 0.02, CI excludes 0 |
| 16k | count at or below median (2) | 69,224 | 0.1045 | 0.1092 | -0.0047 | [-0.0087, -0.0010] | no difference at threshold 0.02 |
| 16k | count above median (2) | 60,214 | 0.4812 | 0.5019 | -0.0208 | [-0.0241, -0.0177] | difference at |d| > 0.02, CI excludes 0 |

At vocabulary size 8,000, d is -0.0139 with interval [-0.0162, -0.0116] [ARTIFACT:art_YgcIXIsN6vAr]. The interval excludes zero, so unigram segmentation produces a higher correlation. The difference is 0.0139, below the 0.02 threshold, and the pre-registered conclusion is no difference. At vocabulary size 16,000, d is -0.0281 with interval [-0.0303, -0.0259], exceeding the threshold with an interval excluding zero. The conclusion at this size is a difference, with unigram segmentation higher. Bootstrap half-widths are about 0.002 at both vocabulary sizes, well below the 0.01 uncertainty threshold. On the count-at-least-2 subset (78,313 types), d is -0.0288 at 8k and -0.0274 at 16k, both with intervals excluding zero.

[FIGURE:fig1]

Table 2 reports d at orders 1, 3 and 5.

**Table 2. All word types at each Kneser-Ney order (1, 3, 5): rho, d and its bootstrap interval.**

| Vocab | Order | rho BPE | rho unigram | d | 95% CI | Conclusion at 0.02 |
|---|---|---|---|---|---|---|
| 8k | 1 | 0.1970 | 0.2294 | -0.0324 | [-0.0339, -0.0309] | difference at |d| > 0.02, CI excludes 0 |
| 8k | 3 | 0.2657 | 0.2863 | -0.0205 | [-0.0223, -0.0187] | difference at |d| > 0.02, CI excludes 0 |
| 8k | 5 | 0.4368 | 0.4507 | -0.0139 | [-0.0162, -0.0116] | no difference at threshold 0.02 |
| 16k | 1 | 0.2052 | 0.2373 | -0.0321 | [-0.0335, -0.0306] | difference at |d| > 0.02, CI excludes 0 |
| 16k | 3 | 0.2930 | 0.3254 | -0.0323 | [-0.0342, -0.0304] | difference at |d| > 0.02, CI excludes 0 |
| 16k | 5 | 0.4569 | 0.4850 | -0.0281 | [-0.0303, -0.0259] | difference at |d| > 0.02, CI excludes 0 |

Unigram segmentation is higher at all three orders [ARTIFACT:art_YgcIXIsN6vAr]. At 8k, d is -0.0324 at order 1, -0.0205 at order 3, and -0.0139 at order 5, so the gap narrows as the order increases. At 16k, d is -0.0321, -0.0323, and -0.0281 at orders 1, 3 and 5. The change in all-types rho from order 3 to order 5 ranges from 0.160 to 0.171 across the four models. The tokenizer gap at order 5, between 0.014 and 0.028, is several times smaller than this order-dependent gain.

Table 3 breaks down order-5 results by count bin.

**Table 3. Order 5 by held-out count bin. rho is not defined where the count is constant (count 1). The last column of each vocabulary is the mean per-type log-probability difference, BPE minus unigram.**

| Count | Types | 8k rho BPE | 8k rho unigram | 8k mean log-probability diff | 16k rho BPE | 16k rho unigram | 16k mean log-probability diff |
|---|---|---|---|---|---|---|---|
| 1 | 51,125 | n/a | n/a | +0.0644 | n/a | n/a | +0.5063 |
| 2 to 3 | 27,965 | 0.0567 | 0.0593 | +0.1405 | 0.0594 | 0.0672 | +0.3283 |
| 4 to 9 | 21,973 | 0.0881 | 0.0957 | +0.1875 | 0.0889 | 0.1156 | +0.0735 |
| 10 or more | 28,375 | 0.4809 | 0.5170 | -0.3220 | 0.5233 | 0.4880 | -0.3758 |

At both vocabulary sizes, BPE assigns higher mean per-type log-probability than unigram to words with counts 1, 2-3 and 4-9 [ARTIFACT:art_YgcIXIsN6vAr]. BPE assigns lower log-probability to words with count 10 or more, by -0.322 at 8k and -0.376 at 16k. Within the count-10-or-more bin, BPE's Spearman rho is higher than unigram's at 16k (0.523 vs 0.488) and lower at 8k (0.481 vs 0.517). Rho values for the count-1 bin are not defined because the count is constant across types in that bin.

Table 5 reports d(low) minus d(high), the pre-registered statistic for whether the gap is larger among rare words, at each vocabulary size.

**Table 5. Pre-registered statistic, d(low) minus d(high), order 5. The sign is the test as worded; the components show where the difference lies.**

| Vocab | d low | d high | d(low) minus d(high) | 95% CI |
|---|---|---|---|---|
| 8k | +0.0034 | -0.0358 | +0.0393 | [+0.0341, +0.0445] |
| 16k | -0.0047 | -0.0208 | +0.0161 | [+0.0108, +0.0210] |

At 8k, d(low) minus d(high) is +0.0393 with interval [+0.0341, +0.0445] [ARTIFACT:art_YgcIXIsN6vAr]. At 16k the statistic is +0.0161 with interval [+0.0108, +0.0210]. Both intervals exclude zero, so read as worded the pre-registered test passes at both vocabulary sizes. The sign of this statistic is determined by its components. Among above-median types, unigram is clearly higher, with d of -0.0358 at 8k and -0.0208 at 16k. Among below-median types, the difference is near zero. At 8k, BPE is higher among below-median types at orders 3 and 5 (d +0.0006 and +0.0034), with the order-5 interval including zero [ARTIFACT:art_YgcIXIsN6vAr]. At order 1, unigram is higher (d = -0.0020). At 16k, every below-median d is negative, with d = -0.0047 and an interval [-0.0087, -0.0010] at order 5.

The stated prediction was that the tokenizer gap would be larger among low-frequency words [ARTIFACT:art_YgcIXIsN6vAr]. The data show the opposite pattern. The positive d(low) minus d(high) arises because d(high) is a number that is negative and large in magnitude, reflecting unigram's advantage among common words, not because d(low) is large and negative. The artifact reports this outcome as an error in the wording of the pre-registration, not a change to the numerical result. The claim that the gap is larger among rare words, as the hypothesis intended it, is not supported.

**Controls.** Table 4a reports d from three repeat runs in which tokenizers were retrained on resampled corpora, with the character model and frequency tail unchanged.

**Table 4a. Tokenizer retraining only: order 5, d per tokenizer repeat (three resampled corpora) and its standard deviation.**

| Vocab | d per repeat | SD |
|---|---|---|
| 8k | -0.0130, -0.0126, -0.0146 | 0.0010 |
| 16k | -0.0265, -0.0267, -0.0273 | 0.0004 |

The repeat d values at 8k are -0.0130, -0.0126 and -0.0146 (standard deviation 0.0010) [ARTIFACT:art_YgcIXIsN6vAr]. At 16k the values are -0.0265, -0.0267 and -0.0273 (standard deviation 0.0004). Tokenizer-training variance is small relative to the gap.

Table 4b reports a re-derivation and a control test.

**Table 4b. Independent re-derivation from the saved per-type table (independent implementation, 200 resamples) and control with permuted labels (target permuted across types, same permutation for both tokenizers).**

| Vocab | d published | d re-derived | d control | control 95% CI | control CI excludes 0 |
|---|---|---|---|---|---|
| 8k | -0.0139 | -0.0139 | -0.0010 | [-0.0035, +0.0011] | False |
| 16k | -0.0281 | -0.0281 | -0.0002 | [-0.0030, +0.0019] | False |

An independent re-derivation from the saved per-type table, using an independent implementation and 200 resamples, reproduces both main d values to six digits, as the artifact reports [ARTIFACT:art_YgcIXIsN6vAr]. In the control test, the target (log count) is permuted across word types, with the same permutation applied to both tokenizers. The control d is -0.0010 at 8k and -0.0002 at 16k, with intervals including zero.

Table 4c reports reference predictors and a boundary control.

**Table 4c. Reference predictors and the boundary-marker control (all types).**

| Predictor or control | rho | d |
|---|---|---|
| Length-only predictor (characters), all types | 0.1011 | n/a |
| Character model over whole words, order 5, no subword markers | 0.4945 | n/a |
| Boundary marker removed, both tokenizers, order 5 | 0.4945 | +0.0000 |

A length-only predictor (word length in characters) gives rho 0.1011 [ARTIFACT:art_YgcIXIsN6vAr]. A character model over whole words at order 5 without subword markers gives rho 0.4945 (discount 0.9). Removing the "|" boundary marker makes both tokenizers produce identical strings, so d is 0 by construction (rho 0.4945). In this experimental design the tokenizer effect is carried only by the boundary marker.

Table 4d reports a descriptive comparison on the held-out test split.

**Table 4d. Descriptive check on the official WikiText-103 test split, order 5 (not used for any decision).**

| Vocab | rho BPE (test) | rho unigram (test) |
|---|---|---|
| 8k | 0.3462 | 0.3648 |
| 16k | 0.3630 | 0.3801 |

At 8k, test-split rho is 0.3462 for BPE and 0.3648 for unigram [ARTIFACT:art_YgcIXIsN6vAr]. At 16k the values are 0.3630 and 0.3801. The direction matches the primary results, though the test split was not used for any pre-registered call.

**Limitations.** Table 6 reports the chosen discount and dev-set bits per symbol for each model.

**Table 6. Chosen absolute discount D (from the validation split) and dev-set bits per symbol at that D. Bits per symbol are not comparable across tokenizers: the two sequences have different symbol counts, shown in the last column.**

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

The discount selected for all order-5 models is 0.9, the top of the set, and for all order-1 and order-3 models it is 0.5, the bottom [ARTIFACT:art_YgcIXIsN6vAr]. A wider set of values was not run, so the order-5 models are trained with a discount that the set did not bound. Dev-set bits per symbol are not comparable across tokenizers because the segmented sequences have different symbol counts (about 1.13 million for BPE and 1.16 million for unigram at 8k). The comparison of correlations does not depend on comparable bits per symbol. The discount selection does depend on the sequence, and a discount at the boundary of the set is a limitation. Experiment 1 ran in 1,591 seconds with peak memory of 2.46 GB.

## Experiment 2: piece counts against frequency

Experiment 2 uses the same WikiText-103 raw dataset and revision as experiment 1 [ARTIFACT:art_oRcl-JToH50F]. Tokenizers are trained on a 20-million-word window of the training split (seed 0), with two additional windows (seeds 1 and 2) for repeats. The tokenizers library version is 0.21.4, different from the 0.21.1 used in experiment 1. Word counts come from the full validation split (175,628 normalized tokens), separate from the training data.

Normalization differs from experiment 1 [ARTIFACT:art_oRcl-JToH50F]. Non-letter characters are replaced by spaces and text is lowercased, so "don't" becomes "don" and "t." Word types are restricted to lowercase strings of letters of length 1 to 30, yielding 16,432 types. Of these, 9,235 have count at least 2 and 7,197 have count 1. The statistics are R squared of log(count) on piece count, Spearman rho, and partial rho with word length controlled. Confidence intervals come from 2,000 bootstrap resamples. No character n-gram was trained in this experiment. Realized vocabulary matched the specified size for both tokenizers, and the 16k BPE model segments "the" as a single piece.

Table 8 reports R squared and Spearman rho for each tokenizer and vocabulary size, with a length-only baseline.

**Table 8. Piece count as a predictor of ln(validation count), all 16,432 word types. Point estimate and 95% bootstrap interval (2,000 resamples).**

| Tokenizer | R squared | Spearman rho | Partial rho (length controlled) |
|---|---|---|---|
| BPE 8k | 0.250 [0.239, 0.261] | -0.553 [-0.565, -0.541] | -0.536 [-0.548, -0.524] |
| Unigram 8k | 0.133 [0.125, 0.140] | -0.432 [-0.444, -0.419] | -0.417 [-0.430, -0.404] |
| BPE 16k | 0.181 [0.172, 0.190] | -0.513 [-0.525, -0.502] | -0.494 [-0.506, -0.482] |
| Unigram 16k | 0.088 [0.081, 0.094] | -0.347 [-0.360, -0.333] | -0.331 [-0.345, -0.317] |
| Length only (piece = character) | 0.042 [0.036, 0.048] | -0.167 [-0.182, -0.153] | not defined |

At 8k, BPE piece counts explain 25.0% of the variance in log count (R squared 0.250 with interval [0.239, 0.261], rho -0.553), compared with 13.3% for unigram (R squared 0.133 with interval [0.125, 0.140], rho -0.432) [ARTIFACT:art_oRcl-JToH50F]. At 16k the values are 18.1% for BPE (rho -0.513) and 8.8% for unigram (rho -0.347). The length-only baseline explains 4.2% (R squared 0.042, rho -0.167), so piece counts carry frequency information well beyond word length alone. The Spearman rho difference (BPE minus unigram) is -0.122 at 8k and -0.166 at 16k, with bootstrap intervals entirely below -0.02 [ARTIFACT:art_oRcl-JToH50F]. The artifact's summary gives the 8k difference as -0.121, while the point estimates give -0.122. The artifact reports a planned sign, that the length-only baseline should have the largest R squared for unigram. That sign did not hold: the length-only R squared, 0.042, is below every piece-count R squared, including 0.133 for unigram at 8k.

[FIGURE:fig2]

Table 9 reports paired differences between tokenizers in R squared and rho.

**Table 9. Paired differences on the same bootstrap resamples: R squared, rho and partial rho, with 95% intervals.**

| Contrast | Delta R squared | Delta rho | Delta partial rho |
|---|---|---|---|
| BPE minus unigram, 8k | +0.117 [+0.108, +0.125] | -0.122 [-0.132, -0.110] | -0.119 [-0.130, -0.107] |
| BPE minus unigram, 16k | +0.093 [+0.086, +0.100] | -0.166 [-0.179, -0.154] | -0.163 [-0.176, -0.150] |
| BPE, 16k minus 8k | -0.069 [-0.076, -0.062] | +0.040 [+0.030, +0.049] | +0.042 [+0.032, +0.052] |
| Unigram, 16k minus 8k | -0.045 [-0.050, -0.040] | +0.085 [+0.076, +0.094] | +0.086 [+0.077, +0.096] |

Table 10 repeats the analysis on the count-at-least-2 subset (9,235 types), and the same ordering holds [ARTIFACT:art_oRcl-JToH50F].

**Table 10. Robustness: word types with count at least 2 (9,235 types), point estimates.**

| Tokenizer | R squared | Spearman rho | Partial rho |
|---|---|---|---|
| BPE 8k | 0.204 | -0.552 | -0.529 |
| Unigram 8k | 0.094 | -0.368 | -0.350 |
| BPE 16k | 0.099 | -0.404 | -0.384 |
| Unigram 16k | 0.056 | -0.272 | -0.249 |
| Length only | 0.053 | -0.188 | not defined |

Table 11 splits results by median count [ARTIFACT:art_oRcl-JToH50F]. Above-median types show a stronger BPE advantage at both vocabulary sizes.

**Table 11. Spearman rho by stratum split at the median count (2): above median (6,548 types) and at or below median (9,884 types).**

| Tokenizer | rho, count above median | rho, count at or below median |
|---|---|---|
| BPE 8k | -0.491 | -0.143 |
| Unigram 8k | -0.309 | -0.142 |
| BPE 16k | -0.308 | -0.202 |
| Unigram 16k | -0.230 | -0.132 |

Table 12 reports R squared and rho across three tokenizer training windows (seeds 0, 1 and 2) [ARTIFACT:art_oRcl-JToH50F]. Variation across windows is at most 0.004 in both statistics, so the results are not driven by a single tokenizer training draw.

**Table 12. Tokenizer retraining on three training windows (seeds 0, 1, 2): R squared / Spearman rho for each tokenizer.**

| Window | BPE 8k | Unigram 8k | BPE 16k | Unigram 16k |
|---|---|---|---|---|
| seed 0 (primary) | 0.250 / -0.553 | 0.133 / -0.432 | 0.181 / -0.513 | 0.088 / -0.347 |
| seed 1 | 0.251 / -0.554 | 0.134 / -0.433 | 0.183 / -0.517 | 0.087 / -0.344 |
| seed 2 | 0.250 / -0.553 | 0.135 / -0.434 | 0.182 / -0.517 | 0.088 / -0.348 |

Table 13 reports within-length slopes of log count on piece count, estimated within word-length bins [ARTIFACT:art_oRcl-JToH50F]. BPE slopes are larger in magnitude at both vocabulary sizes, with -0.761 vs -0.300 at 8k and -0.696 vs -0.276 at 16k. The piece-count signal is not an artifact of word length alone.

**Table 13. Mean slope weighted by number of types, within-length-bin OLS slope of ln(count) on piece count (length bins with at least 50 types).**

| Tokenizer | Mean slope, weighted by types |
|---|---|
| BPE 8k | -0.761 |
| Unigram 8k | -0.300 |
| BPE 16k | -0.696 |
| Unigram 16k | -0.276 |

Table 7 reports the Spearman correlation between piece count and log tail count in experiment 1's word-type set, the same statistic as above but computed on a different population.

**Table 7. Piece counts of the tail word types under each tokenizer, and their Spearman correlation with log tail count.**

| Vocab | Tokenizer | Mean pieces per type | Median pieces | Spearman, pieces vs log count |
|---|---|---|---|---|
| 8k | BPE | 2.893 | 3 | -0.3560 |
| 8k | unigram | 3.447 | 3 | -0.3807 |
| 16k | BPE | 2.586 | 2 | -0.4197 |
| 16k | unigram | 3.016 | 3 | -0.4405 |

In experiment 1's data, unigram piece counts track frequency slightly more closely than BPE piece counts [ARTIFACT:art_oRcl-JToH50F]. The rho values are -0.356 for BPE and -0.381 for unigram at 8k, and -0.420 for BPE and -0.441 for unigram at 16k. This reverses the result of experiment 2, where BPE piece counts carry the stronger signal. The two experiments differ in word types (129,438 tail types including forms with apostrophes and capitalized forms, versus 16,432 lowercase validation types of letters), in the source of counts, and in text normalization. The run has not tested which of these differences causes the opposite ordering, and the discrepancy is reported as open.

## What iteration 1 established

The main hypothesis claimed that the Spearman correlation between a character 5-gram's score and held-out word frequency differs between BPE and unigram at matched vocabulary size, with |d| above 0.02 [ARTIFACT:art_YgcIXIsN6vAr]. At vocabulary size 16,000, this claim holds (d = -0.0281, unigram higher, interval excluding zero). At vocabulary size 8,000, the interval excludes zero but |d| is 0.0139, below the threshold, so the pre-registered call is no difference. The main hypothesis is supported in part, with a tokenizer gap at the larger vocabulary only. The hypothesis did not specify a direction for d, and the direction observed is unigram higher.

The claim that the gap is larger among low-frequency words is not supported [ARTIFACT:art_YgcIXIsN6vAr]. The pre-registered sign test passes at both vocabulary sizes, but this result arises because unigram's advantage is larger among above-median types, not among below-median types. The mechanism the hypothesis assumed is not the mechanism the data show.

The first alternative hypothesis, that BPE piece counts explain more variance in log frequency than unigram piece counts, is supported by experiment 2 [ARTIFACT:art_oRcl-JToH50F]. R squared is 0.250 for BPE vs 0.133 for unigram at 8k, and 0.181 vs 0.088 at 16k. In experiment 1's piece-count correlations (Table 7), the ordering reverses, so the first alternative hypothesis is open across experiments.

The second alternative hypothesis, that the tokenizer effect is smaller than the n-gram order effect, is supported as a descriptive comparison [ARTIFACT:art_YgcIXIsN6vAr]. The tokenizer gap at order 5 ranges from 0.014 to 0.028, while the gain from raising the order from 3 to 5 ranges from 0.160 to 0.171. This comparison was not pre-registered.

## Dead ends, controls and open questions

The literature analysis did not find the target comparison in published work, so the iteration could not benchmark its results against an external standard [ARTIFACT:art_5WvPJKPSLobZ]. The closest published method, in "Revisiting the Optimality of Word Lengths," does not compare BPE and unigram. A BibTeX entry for that work could not be obtained, so it is named in the text only. This absence of prior work is itself a finding, with moderate confidence because the literature survey was not systematic.

The boundary-marker removal control confirms that the tokenizer effect in this design is carried only by the "|" marker [ARTIFACT:art_YgcIXIsN6vAr]. Without the marker both tokenizers produce the same string, and d is 0 by construction. This result verifies the design rather than testing a new claim.

The opposite piece-count ordering between experiments 1 and 2 is open [ARTIFACT:art_oRcl-JToH50F]. The experiments use different word-type sets, different text normalization and different count sources. A controlled test varying one factor at a time was not run.

Several limitations of the experimental design apply [ARTIFACT:art_YgcIXIsN6vAr]. The language-model sequence and frequency tail each represent a single data draw from WikiText-103, so there is no variance estimate over data partitions. The discount set of 0.5 to 0.9 is at its limits for the trained models, and a wider set of values was not tested. The 0.02 difference threshold was set by the plan, not by a power analysis, so it carries no formal operating characteristics. The frequency tail is drawn from training-distribution text, limiting generalization to other sources. The bootstrap treats word types as independent draws, a standard assumption that the run did not verify. Ties in rank are handled by average ranks. In experiment 2, unknown pieces are counted as one piece.

## Bookkeeping

- Artifacts: experiment 1 [ARTIFACT:art_YgcIXIsN6vAr] (outputs in `results/`: `method_out.json`, `per_type_scores.csv`, `rederive_check_out.json`); experiment 2 [ARTIFACT:art_oRcl-JToH50F] (outputs in `results/`: `method_out.json`, `word_table.csv`, `report.md`, `audit_rederive.json`); literature survey [ARTIFACT:art_5WvPJKPSLobZ] (`research_out.json`).
- Experiment 1 time 1,591 seconds, peak memory 2.46 GB. Experiment 2 recomputed here from its `word_table.csv`: the main R squared and rho values match the artifact's `method_out.json` at three digits.
- Deviations from the plan reported by the artifacts: the tokenizers library version differs between experiments (0.21.1 and 0.21.4); experiment 2 uses a different text normalization and type set from experiment 1; the literature survey's reference for "Revisiting the Optimality of Word Lengths" has no fetched BibTeX entry.

# What we have learned so far

The main hypothesis, that the choice between BPE and unigram tokenization changes how well a character 5-gram predicts word frequency, is supported in part [ARTIFACT:art_YgcIXIsN6vAr]. At vocabulary size 16,000 the Spearman gap crosses the pre-registered 0.02 threshold (d = -0.0281, unigram higher). At vocabulary size 8,000 the gap is 0.0139, below the threshold, though the interval excludes zero. The claim that the gap would be larger among rare words is not supported. The pre-registered sign test passes at both vocabulary sizes, but the positive statistic reflects unigram's advantage among common words, not a gap among rare words [ARTIFACT:art_YgcIXIsN6vAr].

The first alternative hypothesis, that BPE piece counts explain more frequency variance than unigram piece counts, is supported in experiment 2 (R squared 0.250 vs 0.133 at 8k) and reversed in experiment 1's word-type set [ARTIFACT:art_oRcl-JToH50F]. This discrepancy is open. The second alternative hypothesis, that the tokenizer effect is smaller than the n-gram order effect, holds as a descriptive comparison [ARTIFACT:art_YgcIXIsN6vAr].

Three open questions remain. First, what causes the opposite piece-count ordering between experiments, given that the word-type sets, text normalization and count sources all differ. Second, a wider set of discount values is needed, as the selected discount binds at the boundary of the set for order-5 models. Third, the language-model sequence and frequency tail each represent a single data draw, and additional samples are needed to estimate partition-level variance.

# References

[1] Rico Sennrich, Barry Haddow and Alexandra Birch. Neural Machine Translation of Rare Words with Subword Units. Proceedings of ACL 2016, pp. 1715-1725. doi:10.18653/v1/p16-1162

[2] Taku Kudo. Subword Regularization: Improving Neural Network Translation Models with Multiple Subword Candidates. Proceedings of ACL 2018, pp. 66-75. doi:10.18653/v1/p18-1007

[3] Stephen Merity, Caiming Xiong, James Bradbury and Richard Socher. Pointer Sentinel Mixture Models. arXiv:1609.07843, 2016. (Introduces WikiText-103.)

[4] Kaj Bostrom and Greg Durrett. Byte Pair Encoding is Suboptimal for Language Model Pretraining. Findings of EMNLP 2020, pp. 4617-4624. doi:10.18653/v1/2020.findings-emnlp.414

[5] Elizaveta Zhemchuzhina, Nikolai Filippov and Ivan P. Yamshchikov. Pragmatic Constraint on Distributional Semantics. arXiv:2211.11041, 2022.

[6] Stanley F. Chen and Joshua Goodman. An empirical study of smoothing techniques for language modeling. Computer Speech & Language 13(4):359-393, 1999. doi:10.1006/csla.1999.0128

[7] Hugging Face. tokenizers: Fast state-of-the-art tokenizers for research and production. Software, 2025. https://github.com/huggingface/tokenizers
