# Subword tokenizer choice and character-level frequency prediction

## Summary

This experiment asks how the choice of subword tokenizer (BPE versus unigram LM) changes how well a character-level interpolated Kneser-Ney model predicts held-out English word frequency. The score is Spearman rho between the model's log-probability for each word type and the log of its count in a disjoint frequency tail. The difference d = rho(BPE) minus rho(unigram) is negative in every condition, so unigram segmentation always gives a higher correlation. At vocabulary size 8000, d = -0.014 with a 95 percent bootstrap confidence interval (CI) that excludes zero, but the absolute value falls below the pre-registered 0.02 threshold, so the verdict is no difference at threshold. At vocabulary size 16000, d = -0.028 with CI excluding zero and absolute value above 0.02, so the verdict is a difference at threshold, with unigram ahead. Effect sizes are small (about 0.01 to 0.03 Spearman) and come from a single LM sample and a single tail sample.

## What was done

The data source is Salesforce/wikitext, config wikitext-103-raw-v1, pinned at commit b08601e. Text was normalized with NFKC (no lowercasing). A word is a maximal run of `[A-Za-z0-9']` with outer apostrophes stripped. An article-level seeded split (seed 0) produced two disjoint streams from the training partition. The LM stream (1,164 articles, about 20M normalized characters, 3.46M word tokens) served for tokenizer training and character-model training. The frequency tail (1,740 articles, 5.01M word tokens, 129,438 word types) provided the held-out frequency counts.

BPE and unigram tokenizers were trained with Hugging Face tokenizers 0.21.1, using a Whitespace pre-tokenizer, at vocabulary sizes 8000 and 16000. Mean pieces per word type ranged from 2.59 (BPE 16k) to 3.45 (unigram 8k). Each word type was converted to a character stream by concatenating piece characters with "|" as the piece-boundary marker and a space between words.

An interpolated Kneser-Ney language model was fit at orders 1, 3, and 5 on each of the four segmented character streams. A single absolute discount was chosen on the official validation split (DEV, 183,780 tokens) from the grid {0.5, 0.6, 0.7, 0.8, 0.9}. The score for each tail word type is the model's total log-probability over its character sequence.

Statistical testing used 2000 paired bootstrap resamples over word types. The pre-registered thresholds are 0.02 for |d| and 0.01 for the bootstrap half-width.

## Results

**Primary comparison (order 5, all 129,438 word types):**

| Vocab | rho BPE | rho unigram | d | 95% bootstrap CI | Half-width |
|------:|--------:|------------:|------:|------------------:|-----------:|
| 8000 | 0.4368 | 0.4507 | -0.0139 | [-0.0162, -0.0116] | 0.0023 |
| 16000 | 0.4569 | 0.4850 | -0.0281 | [-0.0303, -0.0259] | 0.0022 |

At 8k, |d| < 0.02 and the CI excludes zero, so there is no difference at threshold. At 16k, |d| > 0.02 and the CI excludes zero, so unigram is ahead at threshold. Neither result is inconclusive (half-widths are about 0.002, well below the 0.01 limit).

**Secondary results (order 5, frequency strata):**

| Stratum | Vocab | d | 95% CI |
|:--------|------:|------:|-------:|
| Count >= 2 | 8000 | -0.0288 | [-0.0319, -0.0259] |
| Count >= 2 | 16000 | -0.0274 | [-0.0303, -0.0246] |
| Below-or-at median (count <= 2) | 8000 | +0.0034 | [-0.0004, +0.0070] |
| Below-or-at median (count <= 2) | 16000 | -0.0047 | [-0.0087, -0.0010] |
| Above median (count > 2) | 8000 | -0.0358 | [-0.0392, -0.0324] |
| Above median (count > 2) | 16000 | -0.0208 | [-0.0241, -0.0177] |

- Orders 1 and 3 (all types, d and CI). Order 3: 8k d = -0.0205 [-0.0223, -0.0187], 16k d = -0.0323 [-0.0342, -0.0304]. Order 1: 8k d = -0.0324 [-0.0339, -0.0309], 16k d = -0.0321 [-0.0335, -0.0306].
- Concentration test (d_low minus d_high, order 5): 8k +0.0393 [0.0341, 0.0445], 16k +0.0161 [0.0108, 0.0210]. The positive sign is what the pre-registered wording literally tests. In practice, however, it arises because the above-median stratum is where unigram is ahead (d_high is negative and large), not because the below-median stratum has a larger effect (d_low is near zero). The substantive prediction that the difference is concentrated among low-frequency words is not supported. This is a wording mistake in the pre-registration, noted in the deviations section below.
- Replicates (3 resampled tokenizer-training corpora, char model fixed). Order-5 d per replicate at 8k: -0.013, -0.013, -0.015 (SD 0.001); at 16k: -0.027, -0.027, -0.027 (SD 0.0004). These measure tokenizer-training variance only.
- Partial Spearman controlling for word length (order 5, all types): 8k BPE 0.474, unigram 0.486; 16k BPE 0.501, unigram 0.520.
- Reference baselines. Length-only predictor: rho = 0.101. No-subword order-5 model (whole word as characters, no markers): rho = 0.495.
- Mechanism check (Spearman of piece count with log frequency): 8k BPE -0.356, unigram -0.381; 16k BPE -0.420, unigram -0.441. More pieces go with lower frequency, as expected. The unigram arm produces more pieces on average yet predicts better at high frequency, which remains an open point.
- Descriptive TEST check (order 5, Spearman with official test split counts): 8k BPE 0.346, unigram 0.365; 16k BPE 0.363, unigram 0.380. Same direction as the primary.
- Sensitivity (no piece-boundary marker): both arms produce identical character strings for every word, so rho is 0.4945 and d = 0 by construction. This is degenerate, not evidence. It shows that any tokenizer effect in this design passes only through the piece-boundary marker.

