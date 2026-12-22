# Reproducing the tokenizer-pieces vs word-frequency results

This folder is one artifact of a public repository. Clone the repository, then `cd` into this folder. Every path below is relative to this folder.

## 1. Environment

- Python 3.12 (the run used CPython 3.12.14).
- No GPU. The run used a Linux x86-64 virtual machine shared with other jobs (112 logical cores visible, heavily loaded); the bootstrap and tokenizer training ran on about two cores. Peak memory was not measured.
- Install `uv` (https://docs.astral.sh/uv/), then:

```bash
uv venv .venv --python 3.12
python3.12 -c "import tomllib;print('\n'.join(tomllib.load(open('pyproject.toml','rb'))['project']['dependencies']))" > requirements.txt
uv pip install -p .venv/bin/python -r requirements.txt
```

The exact pinned versions are in `pyproject.toml` and `requirements.txt`. The key ones are `tokenizers==0.21.4` (1.0.0 has no `trainers` module, which the code needs), `datasets==3.6.0`, `huggingface-hub==0.36.2`, `numpy==2.5.5`, `pandas==3.1.2`, `scipy==1.18.1`.

## 2. Data

- Dataset: `Salesforce/wikitext`, config `wikitext-103-raw-v1`, revision `b08601e04326c79dfdd32d625aee71d232d685c3`. It is downloaded automatically by `datasets` on first run and cached in the usual HuggingFace cache.
- Internet access to the HuggingFace hub is needed on first run. No API keys or environment variables are required.
- No user-uploaded files are used. Nothing private is published with this artifact.

## 3. Commands, in order

```bash
# Quick check: 200k training words, 20k validation words, 200 resamples (about 15 s).
.venv/bin/python method.py --quick

# Full run: self-check, 20M-word training windows for seeds 0, 1, 2 (four tokenizers each),
# word table, statistics, 2000-resample bootstrap on seed 0. About 6 minutes on the run's VM.
.venv/bin/python method.py > logs/run.log 2>&1

# Independent re-derivation of headline numbers from results/word_table.csv, with a shuffled-outcome placebo.
# Uses 200 resamples. About 5 minutes.
.venv/bin/python audit_rederive.py > logs/audit.log 2>&1

```

`method.py` takes a `--boot N` option (default 2000) and `--no-repeats`. Seeds are fixed: bootstrap seed 0, placebo seed 7, audit bootstrap seed 1. The tokenizer training itself is deterministic.

## 4. Outputs and where they appear

- `results/method_out.json`: all statistics, intervals, bin slopes, robustness values (count at least 2), median strata, repeats. The headline numbers are in `primary_point`, `primary_bootstrap.intervals`, and `primary_rho_difference_vs_0.02_threshold`.
- `full_method_out.json` (workspace root): exp_gen_sol_out layout. `datasets` holds one dataset with one example per word type (16,432 examples); `input` is the word, `output` its held-out count, `predict_*` the piece count per tokenizer and the length-only baseline, `metadata_*` the per-word fields. All statistics are under top-level `metadata.statistics`.
- `mini_method_out.json`: the same metadata with the first 3 examples. `preview_method_out.json`: mini with strings longer than 200 characters truncated.
- `results/word_table.csv`: one row per word type (16,432), with held-out counts and piece counts under each tokenizer. This is the input for the planned n-gram merge.
- `results/report.md`: the summary table, the outcome, and limits. These are the numbers reported in the paper.
- `results/audit_rederive.json`: the independent re-derivation and placebo results.
- `results/selftest.json`: partial-correlation checks run before the study.
- `artifacts/tok_{bpe,uni}_{8000,16000}.json`: the four trained tokenizers.

Expected headline values (full run, seed 0): R² of ln(count) on piece count is 0.250 (BPE 8k), 0.133 (unigram 8k), 0.181 (BPE 16k), 0.088 (unigram 16k); the length-only baseline R² is 0.042. The BPE-minus-unigram Spearman rho difference is −0.121 at 8k (95% interval −0.133 to −0.110) and −0.166 at 16k (−0.179 to −0.154).

## 5. Limits

- The training text is the first 20M words of the train split (seed 0), with windows 1 and 2 used only for repeats.
- Unknown pieces are counted as one piece.
- The repeat count is small (three training windows), so the variation across tokenizer training is estimated from three replicates.
- Word types are lowercase alphabetic only (length 1 to 30); numerals, hyphenated forms and accented letters are excluded.
