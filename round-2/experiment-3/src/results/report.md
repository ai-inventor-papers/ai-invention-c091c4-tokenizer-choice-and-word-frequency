# Results report

## Question

Does the choice of subword tokenizer (BPE vs unigram LM, HF tokenizers 0.21.1, Whitespace pre-tokenizer, vocabulary sizes 8 000 and 16 000) change how well a character 5-gram interpolated Kneser-Ney model predicts English word frequencies? The criterion is the Spearman correlation (rho) between the total log-probability of a segmented word and the natural log of its held-out count. The headline statistic d is rho(BPE) minus rho(unigram), so a negative d means the unigram tokenizer predicts frequency better.

## Design

WikiText-103 raw train (29 445 articles, seeded permutation, numpy `default_rng(0)`) was split into four disjoint slices: two language-model training draws of 1 164 articles each and two tail (evaluation) draws of 1 740 articles each. BPE and unigram tokenizers were trained on the same LM draw. Character 5-gram and 3-gram interpolated Kneser-Ney models were fit on the segmented LM text with a single absolute discount D selected on the validation split. About 127 000 tail types (after excluding types whose segmentation contains [UNK] under either tokenizer) were scored under both tokenizers. Statistics were computed with 2 000 paired bootstrap resamples over word types and 200 label-permutation placebos. The preregistration (SHA-256 `05abdaef...b85e3f`) was written before any statistic was computed and its hash was verified at the start of both pipeline stages.

## Results

The unigram tokenizer produces a slightly higher total-score correlation with held-out frequency than BPE at both vocabulary sizes, but the gap is small and does not survive piece-count and length controls at the preregistered threshold.

### Order 5 (headline)

| Statistic | 16k d [95% CI] | 8k d [95% CI] |
|-----------|----------------|---------------|
| Total d | -0.0271 [-0.0292, -0.0250] | -0.0120 [-0.0141, -0.0097] |
| Partial total d (controls: piece count, length) | -0.0188 [-0.0233, -0.0141] | -0.0055 [-0.0096, -0.0013] |
| Per-symbol d (uncontrolled) | +0.0052 [+0.0025, +0.0080] | +0.0211 [+0.0185, +0.0241] |
| Partial per-symbol d | -0.0127 [-0.0174, -0.0082] | -0.0038 [-0.0079, +0.0003] |
| Stratified total d | -0.0438 [-0.0488, -0.0385] | -0.0082 [-0.0129, -0.0032] |
| Stratified per-symbol d | -0.0008 [-0.0051, +0.0036] | +0.0240 [+0.0205, +0.0278] |

Replication draws confirmed the sign of total d at both vocabularies. At 16k, total d was -0.0275 (LM draw B, tail A) and -0.0255 (LM draw A, tail B). At 8k, -0.0127 and -0.0115 respectively.

### Order 3 (secondary)

| Statistic | 16k d [95% CI] | 8k d [95% CI] |
|-----------|----------------|---------------|
| Total d | -0.0300 [-0.0318, -0.0281] | -0.0151 [-0.0168, -0.0134] |
| Partial total d | -0.0606 [-0.0652, -0.0560] | -0.0486 |
| Per-symbol d (uncontrolled) | +0.0126 [+0.0091, +0.0161] | +0.0377 [+0.0338, +0.0416] |
| Partial per-symbol d | -0.0719 [-0.0767, -0.0670] | -- |

## Verdict

The preregistered decision rule requires partial d and per-symbol d each to reach at least 0.02 in magnitude with CIs excluding zero, to share the sign of total d, and to be backed by a replication draw whose total d also reaches 0.02 in magnitude with the same sign.

**16k, order 5 (headline): piece-count or symbol-count artifact.** Total d holds (-0.027, CI excludes zero), but partial total d is -0.019 (below the 0.02 threshold) and uncontrolled per-symbol d has the opposite sign (+0.005). Both readings of the preregistration give the same answer at order 5.

**8k, order 5: not supported.** Total d is -0.012, below 0.02 in magnitude.

**16k, order 3:** Under the reading that "per-symbol d" means the partial per-symbol d, the verdict is "survives control." Under the reading that it means the uncontrolled per-symbol d (+0.013, opposite sign), the verdict is "piece-count or symbol-count artifact." The preregistration does not settle which reading applies. Because order 5 is the headline and both readings agree there, this ambiguity does not change the headline conclusion.

