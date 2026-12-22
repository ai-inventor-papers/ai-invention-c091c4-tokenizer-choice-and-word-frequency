# Reproducing this experiment

## 1. Get the code

The workspace is published as one folder of a public GitHub repository. Clone the repository and change into that folder. All paths below are relative to that folder.

## 2. Requirements

- Python 3.12 (3.12.14 was used).
- Linux (Ubuntu-like). Two CPU cores and about 4 GB of RAM are enough. No GPU is needed. No Docker is needed.
- uv (the Python package manager) must be installed.

## 3. Create the environment

Create a virtual environment and install the exact pins listed in pyproject.toml.

```
uv venv .venv
uv pip install -r pyproject.toml
```

Alternatively, run `uv sync` if the lockfile is present.

The key pinned packages are:

- tokenizers==0.21.1 (version 1.0 removed the trainer API that this code uses)
- scipy==1.18.1
- numpy==2.5.5
- pyarrow==27.0.0
- huggingface_hub==0.36.2

## 4. Data download

The dataset is Salesforce/wikitext, config wikitext-103-raw-v1, from the Hugging Face Hub at pinned commit b08601e04326c79dfdd32d625aee71d232d685c3. The first run of method.py downloads it automatically into scratch/data/ (about 315 MB).

No API keys or environment variables are required. An optional HF_TOKEN environment variable speeds downloads but is not necessary. No uploaded user files are used.

## 5. Run the experiment

Run the following commands in order.

### 5a. Scaling step 1 (about 50 seconds)

```
uv run method.py --lm-chars 1000000 --tail-words 200000 --vocabs 8000 --orders 1,3 --reps 0 --nboot 200 --out scratch/test1mb.json
```

### 5b. Scaling step 2 (about 6 minutes)

```
uv run method.py --lm-chars 5000000 --tail-words 1000000 --vocabs 8000 --orders 1,3,5 --reps 3 --nboot 2000 --out scratch/test5mb.json
```

### 5c. Full run (about 27 minutes, peak memory 2.46 GB)

```
uv run method.py
```

This uses the defaults: 20,000,000 LM characters, 5,000,000 tail tokens, vocabulary sizes 8000 and 16000, orders 1, 3, and 5, 3 replicates, and 2000 bootstrap resamples. method.py writes all output files directly: full_method_out.json, mini_method_out.json, preview_method_out.json, and method_out.json at the top level, plus per_type_scores.csv and a copy of method_out.json in results/.

Verified: `uv run method.py` completes in an isolated copy with a 1 MB configuration in about 43 seconds. The full run takes about 27 minutes with 2.46 GB peak memory. The headline numbers are unchanged: order-5 all-types d = -0.0139 (8000) and -0.0281 (16000).

### 5d. Unit checks

```
uv run tests_toy.py
```

### 5e. Independent re-derivation check (about 3 minutes)

```
python results/rederive_check.py
```

## 6. Seeds

The following seeds are fixed in the code:

- Article split: seed 0.
- Tokenizer replicate resamples: seeds 1, 2, 3.
- Bootstrap: seeds 100 plus index, 201, 202, 300 plus order.

## 7. Outputs to check

### Top-level output files (written by method.py)

- `full_method_out.json` -- one example per frequency-tail word type, all 129,438 types (about 84 MB). Schema shape: exp_gen_sol_out.
- `mini_method_out.json` -- 3 examples (exp_gen_sol_out).
- `preview_method_out.json` -- 10 examples (exp_gen_sol_out).
- `method_out.json` -- aggregate metrics (also copied in results/).

Aggregate metrics are in the top-level metadata under aggregate_results, with keys such as predict_bpe8000_o5, predict_uni16000_o3, predict_nosubword_o5, metadata_pieces_bpe8000, metadata_tail_count, metadata_test_count, and metadata_length_chars. The headline numbers are d = -0.0139 with 95% CI [-0.0162, -0.0116] at vocabulary size 8000 and d = -0.0281 with 95% CI [-0.0303, -0.0259] at 16000, both at order 5 over all 129,438 types.

### results/per_type_scores.csv

Raw per-type log-probabilities, piece counts, and word counts (about 25 MB).

### results/rederive_check.py and results/rederive_check_out.json

rederive_check.py reads results/per_type_scores.csv and results/method_out.json. It reproduces both d values to six decimal places using 200 bootstrap resamples and gives a placebo d near zero with a confidence interval that includes zero at both vocabulary sizes.

### Logs

Run logs are in logs/.

## 8. Pre-registration and documentation

The pre-registration is in PREREG.md. The README.md explains the results and notes all deviations from the plan. The pre-registration was not version-committed because the workspace is not a git repository; its file timestamp records when it was written.
