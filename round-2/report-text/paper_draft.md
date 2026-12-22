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

Pre-registered rules were written before the run [ARTIFACT:art_YgcIXIsN6vAr]. *Correction (iteration 2):* The pre-registration file is not under version control, so its timing depends on file modification time. The primary comparison is all-types d at each vocabulary size and order 5. A difference requires |d| above 0.02 and an interval excluding zero. A bootstrap half-width above 0.01 makes the call uncertain. The 0.02 threshold was set by the plan and not derived from a power analysis. For the test of whether the gap is larger among rare words, word types are split at the median held-out count. Types with count at or below 2 are "low frequency" (69,224 types) and types with count above 2 are "high frequency" (60,214 types). The pre-registered prediction is that d(low) minus d(high) is positive with an interval excluding zero, meaning the gap is larger among low-frequency types.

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

*Correction (iteration 2): the reading in this paragraph, which treats the sign of the concentration test as a wording error, was adopted after the results were seen. The verdict recorded for the concentration test is that it passed as worded (the statistic is positive with intervals excluding zero at both sizes) and the substantive prediction, that the gap is concentrated among rare words, was not supported.*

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
| 8k | -0.013901 | -0.013901 | -0.001005 | [-0.0035, +0.0011] | False |
| 16k | -0.028085 | -0.028085 | -0.000167 | [-0.0030, +0.0019] | False |

*Correction (iteration 2): the d values in Table 4b now show six decimals, matching the artifact's audit output. The four-decimal values were rounded equivalents.*

An independent re-derivation from the saved per-type table, using an independent implementation and 200 resamples, reproduces both main d values to six digits, as the artifact reports [ARTIFACT:art_YgcIXIsN6vAr]. In the control test, the target (log count) is permuted across word types, with the same permutation applied to both tokenizers. The control d is -0.0010 at 8k and -0.0002 at 16k, with intervals including zero.

Table 4c reports reference predictors and a boundary control.

**Table 4c. Reference predictors and the boundary-marker control (all types).**

| Predictor or control | rho | d |
|---|---|---|
| Length-only score (minus word length in characters), all types | +0.1011 | n/a |
| Character model over whole words, order 5, no subword markers | 0.4945 | n/a |
| Boundary marker removed, both tokenizers, order 5 | 0.4945 | +0.0000 |