**8k, order 3: not established.** Total d is -0.015, below the 0.02 threshold.

**Plain-language summary.** The tokenizer effect on total score is real in the narrow sense that its CI excludes zero in every draw, but it is small (about -0.027 at 16k and -0.012 at 8k, against a length-only rho of about 0.10). After controlling for piece count and character length the gap shrinks by about 30% at 16k (to -0.019) and to about -0.006 at 8k. Under per-symbol normalization the sign reverses. The gap is therefore mostly consistent with a piece-count or segmentation-granularity effect, not a clean tokenizer-identity effect. Piece count alone explains about 21% (BPE) and 18% (unigram) of variance in log frequency at 16k, and 16% at 8k for both tokenizers.

## Robustness and checks

**Placebo.** All 12 configurations passed the label-permutation check (200 permutations). Every permuted d had a 95% interval containing zero, with means at or below 0.0004 in magnitude.

**Length-only predictor.** A score equal to minus the character count of the word gave rho = 0.0995 (reference value 0.101).

**Whole-word reference.** An unsegmented character 5-gram (LM draw A, 16k exclusion set) gave rho = 0.509 (reference about 0.495).

**Seed-0 replication check.** Order-5 total d differed from prior-run reference values by +0.0019 at 8k and +0.0010 at 16k, both within the 0.005 tolerance. The pipeline was not tuned to match.

**Median-split descriptive.** At 16k order 5, total d was -0.004 in the lower-frequency half and -0.024 in the upper half. This was not tested as a primary result.

**Test-split descriptive.** Using official test-split counts as the frequency variable, total d was +0.037 at 16k order 5 (sign differs from the tail-split result) and -0.010 at 8k. The sign difference at 16k is reported as unexplained. A likely but untested cause is the different frequency criterion and a restricted, mostly low-count type set.

## Deviations from the preregistration and interpretation choices

**Discount at the grid edge.** In all 12 models the selected discount D is 0.96 or 0.98, the top of the admissible range (D must be less than 1). The preregistered grid-extension rule was applied, extending the grid to 0.02-0.98. Validation cross-entropy falls monotonically toward 0.98. These smoothers are therefore effectively untuned. This is a finding and a limitation.

**Stratified statistic definition.** The preregistration left the stratified-rho definition unspecified. The chosen definition uses each tokenizer's own piece-count values, with sparse values pooled into bins of at least 200 types (bins fixed from the full sample). Stratified rho per tokenizer is the size-weighted mean of within-stratum Spearman rho, and d is the difference.

**Per-symbol d ambiguity.** The preregistered decision rule names "per-symbol d" without specifying whether it means the uncontrolled or the partial per-symbol d. The code reads it as the partial per-symbol d. Both readings are reported for each verdict.

**Alphabet.** The alphabet has 4 409 symbols (all word characters of the full WikiText train, validation and test text, plus "|", " " and "#"). This large alphabet affects the uniform base of the lowest-order distribution and the edge discount. The result has not been checked for other alphabet choices.

**Other choices.** Tokenizer model files were not saved (the segmentation is reproduced by `method.py`). No figures were produced. The median-split and test-split checks are descriptive only, as stated in the preregistration.

## Limitations

The study used only three data draws (one primary, two replication), so between-draw variability is estimated from three points. Only a character n-gram Kneser-Ney baseline was tested, with no neural language model and no second tokenizer family, so the claim is narrowed to this model class. The discount selected at the grid edge means all smoothers are effectively untuned. The per-symbol verdict ambiguity noted above applies. The test-split sign flip at 16k is unexplained. The alphabet is large (4 409 symbols) and the effect of other alphabet choices is unknown. The study covers English WikiText-103 only.

## Files

| File | Contents |
|------|----------|
| `results/method_out.json` | All primary, replication and descriptive statistics |
| `results/placebo.json` | Label-permutation null distributions |
| `results/word_table.csv` | Per-type scores and frequencies for 127 271 tail types (primary draw) |
| `results/derived/` | 12 `.npz` files (per-type score arrays, about 0.2 GB) |
| `results/data_info.json` | Dataset commit hash and slice sizes |
| `results/preregistration_sha256.txt` | Verified hash of the preregistration |
| `preregistration.md` | Full preregistration text |
