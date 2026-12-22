# Reproducing the results

## 1. Getting the artifact
The workspace is one folder of a public GitHub repository. Clone the repository, then `cd` into this folder.

## 2. Environment
- Ubuntu, Python 3.12.14, with `uv` installed.
- Libraries used for the reported run (versions as resolved by `uv run`): numpy 2.2.6, pandas 2.3.3, scipy 1.16.3, tokenizers 0.23.1, huggingface_hub 1.1.4, pyarrow 25.0.0. These are pinned in `pyproject.toml`.
- No virtual environment was kept; `uv run` created an ephemeral one.
- Note: the plan named tokenizers 0.21.1; the run used 0.23.1.

## 3. Data and credentials
- Dataset: `Salesforce/wikitext`, config `wikitext-103-raw-v1`, pinned revision `b08601e04326c79dfdd32d625aee71d232d685c3`, downloaded automatically from the Hugging Face Hub by `method.py`. No API keys or environment variables are needed.
- No uploaded or private inputs are used.

## 4. Commands run, in order
1. Smoke test (optional): `uv run method.py --smoke` (writes to scratch/smoke, not kept).
2. Full run: `uv run method.py` (dependencies pinned in the script header; about 27 minutes on 2 vCPUs).
- Seeds: article split `random.Random(0)`; bootstrap `numpy` seed 0; placebo permutation seed 12345.
- Hardware: CPU only (2 vCPUs, 16 GB RAM). Runtime about 27 minutes.

## 5. Outputs
- `results/method_out.json`, `full_method_out.json` (same content), `mini_method_out.json` and `preview_method_out.json` (subsets of the same content). Headline: order-5, 16k vocabulary, d = -0.0226 with 95% CI [-0.0247, -0.0203].
- `results/dev_curves.csv`: validation bits per character for each discount.
- `results/report.md`: verdict, calibration, tables, caveats. The calibration failed the 0.002 tolerance against the prior run, so the extended-grid numbers are not comparable to it.
- `results/split_indices.json`: article indices.
- `results/run.log`: console log.
