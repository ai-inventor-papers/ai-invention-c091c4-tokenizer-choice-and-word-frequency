# Reproducing the tokenizer gap experiment

This document lists every step needed to re-run the experiment from scratch. All paths are relative to this folder. The reader supplies nothing private: all data are public, no API keys are needed, and the computation runs on a commodity CPU.

## 1. Obtain the code

The experiment lives in one folder of a public GitHub repository. Clone the repository, then change into the experiment folder.

```
git clone <repository-url>
cd <repository>/gen_art_experiment_3
```

## 2. Set up the environment

Python 3.12 is required. Create a virtual environment with uv and install the pinned dependencies.

```
uv venv .venv
source .venv/bin/activate
uv pip install \
  numpy==2.5.5 scipy==1.18.1 tokenizers==0.21.1 \
  pyarrow==27.0.0 huggingface-hub==0.36.2 \
  certifi==2026.11.20 charset-normalizer==3.5.3 \
  filelock==4.7.0 fsspec==2026.9.0 hf-xet==1.8.2 \
  idna==3.22 packaging==26.4 pyyaml==6.0.5 \
  requests==2.34.2 tqdm==4.70.2 \
  typing-extensions==4.16.0 urllib3==2.8.1
```

Every version is pinned in pyproject.toml and listed above. No GPU is needed. The full run uses 2 worker processes and peaks at a few gigabytes of memory.

## 3. Obtain the data

The experiment uses WikiText-103 raw (Salesforce/wikitext, configuration wikitext-103-raw-v1), pinned to commit `b08601e04326c79dfdd32d625aee71d232d685c3`. The prep script fetches the data through the Hugging Face Hub. No API key is required.

To control where the Hub caches files, set the environment variable `HF_HOME` before running.

```
export HF_HOME=/path/to/cache   # optional
python prep_data.py
```

This downloads the train, validation and test Parquet files and writes the local data structures the pipeline expects.

## 4. Run the pipeline

Four commands run in order. Each depends on the output of the one before.

**Build stage.** Train the BPE and unigram tokenizers (vocabulary sizes 8 000 and 16 000), segment all word types, fit the interpolated Kneser-Ney character models (orders 3 and 5), and score every tail type. Takes about 5 minutes.

```
python method.py --stage build
```

**Statistics stage.** Compute Spearman correlations, partial correlations, bootstrap confidence intervals (2 000 resamples) and placebo permutation tests (200 shuffles) across three data draws, two vocabulary sizes and two model orders. Takes about 60 minutes with 2 workers.

```
python method.py --stage stats --boot 2000 --placebo 200 --workers 2
```

**Export stage.** Write the datasets-format JSON files from results/word_table.csv. Takes about 3 seconds.

```
python method.py --stage export
```

This produces four files at the workspace root. full_method_out.json contains all 127 271 tail word types from the primary draw. mini_method_out.json contains 1 000 types and preview_method_out.json contains 20. method_out.json is the same as full. Each file holds a "datasets" list where every example has an input field (the word), an output field (its tail count), metadata_fold 1, metadata fields for character count and piece counts per tokenizer, and predict_ fields giving the total log-probability under BPE and unigram segmentation at vocabulary sizes 16 000 and 8 000 with order 5. The aggregate statistics themselves remain in results/method_out.json.

## 5. Seeds

The experiment uses fixed seeds throughout. The article permutation seed is 0 (numpy default_rng(0)). Bootstrap seeds start at 20260 plus offsets. The placebo seed offset is 7. All seeds are recorded in the preregistration.

## 6. Verify the preregistration

The file preregistration.md was written before any statistic was computed. Its SHA-256 hash is recorded in results/method_out.json under the key `prereg_sha256`. To verify, compare the recorded hash against the hash of preregistration.md.

## 7. Optional checks

**Independent re-derivation.** An independent script reads results/word_table.csv and recomputes the headline Spearman d and the placebo interval using only scipy. It does not read any pipeline output other than the word table.

```
python checks/rederive_headline.py
```

The re-derived d should match the pipeline value (d = -0.02712 for vocabulary 16 000, order 5). The placebo interval should contain zero. Partial statistics are not independently re-derived.

**Smoke test.** A fast end-to-end run with 20 bootstrap resamples and 20 placebo permutations confirms that the pipeline executes without error. It is not intended to match the full-run statistics.

```
python method.py --smoke --stage all --boot 20 --placebo 20
```

## 8. Outputs

The pipeline writes these files, all under relative paths from the experiment folder.

- results/method_out.json: all statistics, confidence intervals, verdicts and descriptive checks.
- results/placebo.json: the full set of placebo-permuted d values.
- results/word_table.csv: per-type scores, frequencies, piece counts and lengths.
- results/derived/: per-draw score arrays (npz), metadata and the alphabet.
- results/report.md: the written results section.
- Root datasets files (written by the export stage): full_method_out.json (all 127 271 primary-draw types), mini_method_out.json (1 000 types), preview_method_out.json (20 types), method_out.json (same as full).

## 9. Known limitations

The discount search hit the top of its grid (0.96 to 0.98) in every model configuration. The experiment uses only three data draws, covers English only, and does not include a neural language model baseline.
