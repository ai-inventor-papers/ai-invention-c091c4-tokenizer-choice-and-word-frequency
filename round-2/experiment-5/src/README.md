# Sub-word tokenizer choice and character-level prediction of held-out word frequency

This experiment tests whether the choice of sub-word tokenizer (byte-pair encoding versus unigram language model) changes how well a character-level interpolated Kneser-Ney model predicts held-out word frequency, on WikiText-103 English text.

## Dependencies

- Python 3.12
- tokenizers 0.21.1
- numpy
- scipy
- pandas
- datasets (< 4)

## Run commands

From the workspace directory, with `OMP_NUM_THREADS=1` for stable timing:

```bash
uv venv scratch/venv --python 3.12
uv pip install --python scratch/venv/bin/python "tokenizers==0.21.1" numpy scipy pandas "datasets<4"

scratch/venv/bin/python method.py smoke
scratch/venv/bin/python method.py draws
scratch/venv/bin/python method.py draw 0
scratch/venv/bin/python method.py draw 1
scratch/venv/bin/python method.py draw 2
scratch/venv/bin/python method.py pilot
scratch/venv/bin/python method.py placebo
scratch/venv/bin/python method.py aggregate
scratch/venv/bin/python audit_rederive.py
```

Runtime on a 2-vCPU machine is about 10 minutes per draw at 2,000 bootstrap resamples when the machine is not overloaded.

## Restoring removed files

**scratch/** (virtualenv, score arrays): Create the virtualenv and install the pinned packages as shown above, then regenerate the draws (the draws stage reloads the articles from the dataset each time):

```bash
scratch/venv/bin/python method.py draws
scratch/venv/bin/python method.py draw 0
scratch/venv/bin/python method.py draw 1
scratch/venv/bin/python method.py draw 2
```

These commands write the `scratch/*.npz` files needed by the placebo stage.

**__pycache__/**: Regenerate with:

```bash
python3 -m py_compile method.py audit_rederive.py
```

## File layout

- `preregistration.md` -- pre-registration, hash recorded in run_log.txt
- `method.py` -- all stages (data, draws, tokenizers, KN model, metrics, bootstrap, pilots, placebo, aggregate)
- `audit_rederive.py` -- independent re-derivation of draw 0 16k result
- `run_log.txt` -- timestamped log including pre-registration hash, dataset revision, and bootstrap-count change and reversal
- `results/draws.json` -- article ids and sizes per draw
- `results/draw{k}_V{V}.json` -- per-draw metrics, discount selection, validation cross-entropy grid, sanity checks, reproduction check, wide-grid sensitivity
- `results/draw{k}_V{V}_pertype.csv` -- per word type: tail count, word length, and for each tokenizer piece count, string length, order-3 and order-5 total and per-symbol scores (6 files, each about 16 MB)
- `results/summary.csv` -- rows: draw x vocabulary x order x metric, with d, interval, and replication flag for 16k order-5 total
- `results/aggregate.json` -- mean, SD, count replicating
- `results/pilot.json` -- pilot results at 1 MB and 5 MB streams
- `results/placebo.json` -- placebo (permuted tail counts)
- `results/audit_rederive.json` -- audit output
- `results/smoke.json` -- sanity check results
