# BPE vs unigram tokenizer: word-frequency ranking by a character n-gram model (tuned discount)

Question: does the choice of subword tokenizer (BPE or unigram) change how well a character-level
interpolated Kneser-Ney model ranks English word types by corpus frequency?

## What was done
- Data: WikiText-103 raw (Salesforce/wikitext, revision b08601e04326c79dfdd32d625aee71d232d685c3).
  Official train articles split by a seeded shuffle (seed 0) into 1,164 LM articles and 1,740 tail articles.
  Official validation is used for choosing the discount; the test split is descriptive only.
- Tokenizers: BPE and unigram (HF `tokenizers`), vocabulary 8k and 16k, trained on LM words only.
- Language model: interpolated Kneser-Ney over characters of piece strings, orders 1, 3, 5.
  Discount D chosen per (tokenizer, vocabulary, order) by bits per character on validation over 0.30-0.95 (step 0.05) plus 0.995.
- Measure: Spearman rho between a type's log-probability and log(tail count); d = rho_BPE - rho_unigram;
  paired word-type bootstrap (2000 resamples) for intervals. Placebo, calibration against a prior fixed-grid run, and a test-split descriptive check are included.

## Layout
- `method.py`: full pipeline (run with `uv run method.py`; add `--smoke` for a tiny check).
- `results/method_out.json`: all d values, rho, intervals, D*, interior flags, calibration, placebo, test-split values.
- `results/dev_curves.csv`: validation bits per character for every discount.
- `results/report.md`: verdict, calibration, tables, caveats.
- `results/split_indices.json`: article indices for the LM and tail samples.
- `results/run.log`: console log of the full run.

## How to run
```
uv run method.py
```
Runtime on 2 vCPUs: about 27 minutes (dominated by bootstraps). The dataset is downloaded from the Hugging Face Hub at the pinned revision.

## Restoring removed files
Nothing is marked for deletion. The dataset is fetched at run time from the Hub and is not stored in this workspace.
