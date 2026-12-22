# Reproducing the experiment

These steps reproduce every result file from a clean clone on Ubuntu.
All paths below are relative to this workspace folder.
A reader starts by cloning the repository and changing into this folder.

## 1. Getting the artifact

```bash
git clone <repository-url>
cd <repository>/path/to/this/folder
```

## 2. Python environment

Create a virtual environment with Python 3.12 and install the pinned
dependencies listed in requirements.txt (the same 39 packages recorded in pyproject.toml); the ones
that matter most for numerical results are tokenizers 0.21.1,
numpy 2.5.5, scipy 1.18.1, datasets 3.6.0, and matplotlib 3.11.2.
These pins match the virtual environment that produced the original
results.

```bash
uv venv scratch/venv --python 3.12
uv pip install --python scratch/venv/bin/python -r requirements.txt
```

No environment variables are needed. No API keys are required.
Set `OMP_NUM_THREADS=1` before running any command below for stable
timing across machines.

```bash
export OMP_NUM_THREADS=1
```

## 3. Data

The experiment uses the WikiText-103 raw corpus from the Hugging Face
Hub. It is downloaded automatically on first use. The dataset
identifier is `Salesforce/wikitext`, configuration
`wikitext-103-raw-v1`, pinned to revision
`b08601e04326c79dfdd32d625aee71d232d685c3`. Internet access is needed
for the download; no API key is required. No private user uploads were
used (the upload folder was empty during the original run).

## 4. Commands

Run every command from the workspace root, in this order.

**4.1 Smoke test** (about 1 minute)

```bash
scratch/venv/bin/python method.py smoke
```

Writes `results/smoke.json`.

**4.2 Draw article samples** (about 1 minute)

```bash
scratch/venv/bin/python method.py draws
```

Writes `results/draws.json` (reloads the articles from the dataset; no cache file is written).

**4.3 Fit models for each draw** (about 5 to 10 minutes per command on
an unloaded 2-vCPU machine, longer on a loaded one)

```bash
scratch/venv/bin/python method.py draw 0
scratch/venv/bin/python method.py draw 1
scratch/venv/bin/python method.py draw 2
```

Each command writes two result files per vocabulary size: a per-type
CSV and a JSON file under `results/`.

**4.4 Pilot** (about 10 minutes)

```bash
scratch/venv/bin/python method.py pilot
```

Writes `results/pilot.json`.

**4.5 Placebo**

```bash
scratch/venv/bin/python method.py placebo
```

Writes `results/placebo.json`.

**4.6 Aggregate**

```bash
scratch/venv/bin/python method.py aggregate
```

Writes `results/summary.csv` and `results/aggregate.json`.

**4.7 Audit**

```bash
scratch/venv/bin/python audit_rederive.py
scratch/venv/bin/python audit_all.py
```

Writes `results/audit_rederive.json` and `results/audit_all.json`.

**4.8 Final outputs and figure**

```bash
scratch/venv/bin/python make_outputs.py
```

Writes `method_out.json`, `full_method_out.json`,
`mini_method_out.json`, `preview_method_out.json`, and
`card/figure.png`.

## 5. Random seeds and hardware

Article draws use `random.Random(k)` for k = 0, 1, 2. The bootstrap
uses `numpy.random.default_rng(20260101)`. The original run used a
shared Linux guest with 2 vCPUs and 16 GB memory, no GPU. Peak
resident memory was about 1.8 GB per model fit.

## 6. Expected outputs

The main metric is the order-5 total-score gap (BPE minus unigram
Spearman correlation with held-out word frequency). Per-draw and
per-vocabulary results appear in `results/draw{k}_V{V}.json` under
the field `metrics.o5_total`. Aggregated results appear in
`results/aggregate.json` and `results/summary.csv`. The pilot
result is in `results/pilot.json` and the placebo result in
`results/placebo.json`.

The audit scripts re-derive every score from raw per-type CSVs. The
maximum gap between re-derived and stored values is 7e-10, recorded
in `results/audit_rederive.json` and `results/audit_all.json`.

The file `report.md` references these outputs.

## 7. Pre-registration

The file `preregistration.md` records the analysis plan. Its SHA-256
hash is
`f0231fb044605eb0ecf3f57dbe20c5a8949f7432438d13d2f30e86a24d50d47d`,
logged in `run_log.txt` before the first draw was run.

## 8. Intermediate files

Files under `scratch/` are regenerable by re-running the draws and
draw stages above. They are not part of the repository.