## Pre-registered decisions and verdicts

The thresholds were set before the run: |d| >= 0.02 to declare a difference, half-width < 0.01 to avoid an inconclusive call. At 8k, no difference at threshold. At 16k, a difference at threshold with unigram ahead. The concentration test has a positive sign (matching the literal pre-registered wording), but the direction reflects a large negative d in the above-median stratum rather than a large effect among low-frequency types. The pre-registration worded the test so that "positive means concentrated among rare words," yet positive here means the opposite. This is a wording error in PREREG.md and the substantive prediction is not supported.

## Deviations from the plan

1. Quartile frequency bins replaced by count bins (count 1, 2-3, 4-9, 10+) because most types occur once and quartiles collapse. Rho is undefined (null) for the count-1 bin.
2. Full bootstrap (all subsets and concentration) ran only at order 5. Orders 1 and 3 get all-types bootstrap only. Subset rho at orders 1 and 3 is descriptive.
3. Tokenizers pinned to 0.21.1 because version 1.0.0 removed the trainer API.
4. Whitespace pre-tokenizer splits apostrophes, so "don't" becomes separate pre-tokens.
5. No continuation markers, so the removal step is a no-op.
6. Unknown pieces are a single UNK symbol.
7. Replicates resample only the tokenizer-training corpus, not the character model or the tail.
8. PREREG.md was not placed under version control (the workspace is not a repository). Its file timestamp records when it was written.
9. Figures: none produced (optional in the plan).
10. Peak RSS was 3.21 GB, under the 3.5 GB cap, so no scale-down was needed.

## Limitations

The discount grid is bounded at 0.9 for order 5 and at 0.5 for order 1, and the chosen discounts sit at these edges in every condition. A wider grid was not run and was not pre-registered. Only one 20 MB LM sample and one 5M-token tail were used, so there is no variance estimate over data samples. The tail is training-distribution text, not the official test split (TEST results are descriptive only). The 0.02 threshold is from the plan and is not power-derived; the half-width is reported so a reader can judge it. Word types were built with a Whitespace pre-tokenizer on NFKC-normalized words, so the segmentation is not linguistic morphology.

## Layout

- `method.py` -- full study code (data loading, tokenizer training, KN model, scoring, bootstrap, all outputs); the inline dependency header lets `uv run method.py` install its packages
- `tests_toy.py` -- unit checks (KN normalization sums to 1, piece-separator removal reproduces words, Spearman with ties matches scipy)
- `PREREG.md` -- pre-registration (thresholds, splits, analysis plan, written before the run)
- `pyproject.toml` -- pins the full environment
- `full_method_out.json` -- one example per frequency-tail word type, all 129,438 types (about 84 MB, exp_gen_sol_out schema); aggregate metrics in top-level metadata under aggregate_results
- `mini_method_out.json` -- 3 examples (exp_gen_sol_out schema)
- `preview_method_out.json` -- 10 examples (exp_gen_sol_out schema)
- `method_out.json` -- aggregate metrics (also copied in results/)
- `results/per_type_scores.csv` -- per-type log-probabilities, piece counts, and counts (about 25 MB)
- `results/rederive_check.py` -- independent re-derivation check; reads results/per_type_scores.csv and results/method_out.json
- `results/rederive_check_out.json` -- output of rederive_check.py
- `logs/` -- run logs (full_run.log, scale_1mb.log, scale_5mb.log)
- `README.md` -- this file
- `.aii/manifest.yaml` -- machine-readable experiment manifest

## How to run

`uv run method.py` runs the full study. The inline dependency header in method.py lets uv install the needed packages automatically. The full run takes about 27 minutes on 2 shared vCPUs with 2.46 GB peak memory. On first run it downloads the pinned dataset into `scratch/data/`. pyproject.toml pins the full environment.

Options: `--lm-chars`, `--tail-words`, `--vocabs`, `--orders`, `--reps`, `--nboot`, `--identity`.

`uv run tests_toy.py` runs the unit checks.

Top-level outputs written by method.py: `full_method_out.json` (one example per word type, all 129,438 types, about 84 MB), `mini_method_out.json` (3 examples), `preview_method_out.json` (10 examples), and `method_out.json` (aggregate metrics). Each file has the exp_gen_sol_out schema shape. Aggregate metrics are in the top-level metadata under aggregate_results, with keys such as predict_bpe8000_o5, predict_uni16000_o3, predict_nosubword_o5, metadata_pieces_bpe8000, metadata_tail_count, metadata_test_count, and metadata_length_chars. The results/ folder holds per_type_scores.csv, a copy of method_out.json, and the re-derivation files rederive_check.py and rederive_check_out.json.

## Restoring removed files

- `scratch/data/` (WikiText-103 raw parquet, about 315 MB): run `uv run method.py`, which re-downloads Salesforce/wikitext at the pinned commit.
- `scratch/cache/` (pickled article split): rebuilt automatically by `uv run method.py`.
- `scratch/.venv/` (local Python environment): `uv venv scratch/.venv && VIRTUAL_ENV=$PWD/scratch/.venv uv pip install "tokenizers==0.21.1" scipy numpy pyarrow huggingface_hub`.