*Correction (iteration 2): the first row label now says "Length-only score (minus word length in characters)" and the sign is positive. The correlation of word length itself with log count is negative (-0.0995 in experiment 3's descriptive block), so the score, defined as minus length, has positive rho.*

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

At 8k, BPE piece counts explain 25.0% of the variance in log count (R squared 0.250 with interval [0.239, 0.261], rho -0.553), compared with 13.3% for unigram (R squared 0.133 with interval [0.125, 0.140], rho -0.432) [ARTIFACT:art_oRcl-JToH50F]. At 16k the values are 18.1% for BPE (rho -0.513) and 8.8% for unigram (rho -0.347). The length-only baseline explains 4.2% (R squared 0.042, rho -0.167), so piece counts carry frequency information well beyond word length alone. The Spearman rho difference (BPE minus unigram) is -0.121 at 8k and -0.166 at 16k, with bootstrap intervals entirely below -0.02 [ARTIFACT:art_oRcl-JToH50F]. The artifact reports a planned sign, that the length-only baseline should have the largest R squared for unigram. That sign did not hold: the length-only R squared, 0.042, is below every piece-count R squared, including 0.133 for unigram at 8k.

[FIGURE:fig2]

Table 9 reports paired differences between tokenizers in R squared and rho.

**Table 9. Paired differences on the same bootstrap resamples: R squared, rho and partial rho, with 95% intervals.**

| Contrast | Delta R squared | Delta rho | Delta partial rho |
|---|---|---|---|
| BPE minus unigram, 8k | +0.117 [+0.108, +0.125] | -0.121 [-0.133, -0.110] | -0.119 [-0.130, -0.107] |

*Correction (iteration 2): the Delta rho value at 8k changed from -0.122 [-0.132, -0.110] to -0.121 [-0.133, -0.110], matching the artifact's own report.*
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

Table 11 splits results by median count [ARTIFACT:art_oRcl-JToH50F]. At 8,000 pieces the BPE advantage is concentrated among above-median types (BPE minus unigram, -0.182 above the median and -0.001 at or below it). At 16,000 pieces the advantage is nearly the same in the two strata (-0.078 above and -0.070 below).

*Correction (iteration 2): the earlier wording "Above-median types show a stronger BPE advantage at both vocabulary sizes" was false at 16,000 pieces, where the two strata show nearly equal advantages. The sentence now states both sizes separately with the values from Table 11.*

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

# Iteration 2

## Why this iteration ran what it ran

Iteration 1 left several gaps. The 16,000-piece total-score gap (-0.0281) rested on a single language-model sample and a single frequency-tail sample with no control for the number of subword pieces each tokenizer assigns. The discount selected for all order-5 models sat at the top of the grid (0.9), so the smoothing was not bounded from above. The experiment 1 pilots and the experiment 2 placebo and self-test had not been written up.

This iteration ran three experiments to close those gaps. Experiment 3 added partial controls (for piece count and word length) and per-symbol normalization, at both vocabulary sizes and at orders 3 and 5, with a second language-model sample and a second tail sample. Experiment 4 extended the discount grid to 0.995 on a validation-only selection, using the same article counts and seed as experiment 1; its tail type count differs (128,681 against 129,438) and the cause was not checked. Experiment 5 drew three disjoint article sets from WikiText-103 and ran a wide discount grid (0.10 to 0.99) on every fit, with pilots at 1 MB and 5 MB stream sizes.

Three items were not run this iteration: the factor-by-factor test of experiment 2 (varying type set, normalization and count source one at a time to explain the opposite piece-count ordering), a length-binned frequency baseline, and a matched-library-version rerun of experiment 4.

The hypothesis test entering this iteration is as follows. The 16,000-piece total-score gap, to be confirmed, must clear the 0.02 threshold on a second draw, survive partial control for piece count and word length, and hold when the score is divided by the number of symbols. The 8,000-piece gap is predicted to remain below 0.02. The hypothesis is falsified if the 16,000 gap falls below 0.02 on the second draw or disappears under piece-count control.

## Definitions used in this iteration

The statistic d equals rho(BPE) minus rho(unigram), where rho is the Spearman rank correlation between the character-model score and the log of the held-out word count, computed over word types. Negative d means unigram segmentation produces a higher correlation. The total score of a word is the sum of the log-probabilities assigned to the word's character string by the interpolated Kneser-Ney model, where the string consists of subword pieces joined by a boundary marker. The partial d is the Spearman correlation of the total score with log count after controlling for piece count and word length by partial correlation on the residuals. The per-symbol score is the total score divided by the number of scored symbols (string length plus an end-of-word symbol). The stratified d (experiment 3 only) is computed within piece-count strata (sparse bins pooled to at least 200 types), as the size-weighted mean of the within-stratum rho for each tokenizer, then differenced.

## Experiment 3: partial and per-symbol controls, and replicate draws

Experiment 3 trains character 5-gram models on two language-model samples (A, B) and two tail samples (A, B), all drawn from one seeded article permutation and scores the same tail types with partial and per-symbol variants of the total score [ARTIFACT:art_DyBdym8pW7hR]. The primary draw (language-model sample A, tail sample A) contains 127,271 word types after excluding 612 types whose segmentation contained an unknown-token marker under either tokenizer. The alphabet contains 4,409 symbols. Six configurations were run: three combinations of language-model and tail samples (A/A, B/A, A/B) at each of the two vocabulary sizes. Discounts were chosen on the official validation split from a grid up to 0.98. All 12 configurations (six sample combinations at orders 3 and 5) selected a discount of 0.96 or 0.98, at the top of the grid.

Table 14 reports six statistics for the primary draw at order 5.

**Table 14. Order-5 statistics on the primary draw (language-model A, tail A, 127,271 types), with 95% bootstrap intervals from 2,000 paired resamples. This table tests whether the 16,000-piece total-score gap replicates under partial and per-symbol normalization.**

| Statistic | 16k d [95% CI] | 8k d [95% CI] |
|---|---|---|
| Total d | -0.02712 [-0.02924, -0.02500] | -0.01201 [-0.01414, -0.00972] |
| Partial total d | -0.01878 [-0.02331, -0.01411] | -0.00547 [-0.00959, -0.00129] |
| Per-symbol d | +0.00524 [+0.00251, +0.00803] | +0.02112 [+0.01847, +0.02410] |
| Partial per-symbol d | -0.01270 [-0.01736, -0.00821] | -0.00382 [-0.00794, +0.00030] |
| Stratified total d | -0.04382 [-0.04879, -0.03852] | -0.00819 [-0.01289, -0.00324] |
| Stratified per-symbol d | -0.00077 [-0.00510, +0.00356] | +0.02402 [+0.02045, +0.02776] |

The total d at 16,000 pieces is -0.02712, with the interval excluding zero. Controlling for piece count and word length reduces it to -0.01878 (a 31% reduction), with the interval still excluding zero but the point estimate below 0.02. Under per-symbol normalization the sign reverses: d is +0.00524 at 16,000 and +0.02112 at 8,000, the latter with an interval excluding zero and above the 0.02 threshold. Total rho at order 5 on the primary draw is 0.47032 for BPE and 0.49745 for unigram at 16,000, and 0.44873 for BPE and 0.46075 for unigram at 8,000.

Table 15 reports the total d and its three control variants across all six language-model and tail configurations at order 5.

**Table 15. Order-5 total and controlled d across six language-model and tail configurations. This table tests whether the total-score gap holds on a second LM sample and a second tail sample.**

| LM | Tail | Vocab | D (BPE / uni) | Total d [95% CI] | Partial total d | Per-symbol d | Partial per-symbol d | Rho BPE / uni (total) |
|---|---|---|---|---|---|---|---|---|
| A | A | 8k | 0.98 / 0.98 | -0.01201 [-0.01414, -0.00972] | -0.00547 | +0.02112 | -0.00382 | 0.44873 / 0.46075 |
| B | A | 8k | 0.96 / 0.96 | -0.01268 [-0.01496, -0.01042] | -0.00625 | +0.01814 | -0.00554 | 0.44947 / 0.46215 |
| A | B | 8k | 0.98 / 0.98 | -0.01145 [-0.01365, -0.00923] | -0.00485 | +0.01916 | -0.00520 | 0.44271 / 0.45416 |
| A | A | 16k | 0.98 / 0.98 | -0.02712 [-0.02924, -0.02500] | -0.01878 | +0.00524 | -0.01270 | 0.47032 / 0.49745 |
| B | A | 16k | 0.98 / 0.96 | -0.02751 [-0.02974, -0.02537] | -0.01959 | +0.00308 | -0.01320 | 0.47199 / 0.49949 |
| A | B | 16k | 0.98 / 0.98 | -0.02551 [-0.02761, -0.02339] | -0.01581 | +0.00486 | -0.01146 | 0.46373 / 0.48924 |

All three 16,000-piece total d values are negative with intervals excluding zero and magnitudes above 0.02. All three 8,000-piece total d values have intervals excluding zero but magnitudes below 0.02.

Table 16 reports the same six statistics at order 3 on the primary draw.

**Table 16. Order-3 statistics on the primary draw. This table tests whether the gap pattern holds at a lower n-gram order.**

| Statistic | 16k d [95% CI] | 8k d [95% CI] |
|---|---|---|
| Total d | -0.02997 [-0.03177, -0.02814] | -0.01512 [-0.01684, -0.01344] |
| Partial total d | -0.06061 [-0.06520, -0.05602] | -0.04855 [-0.05302, -0.04412] |
| Per-symbol d | +0.01261 [+0.00906, +0.01606] | +0.03775 [+0.03384, +0.04159] |
| Partial per-symbol d | -0.07186 [-0.07670, -0.06699] | -0.05339 [-0.05823, -0.04874] |
| Stratified total d | -0.08365 [-0.08860, -0.07874] | -0.07334 [-0.07812, -0.06849] |
| Stratified per-symbol d | -0.04686 [-0.05170, -0.04229] | -0.03311 [-0.03758, -0.02867] |

At order 3 the total rho values are lower (0.30804 for BPE and 0.33801 for unigram at 16,000), and the partial and stratified d values are larger in magnitude than at order 5.

Table 17 reports descriptive statistics, reference checks and the placebo from the primary draw.

**Table 17. Descriptive block for experiment 3 (primary draw, order 5 unless noted). This table records the reference predictors, mechanism check, placebo and build statistics.**

| Item | Value |
|---|---|
| Piece-count R squared, 16k BPE | 0.20797 |
| Piece-count R squared, 16k unigram | 0.18083 |
| Piece-count R squared, 8k BPE | 0.15607 |
| Piece-count R squared, 8k unigram | 0.15806 |
| Mean pieces per tail type, 8k BPE / unigram | 2.994 / 3.488 |
| Mean pieces per tail type, 16k BPE / unigram | 2.648 / 3.027 |
| Median split (total d, order 5), 16k lower / upper | -0.00378 / -0.02438 |
| Median split (total d, order 5), 8k lower / upper | +0.00046 / -0.03399 |
| Test split (descriptive, 18,153 types), 16k total d | +0.03696 |
| Test split (descriptive, 18,153 types), 8k total d | -0.01018 |
| Length-only score (minus character count), rho | +0.09950 |
| Whole-word character 5-gram (no subword markers), rho | 0.50876 |
| Reference check, 8k: observed d vs prior d (tolerance 0.005) | -0.01201 vs -0.0139 (diff 0.00189, within tolerance) |
| Reference check, 16k: observed d vs prior d (tolerance 0.005) | -0.02712 vs -0.0281 (diff 0.00098, within tolerance) |
| Placebo (200 label permutations, all 12 configs) | All 95% intervals contain zero, means at or below 0.0004 |
| Alphabet | 4,409 symbols |
| Tail types excluded (unknown-token marker) | 612 types (829 tokens) |
| LM tokens / LM types | 3,462,879 / 107,430 |
| Analysis tail types (raw / final) | 127,883 / 127,271 |
| Validation types | 19,689 |
| Build time / statistics time | About 6 min / about 58 min on 2 workers |

The verdicts as labelled by the artifact's pre-registered rules are as follows. At 16,000 pieces, order 5, the total-score gap holds but the partial d (-0.01878) is below 0.02, and the uncontrolled per-symbol d (+0.00524) has the opposite sign from the total d. The verdict is "piece-count or symbol-count artifact." At 8,000 pieces, order 5, the total d (-0.01201) is below 0.02, so the verdict is "not supported." At 16,000 pieces, order 3, the artifact's code labels the verdict "survives control" because it reads the partial per-symbol d, but the artifact's own note states the reading is ambiguous: under the uncontrolled per-symbol reading the verdict would be the same label as 16,000 order 5. At 8,000 pieces, order 3, the total d (-0.01512) is below 0.02 and the verdict is "not established."

The piece-count R squared (Table 17) shows BPE higher than unigram at 16,000 pieces (0.208 against 0.181) and effectively tied at 8,000 pieces (0.156 against 0.158), on experiment 3's tail population. This contrasts with experiment 2, where BPE R squared was 0.250 against 0.133 at 8,000 on a different word-type set.

[FIGURE:fig4]

**Figure 4.** R squared of log word count on piece count, by vocabulary size and population. The four groups are 8,000-piece and 16,000-piece vocabularies on experiment 2's validation types (16,432 lowercase letter types) and experiment 3's tail types (127,271 types). Each group has two bars, one for BPE and one for unigram. BPE is higher on experiment 2's population at both sizes and on experiment 3's population at 16,000 pieces. At 8,000 pieces on experiment 3's population, unigram is slightly higher. No error bars are shown.

## Experiment 4: validation-only discount grid to 0.995

Experiment 4 extends the discount grid to include values from 0.30 to 0.95 (step 0.05) and 0.995, selecting the discount on the official WikiText-103 validation split (183,690 words) by bits per character [ARTIFACT:art_dVAxSmqyCY7y]. The data partition uses the same article counts and seed as experiment 1 (1,164 LM articles, 1,740 tail articles, seed 0); its tail type count differs (128,681 against 129,438) and the cause was not checked. The tokenizers library version is 0.23.1, a deviation from the planned 0.21.1.

Table 18 reports the main results on 128,681 tail word types.

**Table 18. Experiment 4 main results at three n-gram orders and two vocabulary sizes, with the validation-selected discount and a count-at-least-2 column (76,980 types). This table tests whether the 16,000 gap holds with a wider discount grid.**

| Vocab | Order | D* (BPE / uni) | rho BPE | rho uni | d [95% CI] | d, count >= 2 |
|---|---|---|---|---|---|---|
| 8000 | 1 | 0.995 / 0.995 | 0.2589 | 0.2854 | -0.0265 [-0.0280, -0.0249] | -0.0341 |
| 8000 | 3 | 0.995 / 0.995 | 0.3053 | 0.3135 | -0.0082 [-0.0099, -0.0063] | -0.0227 |
| 8000 | 5 | 0.80 / 0.80 | 0.4511 | 0.4584 | -0.0073 [-0.0095, -0.0051] | -0.0236 |
| 16000 | 1 | 0.995 / 0.995 | 0.2896 | 0.3101 | -0.0205 [-0.0221, -0.0189] | -0.0101 |
| 16000 | 3 | 0.995 / 0.995 | 0.3260 | 0.3504 | -0.0244 [-0.0262, -0.0225] | -0.0271 |
| 16000 | 5 | 0.90 / 0.85 | 0.4670 | 0.4896 | -0.0226 [-0.0247, -0.0203] | -0.0258 |

At order 5 the validation-selected discounts are interior to the grid (0.80 and 0.90), unlike experiment 1, whose selected order-5 discount sat at the top of its 0.5 to 0.9 grid. At order 3 the selected discount is 0.995, the top of the grid, with validation margins of 0.0055 to 0.0073 bits per character; at order 1 the validation curve is flat, with a margin below 0.00002 bits. The 16,000-piece order-5 d is -0.0226, with an interval excluding zero and magnitude above 0.02. The 8,000-piece order-5 d is -0.0073, below the threshold.

Table 19 reports a calibration check against the prior run.

**Table 19. Calibration of experiment 4 against experiment 1 at order 5, using experiment 4's fixed grid of 0.5 to 0.9, the grid experiment 1 used. This table tests whether the two experiments produce comparable d values on the same data.**

| Vocab | Order | d (fixed grid) | Prior d | Abs diff | Comparable (tol 0.002) |
|---|---|---|---|---|---|
| 8000 | 5 | -0.00727 | -0.0139 | 0.0066 | FAILED |
| 16000 | 5 | -0.02252 | -0.0281 | 0.0056 | FAILED |

The calibration failed at both vocabulary sizes. The artifact attributes the gap to unstated prior conventions and the library version difference (0.23.1 against 0.21.1), but the cause was not tested.

Table 20 reports the descriptive test-split results.

**Table 20. Test-split descriptive results (20,978 types), discount selected on validation. This table checks whether the direction of d holds on a held-out split.**

| Vocab | Order | rho BPE | rho uni | d [95% CI] |
|---|---|---|---|---|
| 8000 | 1 | 0.31309 | 0.31729 | -0.00420 [-0.00778, -0.00081] |
| 8000 | 3 | 0.33233 | 0.34633 | -0.01400 [-0.01771, -0.01007] |
| 8000 | 5 | 0.46946 | 0.48038 | -0.01092 [-0.01592, -0.00586] |
| 16000 | 1 | 0.33848 | 0.29195 | +0.04653 [+0.04302, +0.05018] |
| 16000 | 3 | 0.36262 | 0.33679 | +0.02584 [+0.02191, +0.02981] |
| 16000 | 5 | 0.48220 | 0.45992 | +0.02227 [+0.01752, +0.02704] |

At 16,000 pieces the test-split d is positive at all three orders (BPE higher), reversing the tail-split direction. At 8,000 pieces d is negative at all orders, consistent with the tail split. Experiment 1's own test-split check gave -0.0171 at 16,000 pieces (Table 4d: 0.3630 against 0.3801), and experiment 3's gave +0.0370, so the test-split sign at 16,000 is not stable across runs: negative in experiment 1, positive in experiments 3 and 4.

Table 21 reports the placebo and discount-selection margins.

**Table 21. Placebo and discount selection. The placebo tests whether a permutation of the target produces a non-zero d. The margins report the gap between the best and second-best discount in validation bits per character.**

| Item | 8k | 16k |
|---|---|---|
| Placebo d (200 permutations, order 5) | -0.00184 [-0.00433, +0.00077] | -0.00159 [-0.00433, +0.00107] |
| Order 5 discount margin (bits per character) | 0.0001 to 0.0010 | 0.0001 to 0.0010 |
| Orders 1 and 3 discount | At grid edge 0.995 | At grid edge 0.995 |
| Order 3 margin (bits per character) | 0.0055 to 0.0073 | 0.0055 to 0.0073 |
| Order 1 margin (bits per character) | below 0.00002 | below 0.00002 |

Both placebo intervals contain zero.

Table 22 reports tokenizer statistics.

**Table 22. Tokenizer statistics for experiment 4. This table records the alphabet size, symbol counts and unknown-token counts.**

| Tokenizer | Vocab | LM symbols | Validation symbols | Mean pieces per tail type | Tail types with unknown | Alphabet |
|---|---|---|---|---|---|---|
| BPE | 8000 | 25,028,421 | 1,131,781 | 3.016 | 625 | 946 |
| Unigram | 8000 | 25,588,713 | 1,161,840 | 3.614 | 0 | 946 |
| BPE | 16000 | 24,484,395 | 1,104,966 | 2.674 | 625 | 946 |
| Unigram | 16000 | 25,194,511 | 1,142,825 | 3.133 | 0 | 946 |

The alphabet is 946 symbols, against 4,409 in experiment 3. BPE has 625 tail types containing an unknown-token marker at both vocabulary sizes, while unigram has none.

## Experiment 5: three disjoint article draws, wide discount grid, pilots and audit

Experiment 5 partitions WikiText-103 into three disjoint article pools (seeds 0, 1, 2) and runs the full pipeline on each [ARTIFACT:art__ZnkLaqjLgI3]. The tokenizers library version is 0.21.1, matching the plan. The primary discount grid is 0.5 to 0.9 and a wide grid of 0.10 to 0.99 is run on every fit. Bootstrap intervals come from 2,000 paired resamples.

Table 23 reports the three draws.

**Table 23. Experiment 5 draws. Each draw has a disjoint set of articles for language-model training and frequency-tail counting.**

| Draw | LM stream chars | Tail tokens | Tail word types | LM articles / tail articles |
|---|---|---|---|---|
| 0 | 20,018,582 | 5,003,565 | 129,341 | 1,077 / 1,751 |
| 1 | 20,006,083 | 5,007,840 | 131,950 | 1,043 / 1,697 |
| 2 | 20,024,218 | 5,005,593 | 129,649 | 1,096 / 1,699 |

Table 24 reports the order-5 total d for each draw and vocabulary size, with the replication rule.

**Table 24. Order-5 total d per draw (95% bootstrap CI), with the replication rule (d at or below -0.02 and interval excluding zero). This table tests whether the 16,000 gap replicates across three independent draws.**

| Vocab | Draw | d | 95% CI | Replicates | rho BPE / uni |
|---|---|---|---|---|---|
| 8000 | 0 | -0.00910 | [-0.01118, -0.00706] | no | 0.48102 / 0.49012 |
| 8000 | 1 | -0.00839 | [-0.01044, -0.00631] | no | -- |
| 8000 | 2 | -0.00834 | [-0.01048, -0.00639] | no | -- |
| 16000 | 0 | -0.02143 | [-0.02359, -0.01925] | yes | 0.50818 / 0.52961 |
| 16000 | 1 | -0.02246 | [-0.02439, -0.02037] | yes | -- |
| 16000 | 2 | -0.02262 | [-0.02471, -0.02051] | yes | -- |

All three 16,000-piece draws replicate (mean d -0.022167, standard deviation 0.000645). No 8,000-piece draw reaches the 0.02 threshold (mean d -0.008609, standard deviation 0.000424).

Table 25 reports order-3 total d across the three draws.

**Table 25. Order-3 total d per draw. This table checks whether the gap at order 3 matches the pattern at order 5.**

| Vocab | Draw 0 | Draw 1 | Draw 2 | Mean | SD |
|---|---|---|---|---|---|
| 8000 | -0.014525 | -0.013505 | -0.013873 | -0.013968 | 0.000517 |
| 16000 | -0.028025 | -0.027815 | -0.026588 | -0.027476 | 0.000776 |

All order-3 intervals exclude zero. The 16,000-piece mean is -0.027476, larger in magnitude than the order-5 mean.

Table 26 reports partial d (controlling for piece count and word length) at orders 5 and 3.

**Table 26. Partial d (piece count and word length controlled) across three draws, orders 5 and 3. This table tests whether the total-score gap survives piece-count control.**

| Order | Vocab | Draw 0 | Draw 1 | Draw 2 | Mean | SD |
|---|---|---|---|---|---|---|
| 5 | 8000 | -0.002701 [-0.007153, +0.001462] | -0.004776 [-0.008976, -0.000585] | -0.002849 [-0.007027, +0.001173] | -0.003442 | 0.001158 |
| 5 | 16000 | -0.021802 [-0.026442, -0.017348] | -0.017501 [-0.022056, -0.012699] | -0.019669 [-0.024281, -0.015081] | -0.019657 | 0.002151 |
| 3 | 8000 | -0.051455 | -0.052641 | -0.052128 | -0.052075 | 0.000595 |
| 3 | 16000 | -0.069374 | -0.064144 | -0.067468 | -0.066995 | 0.002647 |

The 16,000-piece partial d at order 5 (mean -0.019657) is about 11% smaller in magnitude than the total d (mean -0.022167), and all three intervals exclude zero. At order 3 the partial d is larger in magnitude than the total d.

Table 27 reports per-symbol and partial per-symbol d at order 5.

**Table 27. Per-symbol and partial per-symbol d (order 5) across three draws. This table tests whether normalizing by symbol count changes the direction of the gap.**

| Vocab | Draw | Per-symbol d [95% CI] | Partial per-symbol d [95% CI] |
|---|---|---|---|
| 8000 | 0 | +0.017881 [+0.015194, +0.020514] | -0.005705 [-0.010249, -0.001462] |
| 8000 | 1 | +0.019034 [+0.016397, +0.021625] | -0.004595 [-0.008874, -0.000369] |
| 8000 | 2 | +0.018311 [+0.015753, +0.020857] | -0.005616 [-0.009915, -0.001534] |
| 16000 | 0 | +0.001256 [-0.001377, +0.003860] | -0.018541 [-0.023426, -0.013777] |
| 16000 | 1 | +0.004414 [+0.001683, +0.007083] | -0.009717 [-0.014296, -0.004941] |
| 16000 | 2 | +0.002696 [+0.000216, +0.005353] | -0.014933 [-0.019574, -0.010292] |

Under per-symbol normalization the sign reverses at both vocabulary sizes (BPE higher, mean +0.018409 at 8,000 and +0.002789 at 16,000). The partial per-symbol d is negative (unigram higher) in every draw. These results are consistent with experiment 3: the per-symbol score favours BPE, and the partial per-symbol score favours unigram.

[FIGURE:fig3]

**Figure 3.** Mean d (rho BPE minus rho unigram) over three tail draws in experiment 5, for three score variants: total score, partial score (piece count and word length controlled), and per-symbol score. Each group has two bars, one for 8,000-piece and one for 16,000-piece vocabularies. Error bars show one standard deviation across the three draws. Negative values indicate unigram higher. The total-score and partial-score bars are negative at both sizes, while the per-symbol bars are positive (BPE higher). The 0.02 threshold is not drawn.

Table 28 reports the wide-grid discount sensitivity at order 5.

**Table 28. Wide-grid discount sensitivity (0.10 to 0.99): order-5 total d from the primary and wide grids, and the wide-grid optimum. This table tests whether the discount grid affects d.**

| Vocab | Draw | Primary d | Wide-grid d | Abs diff | Wide D (BPE / uni) |
|---|---|---|---|---|---|
| 8000 | 0 | -0.009098 | -0.009098 | 0.000000 | 0.80 / 0.80 |
| 8000 | 1 | -0.008392 | -0.008080 | 0.000312 | 0.80 / 0.75 |
| 8000 | 2 | -0.008336 | -0.008626 | 0.000290 | 0.80 / 0.75 |
| 16000 | 0 | -0.021428 | -0.021721 | 0.000293 | 0.80 / 0.75 |
| 16000 | 1 | -0.022456 | -0.022456 | 0.000000 | 0.80 / 0.70 |
| 16000 | 2 | -0.022617 | -0.022272 | 0.000345 | 0.75 / 0.70 |

The wide-grid optima at order 5 are interior (0.70 to 0.80), and the d values change by at most 0.000345 from the primary grid. The discount grid does not change the direction or magnitude of d at order 5 in this experiment.

Table 29 reports the count-at-least-2 subset at order 5.

**Table 29. Count-at-least-2 subset, order-5 total d per draw. This table checks whether restricting to types with count at least 2 changes the gap.**

| Vocab | Draw 0 | Draw 1 | Draw 2 |
|---|---|---|---|
| 8000 | -0.023700 | -0.022399 | -0.023225 |
| 16000 | -0.025191 | -0.026662 | -0.028325 |

On the count-at-least-2 subset, all d values exceed 0.02 in magnitude at both vocabulary sizes.

Table 30 reports pilot results from draw 0 at order 5.

**Table 30. Pilots (draw 0, order 5 total d), training the character model on a prefix of the language-model stream. The 1 MB, 16,000-piece cell is marked as unmatched because the unigram tokenizer reached only 10,993 pieces.**

| Stream | Vocab | d [95% CI] | Discount (BPE / uni) |
|---|---|---|---|
| 1 MB (1,032,868 chars) | 8000 | -0.000408 [-0.002523, +0.001715] | 0.70 / 0.70 |
| 1 MB | 16000 | +0.007515 [+0.005286, +0.009814] (UNMATCHED) | 0.70 / 0.80 |
| 5 MB (5,000,347 chars) | 8000 | -0.011034 [-0.013098, -0.008983] | 0.80 / 0.70 |
| 5 MB | 16000 | -0.017620 [-0.019796, -0.015429] | 0.80 / 0.70 |

The 1 MB pilot at 16,000 pieces has a positive d (+0.0075), but the unigram tokenizer built only 10,993 pieces from that stream, so the two tokenizers are not at matched vocabulary size; the sign at this size was not investigated. At 5 MB the gap is -0.0176 at 16,000, smaller in magnitude than 0.02 and nearer to the full-stream values of -0.0214 to -0.0226 in experiment 5.

Table 31 reports the placebo, audit and reproduction check.

**Table 31. Placebo, audit and reproduction check. This table records the label-permutation test, the independent re-derivation and the cross-experiment calibration.**

| Item | Value |
|---|---|
| Placebo (draw 0, 16k, order 5, 200 permutations) | d -0.002011, 95% CI [-0.004428, +0.000411], interval contains zero |
| Audit: draw 0, 16k d re-derived (scipy) | -0.02142786 vs stored -0.02142786, abs diff 1.1e-10, PASSED |
| Reproduction check, 8k (tolerance 0.005) | Observed -0.009098 vs reference -0.0139, diff 0.0048, within tolerance |
| Reproduction check, 16k (tolerance 0.005) | Observed -0.021428 vs reference -0.0281, diff 0.0067, NOT within tolerance |

The 16,000-piece reproduction check exceeds the 0.005 tolerance. The same direction holds but the value is smaller in magnitude than experiment 1's. The cause is not determined.

## Recovered outputs from iteration 1

Three sets of outputs from iteration 1 were recovered in this iteration.

The experiment 1 pilot logs record wall time and memory but not the pilot d values. The 1 MB pilot processed 1,000,398 normalized characters and 171,103 language-model word tokens over 21,644 tail word types in 48 seconds (peak memory 3.13 GB). The 5 MB pilot ran in 346 seconds (peak memory 1.13 GB). The pilot d values were written to scratch files that are not in the workspace, so they cannot be recovered here.

The experiment 2 self-test, placebo and seed-1 bootstrap were recovered from the artifact's output files [ARTIFACT:art_oRcl-JToH50F]. The self-test passed on all checks: partial rho is NaN where piece count equals word length (as expected), Spearman with heavy ties is -0.00565, partial rho with an added positive signal is 0.841, and partial rho of an outcome depending only on length is 0.0068 (near zero, as designed). The placebo (outcome shuffled) produced a BPE-minus-unigram rho difference of +0.00373 at 8,000 pieces, with a 95% bootstrap interval of [-0.00757, +0.01554] containing zero, and an R squared difference of -0.0000854. The seed-1 bootstrap gave BPE-minus-unigram intervals at 8,000 pieces of [0.10765, 0.12492] for R squared and [-0.13323, -0.11049] for rho, and at 16,000 pieces of [0.08596, 0.10068] for R squared and [-0.17983, -0.15277] for rho. These agree with the seed-0 intervals to about the third decimal place.

The experiment 1 rederivation from the saved per-type table agrees at six decimal places [ARTIFACT:art_YgcIXIsN6vAr]. The published d at 8,000 pieces is -0.013901 and the re-derived value is -0.013901. At 16,000 pieces the published d is -0.028085 and the re-derived value is -0.028085. The placebo (200 shuffles) gives d of -0.001005 at 8,000 (interval [-0.003468, +0.001136]) and -0.000167 at 16,000 (interval [-0.003023, +0.001908]).

## Where this sits against prior results

Piantadosi, Tily and Gibson [8] argued that word lengths are optimized for efficient communication, with frequent words kept short. The piece-count mechanism in this run is a neighbour of their length-frequency trade-off: BPE assigns fewer pieces to frequent substrings, and piece count is a second length measure. This run does not test length optimality and uses subword pieces rather than characters as the length measure.

Pimentel, Meister, Wilcox, Mahowald and Cotterell [9] computed a word-level Spearman correlation between per-word surprisal from a 32,000-vocabulary unigram model and word frequency. That work does not compare BPE against unigram segmentation. This run adds the BPE-unigram comparison and the partial and per-symbol controls.

Limisiewicz, Balhar and Marecek [10] studied how tokenization and vocabulary allocation affect multilingual language modelling, reporting, from a search snippet and not a full reading, that BPE vocabularies carry more frequent units. That paper was published at ACL 2023 (the review feedback for this iteration described a 2025 study; the bibliographic record gives 2023). This run adds a within-language frequency-prediction comparison rather than cross-language vocabulary allocation.

Bunzeck and Zarriess [11] compared character-level and subword models on forced-choice lexical decision, reporting that character models do well on frequent words (from a search snippet, not a full reading). This run shares the finding that the character-model score relates to word frequency, and adds the measurement of how the subword tokenizer modulates that relation.

## What this iteration established

The total-score gap at 16,000 pieces is negative (unigram higher) in every run across four experiments (1, 3, 4 and 5). The eight 16,000-piece total-score fits range from -0.0214 to -0.0281, all exceeding the 0.02 threshold. At 8,000 pieces every total-score gap is below 0.02, ranging from -0.0073 to -0.0139.

Partial control for piece count and word length reduces the 16,000 gap by about 31% in experiment 3 (from -0.0271 to -0.0188) and about 11% in experiment 5 (mean from -0.0222 to -0.0197). After control the gap is at or just below 0.02 on average, with intervals excluding zero in every draw.

Under per-symbol normalization the sign reverses: BPE is higher at both vocabulary sizes. At 8,000 pieces the experiment 3 value is +0.02112 with its interval excluding zero, and the experiment 5 mean is +0.01841. At 16,000 pieces the per-symbol d is small and positive (experiment 3 +0.00524, experiment 5 mean +0.00279).

The discount edge is not resolved. Order-5 discounts in experiment 3 sat at the top of its grid (0.96 to 0.98), while experiments 4 and 5 found interior optima (0.70 to 0.90). The alphabets differ (4,409 symbols in experiment 3 against 946 to 990 in experiments 4 and 5), and this was not tested as a cause.

The test split gives opposite signs at 16,000 across runs: experiment 1 is negative, experiments 3 and 4 are positive. The test-split result is not stable.

The piece-count R squared at 8,000 pieces on experiment 3's tail population is effectively tied between tokenizers (unigram 0.158, BPE 0.156). At 16,000 pieces BPE is higher in R squared (0.208 against 0.181) but unigram is higher in Spearman rho on experiment 1's population (Table 7). The piece-count mechanism in which BPE piece counts carry more frequency signal holds on experiment 2's population and does not hold on experiment 3's tail population at 8,000.

The order 3 to order 5 change in total rho (about 0.16 to 0.17) is about six times the 16,000 tokenizer gap, a descriptive comparison carried over from iteration 1.

**Dead ends.** The rare-word concentration prediction, carried from iteration 1, is not supported. In experiment 3 the 16,000-piece gap is concentrated in the above-median stratum (lower half -0.004, upper half -0.024), and at 8,000 pieces the lower-half gap is near zero in both experiments 1 and 3 (d +0.0034 in experiment 1 and +0.0005 in experiment 3). The concentration is among common words, not rare words. The piece-count mechanism in which BPE piece counts carry more frequency signal, tested on experiment 1's population, is a dead end: unigram piece counts track frequency slightly more closely than BPE on that population at both vocabulary sizes. The 8,000-piece total-score gap reaching 0.02 is a dead end: no run produced a value at or above 0.02.

**Hypothesis status.** The total-score 16,000 claim is replicated across all runs, draws and LM/tail combinations. The claim that the 16,000 gap survives control at the 0.02 threshold is not supported: partial d is below 0.02 in magnitude on average in the two experiments that ran it (-0.0188 in experiment 3, -0.0197 mean in experiment 5), and in one experiment 5 draw it is -0.0218, above 0.02. The claim that it holds under per-symbol normalization is not supported: the sign reverses. The 8,000 prediction (below 0.02) held in every run.

## What the next iteration takes from it

The open questions entering the next iteration are as follows. The choice of score (total, partial, per-symbol) determines whether the tokenizer effect is real or an artifact of piece count and symbol count, and the answer to the user's question depends on which score is chosen. No principled criterion has been stated for preferring one score over the others.

The factor-by-factor mechanism test from experiment 2 (varying type set, normalization and count source one at a time) has not been run. The discount and alphabet question is unresolved: experiment 3's large alphabet (4,409 symbols) produced grid-edge discounts while experiments 4 and 5's smaller alphabets (946 to 990 symbols) produced interior optima. The library-version question (tokenizers 0.23.1 against 0.21.1) is linked to experiment 4's calibration failure and has not been tested.

The test-split sign at 16,000 is not stable across runs and needs explanation. The sample-size question is open: the gap grew from the 1 MB to the 5 MB pilot, the full stream is four times the 5 MB pilot, and no run has tested a stream beyond 20 million characters.

## Bookkeeping

- Artifacts: experiment 3 [ARTIFACT:art_DyBdym8pW7hR] (outputs: `results/method_out.json`, `results/placebo.json`, `results/word_table.csv`); experiment 4 [ARTIFACT:art_dVAxSmqyCY7y] (outputs: `results/method_out.json`, `results/dev_curves.csv`, `results/run.log`); experiment 5 [ARTIFACT:art__ZnkLaqjLgI3] (outputs: `results/summary.csv`, `results/aggregate.json`, `results/draw*_V*.json`, `results/pilot.json`, `results/placebo.json`, `results/audit_rederive.json`, `run_log.txt`).
- Runtimes: experiment 4 about 1,603 seconds on 2 vCPUs; experiment 5 about 10 minutes per draw, peak memory about 1.75 GB; experiment 3 build about 6 minutes, statistics about 58 minutes on 2 workers.
- Preregistration hashes: experiment 3 SHA-256 05abdaef...b85e3f; experiment 5 SHA-256 f0231fb0..., written before any draw.
- Crossref check of the bibliography: six DOIs (Sennrich, Kudo, Bostrom, Chen, Piantadosi, Pimentel) matched on title, year and venue. The arXiv entries (Merity, Zhemchuzhina, Limisiewicz, Bunzeck) are not in Crossref.
- Iteration-1 bookkeeping is unchanged.

# What we have learned so far

This run asks whether the choice between BPE and unigram subword tokenization changes the Spearman correlation between a character 5-gram's per-word score and held-out word frequency, on English Wikipedia text. The statistic d, defined as rho(BPE) minus rho(unigram), is negative when unigram segmentation produces a higher correlation. Five experiments (1 to 5) and a literature survey have been run. Four of them compute the total-score comparison at two vocabulary sizes (8,000 and 16,000 pieces): experiments 1, 3, 4 and 5. Experiment 2 tests piece counts against frequency directly, and the survey found no published test of the comparison. Experiment 1 and experiment 4 each used one language-model sample and one tail sample; experiment 3 used three combinations of samples, and experiment 5 used three disjoint draws.

On total score at 16,000 pieces, d is negative in every run. The eight values range from -0.0214 to -0.0281, all exceeding the 0.02 threshold, with intervals excluding zero. This result replicates across experiments 1, 3, 4 and 5, across different discount grids (0.5 to 0.9, 0.30 to 0.995, 0.10 to 0.99), and across different data draws. At 8,000 pieces the total-score d ranges from -0.0073 to -0.0139, below the 0.02 threshold in every run. The 8,000 prediction (below 0.02) holds.

Controlling for piece count and word length through partial correlation reduces the 16,000 gap. In experiment 3 the reduction is about 31% (from -0.0271 to -0.0188); in experiment 5 it is about 11% (mean from -0.0222 to -0.0197). After control the gap is at or just below 0.02 on average, with intervals still excluding zero. The partial d at 8,000 pieces is small (-0.0055 in experiment 3, -0.0034 mean in experiment 5).

Under per-symbol normalization the sign reverses. BPE is higher at both vocabulary sizes, with d of +0.0211 at 8,000 and +0.0052 at 16,000 in experiment 3, and +0.0184 and +0.0028 (means) in experiment 5. At 8,000 pieces the experiment 3 interval excludes zero and the magnitude is above 0.02. The partial per-symbol d is negative (unigram higher) in every draw, so the reversal depends on whether the piece-count confound is removed.

The mechanism hypothesis, that BPE piece counts explain more frequency variance than unigram piece counts, holds on experiment 2's population (16,432 lowercase letter types, R squared 0.250 against 0.133 at 8,000) and does not hold on experiment 3's tail population at 8,000 pieces (R squared 0.156 against 0.158). At 16,000 pieces BPE is higher in R squared on experiment 3's population (0.208 against 0.181), but unigram is higher in Spearman rho on experiment 1's population. The mechanism is population-dependent and not settled.

The discount question is not resolved. Experiment 3's order-5 discounts (0.96 to 0.98) sat at the grid edge; experiments 4 and 5 found interior optima (0.70 to 0.90). The alphabets differ in size (4,409 against 946 to 990 symbols), and no run has tested whether the alphabet causes the difference. The test split at 16,000 gives opposite signs across runs (negative in experiment 1, positive in experiments 3 and 4), so the test-split result is not stable.

The hypothesis status is as follows. The total-score 16,000 claim is confirmed: d exceeds 0.02 in every run. The claim that this gap survives control at the 0.02 threshold is not confirmed: partial d is below 0.02 in magnitude on average in the two experiments that ran it (-0.0188 in experiment 3, -0.0197 mean in experiment 5), and in one experiment 5 draw it is -0.0218, above 0.02. The claim that it holds under per-symbol normalization is not confirmed: the sign reverses. The 8,000 prediction (below 0.02) is confirmed.

The dead ends are: the rare-word concentration prediction (the gap is among common words, not rare words, in every run), the piece-count mechanism in which BPE piece counts carry more frequency signal, tested on experiment 1's population (unigram piece counts track frequency more closely on that population), and the 8,000-piece total-score gap reaching 0.02 (no run produced it).

The open questions are: which score (total, partial, per-symbol) answers the question and why the answer depends on it; the factor-by-factor mechanism test not yet run; the discount and alphabet question; the library-version question; the test-split sign; and the sample-size question (the gap grew from 1 MB to 5 MB pilots, and no run has tested beyond the 20-million-character stream).

The answer to the user's question: yes, at 16,000 pieces on total score, unigram segmentation produces a higher Spearman correlation by 0.021 to 0.028. No, at 8,000 pieces on total score. The answer depends on normalization: under per-symbol scoring BPE is higher at both sizes, by a small margin at 16,000 pieces. These results depend on one language-model sample and one tail sample per experiment, with replicate draws confirming the total-score direction.

# References

[1] Rico Sennrich, Barry Haddow and Alexandra Birch. Neural Machine Translation of Rare Words with Subword Units. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 1715-1725, 2016. doi:10.18653/v1/P16-1162

[2] Taku Kudo. Subword Regularization: Improving Neural Network Translation Models with Multiple Subword Candidates. Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 66-75, 2018. doi:10.18653/v1/P18-1007

[3] Stephen Merity, Caiming Xiong, James Bradbury and R. Socher. Pointer Sentinel Mixture Models. International Conference on Learning Representations, 2016. arXiv:1609.07843

[4] Kaj Bostrom and Greg Durrett. Byte Pair Encoding is Suboptimal for Language Model Pretraining. Findings of the Association for Computational Linguistics: EMNLP 2020, pp. 4617-4624. doi:10.18653/v1/2020.findings-emnlp.414

[5] E. Zhemchuzhina, Nikolay D. Filippov and Ivan P. Yamshchikov. Pragmatic Constraint on Distributional Semantics. arXiv:2211.11041, 2022.

[6] Stanley F. Chen and Joshua Goodman. An empirical study of smoothing techniques for language modeling. Computer Speech and Language 13(4):359-393, 1999. doi:10.1006/csla.1999.0128

[7] Hugging Face. tokenizers: Fast state-of-the-art tokenizers for research and production. Software, 2025. https://github.com/huggingface/tokenizers

[8] S. Piantadosi, H. Tily and Edward Gibson. Word lengths are optimized for efficient communication. Proceedings of the National Academy of Sciences 108(9):3526-3529, 2011. doi:10.1073/pnas.1012551108

[9] Tiago Pimentel, Clara Meister, E. Wilcox, Kyle Mahowald and Ryan Cotterell. Revisiting the Optimality of Word Lengths. Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 2240-2255, 2023. doi:10.18653/v1/2023.emnlp-main.137

[10] Tomasz Limisiewicz, Jiri Balhar and David Marecek. Tokenization Impacts Multilingual Language Modeling: Assessing Vocabulary Allocation and Overlap Across Languages. Annual Meeting of the Association for Computational Linguistics, pp. 5661-5681, 2023. arXiv:2305.17179

[11] Bastian Bunzeck and Sina Zarriess. Subword models struggle with word learning, but surprisal hides it. Annual Meeting of the Association for Computational Linguistics, 2025. arXiv:2502.12835
