# gen_demo_art_experiment_4 — report_results

> Phase: `gen_paper_repo` · `gen_demo_art`
> Run: `gen_paper_repo_9e6d283d6882` — Subword tokenizer choice changes character n-gram frequency prediction
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_demo_art_experiment_4` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-22 10:24:24 UTC

````
<conversion_philosophy>
**MINIMAL CHANGES — PRESERVE THE ORIGINAL CODE**

The goal is to make the artifact's code READABLE, UNDERSTANDABLE, and RUNNABLE in a short time
to someone reviewing the research, with the option to easily scale parameters back to original
values for a full run (which can take much longer). Think of this as annotating and reformatting,
not refactoring.

**DO:**
- Split the original script into logical notebook cells (imports, setup, processing, results)
- Open with a markdown cell that explains the setup: the question this artifact answers, the
  data and model it runs on, and what the reader will see when it runs
- Add markdown cells BETWEEN code cells explaining what each section does and why
- Add inline comments where the logic is non-obvious
- Add a visualization/summary cell at the end showing key outputs, plotted from the real numbers
  the code computes
- Close with a markdown cell that interprets the results: what the printed numbers and plots
  show, and what they mean for the claim the artifact tests
- Fix hardcoded file paths to use the GitHub data loading pattern

**DO NOT:**
- Rewrite functions or change algorithms
- Rename variables or restructure logic
- Add error handling, type hints, or "improvements" that weren't in the original
- Simplify or "clean up" the original code
- Remove any original comments or logic
- Change the computational approach

The reader should recognize the original script when looking at the notebook — it's the
same code, just split into cells with explanatory markdown between sections.
</conversion_philosophy>

<system_reminder>
Do not ask follow up questions and do not ask the user anything. Execute all steps independently.
Working solo means no asking the user, not doing everything inline: delegate experiments, file writes, and mechanical Bash to available subagents (`qwen-impl`) when available.
You must follow the todo list provided in each prompt exactly as written.
No placeholders, stubs, or incomplete code — all code must be complete and functional.
</system_reminder>

<process_isolation>
CRITICAL: Multiple pipeline runs may execute simultaneously on this machine. `ps aux | grep method.py` matches ALL runs, not just yours.
- NEVER kill processes by name (`killall`, `pkill -f`, `ps aux | grep ... | xargs kill`). This kills OTHER runs' processes.
- NEVER monitor processes by name (`ps aux | grep method.py`). You will see other runs' processes and get confused.
- ALWAYS use PID-based process management:
  Run: `uv run method.py & PID=$!` or `timeout <seconds> uv run method.py & PID=$!`
  Check: `kill -0 $PID 2>/dev/null && echo "Running" || echo "Ended"`
  Stop: `kill $PID`
  Wait: `wait $PID; echo "Exit code: $?"`
  Monitor: `tail -f logs/run.log & TAIL_PID=$!` then `kill $TAIL_PID` when done
</process_isolation>

<flex_environment>
You run in your own macOS account in one long-lived macOS virtual machine on Apple silicon, which other agents share at the same time. The Apple GPU is reached through `mps` in torch and through MLX. CUDA does not exist here, there is no Docker and no Linux binary runs. Run your GPU processes one at a time. Keep temporary files under $TMPDIR. Your own processes reach each other on any local port (port 0 picks a free one; the $AII_PORT_COUNT ports from $AII_PORT_BASE are given to no other agent); other agents' ports are closed to you.
Your pod type is `cpu_basic`: 2 vCPUs intended (the guest's 12 are shared with the other agents, not reserved for you); 16 GB of memory in total, and going over the total stops your job alone; a 40 GB disk quota. You have no GPU: plan CPU-only work.
Start every script that uses torch with the device line: `DEVICE = torch.device("mps" if torch.backends.mps.is_available() else "cpu")`. Read the `aii-use-hardware` skill before planning compute.
Instead of each CUDA habit: vLLM -> mlx-lm or llama-server; FP8 -> bf16 or MLX 8-bit; bitsandbytes -> MLX 4-bit or 8-bit; Triton kernels -> torch ops or an MLX Metal kernel; float64 on the GPU -> the CPU; torch.cuda.* -> torch.mps; .cuda() -> .to(DEVICE); "cuda" if torch.cuda.is_available() else "cpu" -> DEVICE (that test silently picks the CPU); flash-attn -> sdpa; several GPUs -> one device; torch.compile -> eager mode.
Known slow spots: LSTMs, small MLPs, ops that fall back to the CPU (warned in the log), the first MPS call's warm-up, and model downloads over a home link; every step fetches its inputs again.
What executor steps get: `cpu_basic`: Flex pod type: 2 vCPUs (shared), 16 GB of memory in total, no GPU, a 40 GB disk; `cpu_plus`: Flex pod type: 4 vCPUs (shared), 32 GB of memory in total, no GPU, a 40 GB disk; `gpu_basic`: Flex pod type: 7 vCPUs (shared), 29 GB of memory in total, of which up to 16 GB may be GPU memory (Apple unified memory: GPU memory is not extra), the Apple GPU, a 40 GB disk; `gpu_plus`: Flex pod type: 8 vCPUs (shared), 60 GB of memory in total, of which up to 32 GB may be GPU memory (Apple unified memory: GPU memory is not extra), the Apple GPU, a 60 GB disk. Text agents get `text`; an executor step gets the pod type its plan's `runpod_compute_profile` names, capped by the run's compute tier.
One step's inputs (the run's files plus its sessions) stay under 20 GB: keep large models and datasets out of the run's files.
`python` is a read-only venv with a pod's packages but no torch and no MLX: for those and any other package make your own `uv venv`, then `uv pip install torch` (it takes the guest's MPS build: pass no index URL) or `uv pip install mlx`; never upgrade torch.
</flex_environment>

<workspace>
Your workspace: `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_dVAxSmqyCY7y`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_dVAxSmqyCY7y/`:
GOOD: `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_dVAxSmqyCY7y/file.py`, `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_dVAxSmqyCY7y/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_dVAxSmqyCY7y/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.
</workspace>
<disposable_outputs>
A SHARED CACHE ALREADY EXISTS FOR THIS RUN: `/work/work/run_FILo7TdY4m0F/.shared_cache`
`HF_HOME`, `HF_HUB_CACHE`, `TRANSFORMERS_CACHE`, `HF_DATASETS_CACHE`,
`TORCH_HOME`, `PIP_CACHE_DIR` and `UV_CACHE_DIR` are ALREADY set to point
there. Every step and every iteration of this run shares it, so a model or
dataset an earlier experiment downloaded is already on disk for you.

DO NOT override those variables. In particular do NOT write the common
pattern `os.environ["HF_HOME"] = <workspace>/hf_cache` — `HF_HOME` and
`TRANSFORMERS_CACHE` are read differently by `huggingface_hub` (one has
`/hub` appended, the other does not), so pointing both at one directory
stores every weight TWICE. That mistake cost one run 25 GB of identical
blobs. If you must set them, use the values above verbatim.

YOUR WORKING DIRECTORY IS A DELIVERABLE. When this module ends it must read
like a GitHub repository someone else can fork, resume and run — and the bulk
it holds must be either worth keeping or restorable. This run shares a storage
volume with the database; a run that fills it stops every other run on the box.

So before you finish, produce TWO files:

1. `.aii/manifest.yaml` — one entry per heavy path, each with EXACTLY ONE decision.
   The `.aii/` directory ALREADY EXISTS in your cwd: write the file into
   it. Do not create, replace or `touch` `.aii` itself — a plain file by
   that name makes the manifest unwritable for the rest of the module.

```yaml
entries:
  - path: results/
    keep: six GPU-hours of sweep output, not reproducible inside this run
  - path: hf_cache/
    delete: redownloadable
    source: "huggingface-cli download meta-llama/Llama-3-8B"
  - path: checkpoints/
    delete: regenerable
    source: "uv run train.py --epochs 3 --seed 0"
```

   - `keep:` takes a ONE-LINE reason. Use it for the expensive and the
     irreproducible: trained weights, long-running results, datasets you
     collected yourself.
   - `delete:` takes `redownloadable` (and a `source:` naming the repo id, URL
     or command) or `regenerable` (and a `source:` that is the command which
     rebuilds it). These are deleted AFTER the round ends, never mid-step.
   - Every path is RELATIVE TO YOUR CWD and must resolve INSIDE it. Absolute
     paths, `..`, and anything resolving outside are rejected.
   - Globs and whole directories are fine. A whole `hf_cache/` is ONE entry —
     do not list files individually.

2. `README.md` — written as if your cwd were a GitHub repository: what you
   did, the layout with a line per important file/directory, how to run it,
   and a **"Restoring removed files"** section giving the install/download
   command for EVERY `delete` entry. An `install.sh` or `restore.sh` beside it
   is welcome.

A CHECKER RUNS WHEN YOU SUBMIT. If anything heavy has no decision it fails
your submission and hands you the uncovered list, grouped by directory with
sizes, and you fix the manifest and submit again.

WHAT NEEDS NO DECISION — do not write entries for these:
- text and code files, at ANY size (source, JSON, CSV, YAML, logs, markdown);
- anything under the auto-keep floor (10 MB), whatever it holds.
Only large binaries and cache directories (`hf_cache/`, `.venv/`,
`node_modules/`, `checkpoints/`, `wandb/`, `__pycache__/`, …) need one.

NEVER mark your results, figures, papers, code, logs or anything a later step
reads as `delete`. If a later step needs it, it is a `keep`.

WHAT A `keep` BUYS YOU. Anything you do not mark `delete` stays exactly where
you wrote it, on this run's storage volume, at the path it already has — it is
not moved, renamed or copied. A later round reads it there, by that absolute
workspace path, so a checkpoint you keep is a checkpoint the next round can
load instead of retraining. It is also the ONLY copy: the publish step pushes
your cwd to GitHub but skips every file of 100 MB or
more, so trained weights and large binary artifacts never leave the volume.
Name each kept artifact in your results and your `README.md` by its path
RELATIVE to your cwd, and say it stays on the run's volume rather than in the
published repository. Never write an absolute server path into a file that is
published: a reader's machine has none of them.
</disposable_outputs>

WRITING RULE. You never write reader-facing prose yourself. Every piece of text a reader will see (summaries, abstracts, titles, descriptions, captions, report and README text, and any change to such text) is written by the `writer` subagent: start it with the Agent tool (subagent_type "writer"), give it the facts, the numbers, the audience and the file or field the text is for, and use the text it returns verbatim. To change text, brief the writer with the old text and the change, never edit the wording yourself. Code, data, JSON structure, file names and identifiers are yours, not the writer's.

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<task>
Convert this artifact's Python script into a demo notebook with MINIMAL changes to the original code.
Split into cells, add markdown explanations between sections, add a visualization cell at the end.
Output: mini_demo_data.json + code_demo.ipynb (notebook that loads data from GitHub URL)
</task>

<artifact_info>
id: art_dVAxSmqyCY7y
type: experiment
title: Tokenizer choice and word-frequency ranking with tuned smoothing
summary: >-
  This artifact re-runs a tokenizer comparison on WikiText-103 English text. Two subword tokenizers (byte-pair encoding, BPE,
  and unigram) are trained at vocabulary sizes 8,000 and 16,000. Each segmentation feeds a character-level interpolated Kneser-Ney
  model of orders 1, 3 and 5. The discount parameter is chosen on the official validation split only, over 0.30 to 0.995.
  For about 128,700 word types from a held-out article sample, the script measures the Spearman correlation between each word's
  model log-probability and its log count, and reports the BPE minus unigram difference d with paired bootstrap intervals
  over word types. Results: at 16k and order 5, d = -0.0226 (95% CI -0.0247 to -0.0203) with interior discounts 0.90 (BPE)
  and 0.85 (unigram); at 8k, d = -0.0073. A permuted-label placebo gives d near zero (-0.0016), and the test split gives +0.0223
  at 16k, so the sign is not stable across article samples. The calibration against the prior fixed-grid run failed the 0.002
  tolerance, so the extended-grid numbers are reported as not comparable to it. Outputs are in results/.
workspace_path: >-
  /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_4
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json
- reproducibility.md
out_demo_files:
- path: method.py
  description: Research methodology implementation
</artifact_info>

<github_repo>
Repo URL: https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency
Raw data URL: https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-2/experiment-4/demo/mini_demo_data.json

URLs won't work yet — files pushed to GitHub AFTER notebook creation.
Use local fallback pattern so notebook works locally (now) and in Colab (after deployment).
</github_repo>

<data_file_sizes>
Data files come in three sizes:
- preview_*_out.json — READ THIS to inspect the data structure
- mini_*_out.json (~3 examples) — use for prototyping/testing
- full_*_out.json (complete) — use for the final production run. NEVER open it directly (too large to read into context). Instead, extract values programmatically with shell commands (e.g. grep) or a Python script (use aii-long-running-tasks skill for scripts).
</data_file_sizes>

<install_dependencies_pattern>
Follow the aii-colab skill exactly. It has the install cell pattern, pre-installed package list, numpy 2.0 compat shims, and all Colab-specific rules.
</install_dependencies_pattern>

<data_loading_pattern>
`mini_demo_data.json` = curated subset for the demo.
Use this pattern for Colab compatibility (GitHub URL with local fallback):
```python
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-2/experiment-4/demo/mini_demo_data.json"
import http.client
import json
import urllib.request
from pathlib import Path

def load_data():
    try:
        with urllib.request.urlopen(GITHUB_DATA_URL, timeout=15) as response:
            return json.loads(response.read().decode())
    # Network errors, timeouts, a placeholder URL, bad JSON, a cut-off response.
    except (OSError, ValueError, http.client.HTTPException) as e:
        print("GitHub data unavailable, using local mini_demo_data.json:", e)
    local = Path("mini_demo_data.json")
    if local.exists(): return json.loads(local.read_text())
    raise FileNotFoundError("Could not load mini_demo_data.json")
```
</data_loading_pattern>

<figure_style>
Every plot in every notebook of this run shares one style. Paste this block, verbatim, at the end
of the imports cell:
```python
import matplotlib.pyplot as plt

# One colour per role, the same in every notebook of this run and in the paper's figures.
COLOURS = {
    "method": "#0173B2",  # the paper's own method, model or condition
    "baseline": "#949494",  # the main baseline, control or reference
    "other_1": "#DE8F05",  # the first further comparator
    "other_2": "#029E73",  # the second
    "other_3": "#CC78BC",  # the third
    "other_4": "#CA9161",  # the fourth
    "other_5": "#56B4E9",  # the fifth
}
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["CMU Serif", "Computer Modern Roman", "DejaVu Serif"],
    "mathtext.fontset": "cm",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.color": "#CCCCCC",
    "grid.alpha": 0.6,
    "axes.axisbelow": True,
    "axes.prop_cycle": plt.cycler(color=list(COLOURS.values())),
    "image.cmap": "cividis",
    "legend.frameon": False,
    "figure.constrained_layout.use": True,
    "figure.dpi": 120,
})
```
Colour each series by its ROLE from `COLOURS` (the proposed method `COLOURS["method"]`, the main
baseline `COLOURS["baseline"]`, further comparators `other_1`, `other_2`, ... in order). Use the
default colormap (cividis) for magnitudes and "RdBu_r" for signed values. Set no colours, fonts,
sizes or style sheets of your own.
</figure_style>

<notebook_structure>
--- Setup ---
Cell 1 (markdown): Title, description, what this artifact does.
Cell 2 (code): Install dependencies — follow the aii-colab skill's install cell pattern exactly. Fill in all packages imported by the artifact's code.
Cell 3 (code): Imports — copy original import block as-is, plus any additional imports needed for the notebook (e.g. matplotlib for visualization), then the <figure_style> block.
Cell 4 (code): Data loading helper — use the <data_loading_pattern> above.
Cell 5 (code): `data = load_data()`

--- Config ---
Config cell (code): Define ALL tunable parameters (iterations, epochs, n_samples, hidden_size, etc.) as variables at the top of this cell. Start with the ABSOLUTE MINIMUM values — the smallest that produce any output at all (e.g. 1 iteration, 2 samples, smallest array size). These get gradually increased during testing — see TODOs.

--- Processing ---
Remaining cells: One code cell per logical section of the original script. Add a markdown cell BEFORE each code cell. Copy code as closely as possible, with these changes:
  1. Replace file paths to use the loaded `data` variable.
  2. Use the config variables from the config cell (NOT hardcoded values).
  3. Minimal fixes are allowed if something doesn't work in notebook context (e.g. adjusting paths, removing CLI args, fixing imports), but keep changes to the absolute minimum.

--- Results ---
Visualization cell (code): Print key results in a readable table, plot numeric data with matplotlib if appropriate, in the <figure_style> style.
</notebook_structure>

<priority>
WORKING > OPTIMIZED. A small-scale demo that runs correctly is the goal. Once the notebook passes with minimum config values, scale up only if time permits — do NOT spend multiple retries chasing larger parameters. If a working version exists, finish and move on.
</priority>

<max_notebook_total_runtime>600s (10 min)</max_notebook_total_runtime>

<test_environment>
To test-run the notebook in a clean environment (simulating Colab), use the disposable venv at `/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_dVAxSmqyCY7y-dadfb7422568`. It is on this machine's local disk, outside your workspace, which is on a slow network volume: never create a venv inside your workspace.
```bash
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_dVAxSmqyCY7y-dadfb7422568
UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv pip install -q --python /work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_dVAxSmqyCY7y-dadfb7422568/bin/python jupyter ipykernel
/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_dVAxSmqyCY7y-dadfb7422568/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
```
The timeout is set to <max_notebook_total_runtime>. The entire notebook must finish within this time.
`UV_VENV_CLEAR=1` recreates the venv empty at the start of every test, so each test starts clean. Do NOT delete it yourself: the pipeline removes it after you finish. If you run a test in the background, wait for its result before starting the next test.

What happens: the venv starts with only pip, jupyter and ipykernel. When the notebook's install cell runs, `google.colab` is NOT in sys.modules, so ALL packages get installed — non-Colab packages unconditionally, and Colab packages (numpy, pandas, etc.) at Colab's exact versions via the guard block. The result mirrors Colab's environment as closely as possible. If a cell fails, fix the notebook and re-run.
</test_environment>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.


<todos>
TODO 1. Read and STRICTLY follow these skills: aii-colab, aii-long-running-tasks.
TODO 2. Read demo file and relevant preview_* files (preview only). Understand script structure: imports, setup, processing, output. Identify ALL tunable parameters (iterations, epochs, n_samples, hidden_size, batch_size, etc.) — these go in the config cell.
TODO 3. Create `mini_demo_data.json`: curated subset from at most ONE dataset (no more than 100 diverse examples). CRITICAL: do NOT read/grep full output file — may crash. Use `head -c 5000` or stream first entries with Python to pick examples.
TODO 4. Create `code_demo.ipynb` via NotebookEdit following <notebook_structure>. Set ALL config parameters to ABSOLUTE MINIMUM values — the smallest that produce any output (e.g. 1 iteration, 2 samples, smallest array sizes). Test-run using <test_environment>. Fix all errors until it passes.
TODO 5. GRADUALLY SCALE (but don't overdo it): increase config params step by step (e.g. ~2x each round). After each increase: test-run, record runtime, fix errors. STOP SCALING as soon as results look meaningful — a working small-scale demo beats a failed large-scale one. If full original params fit within <max_notebook_total_runtime> (10% margin), use them. Otherwise keep whatever works and comment out the true original values. Do NOT spend more than 2-3 scaling rounds.
TODO 6. Verify: (1) code_demo.ipynb contains GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-2/experiment-4/demo/mini_demo_data.json" exactly, (2) mini_demo_data.json exists, (3) uses GitHub URL pattern not just open('mini_demo_data.json').
</todos>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{"$defs":{"DemoExpectedFiles":{"description":"Expected output files from code demo notebook generation.","properties":{"notebook":{"default":"","description":"Path to the generated demo notebook. Example: 'code_demo.ipynb'","title":"Notebook","type":"string"},"mini_data_file":{"default":"","description":"Path to the mini demo data JSON (curated subset). Example: 'mini_demo_data.json'","title":"Mini Data File","type":"string"}},"title":"DemoExpectedFiles","type":"object"}},"description":"Dataset/experiment/evaluation \u2192 Jupyter notebook demo.\n\nTitle and summary come from the parent artifact (gen_art step),\nnot from the demo agent. The agent only outputs expected files.","properties":{"out_expected_files":{"$ref":"#/$defs/DemoExpectedFiles","description":"All output files you created. Must include the demo notebook."}},"required":[],"title":"CodeDemo","type":"object"}
```

IMPORTANT: this task is NOT complete until `./.terminal_claude_agent_struct_out.json` exists and contains JSON matching the schema above.

Does the choice of tokenizer (BPE vs. unigram) measurably change how well a small character-level n-gram baseline predicts English word frequencies? A small, CPU-only study on public text.
````

### [2] SKILL-INPUT — aii-colab · 2026-12-22 10:24:26 UTC

The agent loaded the **aii-colab** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-colab
description: "Pins Google Colab's runtime for generated Jupyter notebooks — Python 3.12, the exact pre-installed versions of numpy, pandas, scikit-learn, scipy, torch, transformers and more, and the install cell guarded on google.colab that installs those versions locally but never on Colab, where reinstalling them corrupts already-loaded C extensions. ALWAYS read before writing, editing or testing any .ipynb meant to run on Colab. Triggers: Colab, notebook, ipynb, google.colab, /content, numpy.dtype size changed, ABI mismatch, np.alltrue removed in NumPy 2.0, pip install inside a notebook, nbconvert execute, Colab RAM tiers and session timeouts. NOT for plain Python scripts and repo code (aii-python), for measuring or budgeting local hardware (aii-use-hardware), or for renting cloud GPUs (amg-meta-compute)."
metadata:
  is_adrian_approved: true
  category: data-and-compute
---

## Colab Runtime (as of 2026-02)

- **Python**: 3.12.12
- **OS**: Linux 6.6.105+ x86_64, glibc 2.35

## Critical Rule: Do NOT pip install pre-installed packages ON COLAB

Colab's core scientific packages have **compiled C extensions** linked against each other at specific ABI versions. Installing ANY different version (even a minor bump) partially overwrites files while the loaded `.so` extensions stay in memory, causing:

- `ValueError: numpy.dtype size changed` (numpy 1.x vs 2.x ABI)
- `ImportError: cannot import name '_center'` (numpy 2.0 vs 2.2 ABI)
- Silent corruption of scipy/sklearn/pandas internals

**On Colab: do NOT install these packages. Use Colab's versions.**
**Locally: MUST install these packages at Colab's exact versions** to match the Colab environment.

## Pre-installed Core Packages

These are pre-installed on Colab. On Colab: skip them. Locally: install at these exact versions.

```
numpy==2.0.2
pandas==2.2.2
scikit-learn==1.6.1
scipy==1.16.3
matplotlib==3.10.0
seaborn==0.13.2
torch==2.9.0+cpu
tensorflow==2.19.0
xgboost==3.1.3
lightgbm==4.6.0
networkx==3.6.1
Pillow==11.3.0
opencv-python==4.13.0.92
sympy==1.14.0
statsmodels==0.14.6
bokeh==3.7.3
plotly==5.24.1
nltk==3.9.1
spacy==3.8.11
transformers==5.0.0
datasets==4.0.0
tokenizers==0.22.2
huggingface_hub==1.4.0
openai==2.17.0
requests==2.32.4
beautifulsoup4==4.13.5
lxml==6.0.2
pydantic==2.12.3
tqdm==4.67.3
rich==13.9.4
tabulate==0.9.0
PyYAML==6.0.3
jsonschema==4.26.0
h5py==3.15.1
Cython==3.0.12
numba==0.60.0
dask==2025.12.0
polars==1.31.0
pyarrow==18.1.0
```

## Install Cell Pattern

The install cell must work on BOTH Colab and local Jupyter. Use this conditional pattern:

```python
import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])

# Packages NOT pre-installed on Colab (always install everywhere)
_pip('some-rare-pkg==1.2.3')

# Core packages (pre-installed on Colab, install locally to match Colab env)
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'pandas==2.2.2', 'scikit-learn==1.6.1', 'scipy==1.16.3', 'matplotlib==3.10.0')
```

**How this works:**
- On **Colab**: `google.colab` is in `sys.modules` → skips core packages (uses Colab's pre-installed ones) → only installs non-Colab packages
- **Locally**: `google.colab` is NOT in `sys.modules` → installs core packages at Colab's exact versions → local .venv matches Colab's environment as closely as possible

Rules:
- CRITICAL: On Colab, pip installing ANY version of numpy/pandas/sklearn/scipy/matplotlib (even the same version) CORRUPTS the pre-loaded C extensions. These MUST be behind the `google.colab` guard.
- Check the pre-installed package list above. If a package is on that list, put it in the `google.colab` guard block. If not, install it unconditionally.
- For the local (non-Colab) install, use the EXACT versions from the list above so the local environment matches Colab.
- Do NOT use `--force-reinstall` — corrupts Colab system packages.
- Do NOT use `%pip` or `!pip` — use the `_pip()` helper for proper conditional control.
- `%%capture` hides install noise — only add AFTER testing is done.
- If a package requires a newer numpy/scipy than Colab has, that package is INCOMPATIBLE with Colab — find an older version or alternative.

### Example

Code imports: `numpy`, `pandas`, `sklearn`, `matplotlib`, `imodels`, `dit`, `rich`

```python
import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])

# imodels, dit — NOT on Colab, always install
_pip('imodels==2.0.4')
_pip('--no-deps', 'dit==1.5')

# numpy, pandas, sklearn, matplotlib, rich — pre-installed on Colab, install locally only
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'pandas==2.2.2', 'scikit-learn==1.6.1', 'matplotlib==3.10.0', 'rich==13.9.4')
```

### Checking if a package is pre-installed

Before adding a package to the install cell, check:
1. Is it in the pre-installed list above?
2. If unsure, skip it — Colab has 500+ packages pre-installed. If the import works without installing, it's pre-installed.

## NumPy 2.0 Compatibility for Non-Colab Packages

Colab has **numpy 2.0.2**. NumPy 2.0 removed several long-deprecated APIs that older packages still use. If a non-Colab package was written for numpy 1.x, it may crash at runtime with errors like:

- `AttributeError: np.alltrue was removed in the NumPy 2.0 release`
- `AttributeError: np.sometrue was removed in the NumPy 2.0 release`
- `AttributeError: np.product was removed in the NumPy 2.0 release`

**Fix**: Add a compat shim in the imports cell (BEFORE importing the affected package):

```python
import numpy as np
if not hasattr(np, "alltrue"): np.alltrue = np.all
if not hasattr(np, "sometrue"): np.sometrue = np.any
if not hasattr(np, "product"): np.product = np.prod
```

**When to add this**: After installing non-Colab packages, test-run the notebook. If you get `AttributeError: np.X was removed`, add the corresponding shim. Common offenders: `dit`, older scientific libraries that haven't been updated for numpy 2.0.

## Colab-Specific Gotchas

1. **No kernel restart after pip install** — Unlike local Jupyter, Colab doesn't cleanly reload C extensions after pip install. Once numpy/scipy/sklearn are loaded, their C code stays in memory forever until full runtime reset.

2. **`%pip` vs `_pip()` helper** — In notebook install cells, use the `_pip()` helper (see pattern above) so you can wrap installs in Python `if` conditionals. `%pip` and `!pip` can't be used inside if/else blocks.

3. **File system** — `/content/` is the working directory. Files persist within a session but are lost on runtime disconnect.

4. **Memory** — Free tier: ~12GB RAM. Pro: ~25-50GB. Monitor with `!free -h`.

5. **Timeouts** — Free tier disconnects after ~90 min idle, ~12 hours max session. Pro: longer.

6. **`%%capture`** — Suppresses all cell output including errors. Only use on install cells AFTER verifying they work. During development, leave install output visible.

## Testing Notebooks Locally (Simulating Colab)

The goal: create a clean Python 3.12 venv that mirrors Colab's environment, then run the notebook in it. If your task prompt gives a test command, use that one exactly. Otherwise build the venv with uv on local disk (`/tmp`), never inside a workspace on a network volume, where the same setup takes minutes instead of seconds:

```bash
ENV=/tmp/nb_test_env_$(basename "$PWD")
UV_VENV_CLEAR=1 uv venv -q --seed --python 3.12 "$ENV"
uv pip install -q --python "$ENV/bin/python" jupyter ipykernel
"$ENV/bin/jupyter" nbconvert --to notebook --execute code_demo.ipynb --output code_demo.ipynb
```

`--seed` puts pip in the venv, which the install cell's `_pip()` helper calls. `UV_VENV_CLEAR=1` recreates the venv empty at the start of each test.

**What happens when the notebook runs in this venv:**
1. The venv starts with only pip, jupyter and ipykernel
2. The install cell runs → `google.colab` is NOT in sys.modules
3. Non-Colab packages get installed unconditionally
4. Core packages (numpy, pandas, etc.) get installed at Colab's exact versions via the `google.colab` guard
5. Result: the .venv now has the same packages as Colab + the extra non-Colab packages = as close to Colab as possible

This ensures the notebook works from scratch with an environment matching Colab. If a cell fails, fix the notebook and re-run.
````

### [3] SKILL-INPUT — aii-long-running-tasks · 2026-12-22 10:24:26 UTC

The agent loaded the **aii-long-running-tasks** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-long-running-tasks
description: "Scales an experiment or evaluation up in stages — mini, 10, 50, 100, 200, then the largest run that fits — recording runtime at each step and extrapolating time-per-example against the remaining time budget before growing further, with background execution and hard RAM and CPU-time caps. ALWAYS read before launching any script expected to run for many minutes or hours over a dataset. Triggers: long-running job, overnight or unattended run, time budget, how many examples fit, extrapolate runtime, start small then scale up, run in background and poll, avoid a timeout, full-dataset evaluation, resource limits. NOT for choosing the concurrency mechanism itself (aii-parallel-computing), measuring the machine's CPU, RAM or GPU (aii-use-hardware), or provisioning cloud pods (amg-meta-compute)."
metadata:
  is_adrian_approved: true
  category: data-and-compute
---

## Core Principles

1. **Time budget first**: Read your time/runtime constraints before running anything. Set every Bash timeout to fit within the budget.
2. **Start small, scale up**: Run on minimal input first, fix errors, then increase scale.
3. **Extrapolate before scaling**: Use recorded runtimes to predict whether the next step fits in the budget. Don't guess — calculate.
4. **Background execution**: For anything that takes >1 min, run in background (`run_in_background=true`) and do useful work while waiting.
5. **Stop early if needed**: Quality results on less data beats a timeout or crash. It's always acceptable to stop at a smaller scale.

---

## Gradual Scaling Sequence

Run code at increasing data sizes, checking runtime at each step.

Substitute your actual file names:
- `{mini_file}` — mini JSON (3 examples) from dependency workspace
- `{full_file}` — full dataset from dependency workspace
- `{script}` — your processing script (e.g., `./method.py`, `./eval.py`)
- `{schema}` — JSON schema to validate output against

**STEP 1 — MINI DATA:** Run `{script}` on `{mini_file}`. Do NOT truncate logs. Fix all errors. Validate output against `{schema}`. Verify you are NOT using mock scripts, mock data, or mock APIs.

**STEP 2 — 10 EXAMPLES:** Modify `{script}` to load only the first 10 examples from `{full_file}`. Run and fix errors. Validate schema. Record the runtime.

**STEP 3 — 50 EXAMPLES:** Load first 50 examples from `{full_file}`. Run and fix errors. Record runtime. **EXTRAPOLATE**: Using runtimes from steps 2-3, estimate time per example. Calculate how many examples fit in your remaining time budget. If 50 already used most of the budget, stop here.

**STEP 4 — 100 EXAMPLES (if budget allows):** Load first 100 examples. Run and fix errors. Record runtime. Re-extrapolate with the new data point.

**STEP 5 — 200 EXAMPLES (if budget allows):** Load first 200 examples from `{full_file}`. Run and fix errors. Record runtime.

**STEP 6 — MAXIMIZE:** Using all recorded runtimes, extrapolate time-per-example (it may not be perfectly linear — account for overhead). Calculate the maximum number of examples that fits within your remaining time budget with a 10% safety margin. Load that many (or all if they fit). Run and validate.

## Final Testing Phase

After completing the scaling sequence, redo the entire sequence **one more time** up to your final example count:

mini → 10 → 50 → 100 → 200 → max

At each scale: look for issues, fix problems, validate output, ensure it completes within time limits.

---

## Background Execution

For any step that takes >1 min, run as a **background task**:

1. Launch with Bash `run_in_background=true`
2. While it runs, use the time productively:
   - Sanity-check previous outputs
   - Verify file integrity (correct field names, non-empty values)
   - Review code for edge cases at larger scale
   - Prepare the next step
3. Check back on the background task to get results
4. If it failed, fix errors and re-run

---

## Resource Limits

Set hard RAM and CPU time limits so code fails fast instead of crashing the system. Read limits from `<hardware>` and leave headroom for the OS (e.g., if 16GB total, cap at 14GB).

Python example: `resource` caps CPU time everywhere and RAM on Linux. macOS
cannot cap `RLIMIT_AS` (`setrlimit` raises `ValueError`), so there a psutil
thread watches the resident memory of the process and its children instead:
```python
import os, resource, sys, threading, time
import psutil

RAM_CAP = 14 * 1024**3  # 14GB
resource.setrlimit(resource.RLIMIT_CPU, (3600, 3600))  # 1 hour CPU time
if sys.platform == "linux":
    resource.setrlimit(resource.RLIMIT_AS, (RAM_CAP, RAM_CAP))
else:
    def _ram_watchdog() -> None:
        me = psutil.Process()
        while True:
            rss = sum(p.memory_info().rss for p in [me, *me.children(recursive=True)])
            if rss > RAM_CAP:
                print(f"RAM cap hit: {rss / 1024**3:.1f} GB", file=sys.stderr, flush=True)
                os._exit(137)
            time.sleep(1)

    threading.Thread(target=_ram_watchdog, daemon=True).start()
```
Exceeding RAM raises `MemoryError` on Linux and exits with code 137 on macOS.
Exceeding CPU time kills the process (`SIGXCPU`).

## Monitoring

At each step, record runtime AND check resource usage. On macOS (unified
memory, shared with the GPU): `top -l 1 -n 0 | grep -E 'CPU usage|PhysMem'`
for CPU and RAM, `memory_pressure -Q` for free memory, and
`ps -o rss= -p <pid>` (kB) for one job. On Linux: `free -h` and
`top -bn1 | head -5`. If memory usage is climbing toward the limit or CPU is pegged, stop and investigate before scaling further.
````

### [4] SYSTEM-USER prompt · 2026-12-22 10:25:28 UTC

```
Write reader-facing markdown for a Jupyter demo notebook. Audience: a researcher reviewing a computational-linguistics study, who will run the notebook on a laptop CPU. Plain, precise English. No hype. Do not mention any person, email or machine path.

Study (the artifact): "Tokenizer choice and word-frequency ranking with tuned smoothing". Question: does choosing a subword tokenizer (byte-pair encoding, BPE, versus unigram) change how well a character-level interpolated Kneser-Ney n-gram model ranks English word types by frequency? Data: WikiText-103 raw English (public, Hugging Face dataset Salesforce/wikitext at a pinned revision). Two tokenizers are trained at vocabulary sizes 8,000 and 16,000. Each tokenization feeds a character-level Kneser-Ney model of orders 1, 3 and 5. The discount parameter is chosen on the official validation split only (grid 0.30 to 0.995). The score per word type is its model log-probability; the outcome is the Spearman correlation with log count in a held-out article sample. The reported quantity is d = rho(BPE) minus rho(unigram), with paired bootstrap intervals over word types.
Full-run results from the artifact (for context only; the notebook does NOT reproduce these at demo scale): at 16k, order 5, d = -0.0226 (95% CI -0.0247 to -0.0203), discounts 0.90 (BPE) and 0.85 (unigram); at 8k, d = -0.0073; a permuted-label placebo gives d = -0.0016 (near zero); on the test split at 16k, d = +0.0223, so the sign is not stable across article samples. The calibration against the earlier fixed-grid run failed the 0.002 tolerance, so the extended-grid numbers are reported as not comparable to that earlier run.

Demo scale in the notebook (the smallest run that produces output): 50 language-model articles, 50 tail articles, 1 validation article, 1 test article, vocabulary size 1,000 only, n-gram orders 1 and 3, a discount grid of 0.3, 0.5, 0.995, and 50 bootstrap resamples. The full run uses 1,164 and 1,740 articles, all validation and test articles, vocabularies 8,000 and 16,000, orders 1, 3 and 5, a 19-point discount grid and 2,000 resamples. Demo outputs are a smoke test of the pipeline, not evidence for the claim.

Notebook cells, in order. Write one markdown block for each id below.
- intro: H1 title "Tokenizer choice and word-frequency ranking (demo)", then 3 to 5 sentences: question, data, model, and what the reader will see when it runs (the pipeline at demo scale, a results table, and a plot of reference values from the full run).
- s_load: before the cell that loads the curated data file. The data file mini_demo_data.json holds about 100 word types from the full run: the word, its count in the tail sample, and the full-run model log-probabilities for 8k and 16k at order 5. It is fetched from GitHub with a local fallback.
- s_helpers: before the helper-function cell (WikiText reading, article splitting, word regex, tokenizer training). Mention the NFKC normalisation and that no lowercasing is applied.
- s_ngram: before the cell with the character n-gram tables and the Kneser-Ney probability, the Spearman correlation and the bootstrap. Explain the interpolated Kneser-Ney recursion briefly.
- s_config: before the configuration cell. Explain that each value is set to the smallest that produces output, and that full-run values are noted in comments.
- s_split: before the cell that reads WikiText and splits the articles into language-model, tail and validation/test sets with a fixed seed.
- s_kn: before the loop that, for each vocabulary size and tokenizer, trains the tokenizer, builds the tables, checks that the conditional distribution sums to 1, chooses the discount on validation, and scores the tail and test types.
- s_pair: before the cell with paired comparisons over word types (d, bootstrap interval), the descriptive test-split comparison and the placebo with permuted labels.
- s_verdict: before the cell with the calibration against the fixed-grid run and the pre-registered verdict rule (|d| < 0.02 or a CI that includes zero gives "grid-dependent"; an optimal discount at 0.995 gives "edge-bound").
- s_outputs: before the cell that writes the results JSON, CSV and dataset files.
- s_results: before the results cell: a printed table of d with intervals per vocabulary size and order, and two plots: the demo d with its interval, and the reference full-run predictions from the curated data file.
Keep each block to 2 to 6 sentences unless the id is intro (up to 6). Use short markdown; a bullet list is fine where it helps.

Output format: exactly these delimiters, one per block, in this order, with nothing else before or after:
=== BLOCK intro ===
<text>
=== BLOCK s_load ===
...
and so on for every id listed above.
```

### [5] SYSTEM-USER prompt · 2026-12-22 10:26:22 UTC

```
The coordinator sent a message while you were working:
Please rewrite these blocks with the corrections below, keeping the same delimiter format and block ids. Output only the blocks.

Corrections (these are facts of the code, not style choices):
1. s_helpers: articles are split at lines that match a WikiText section-heading pattern (" = Title = "), not by double newline. Text is NFKC-normalised; no lowercasing. Word types come from a Unicode-aware regex that keeps apostrophe-internal words.
2. s_ngram: the discount is NOT chosen by Spearman. It is chosen on the validation split by the lowest bits per symbol of the interpolated Kneser-Ney model. Spearman is computed afterwards on the tail and test word types. The base distribution is uniform over the character alphabet plus one out-of-alphabet symbol.
3. s_config: remove "run in under a minute" and any claim about runtime. Say the values are the smallest that produce output, and full-run values are in comments. Bootstrap resamples: 50 (full run 2000); 50 language-model articles and 50 tail articles (full run 1164 and 1740).
4. s_kn: the discount is selected by the lowest validation bits per symbol, not by Spearman. Other items as before.
5. s_pair: the placebo permutes the tail counts across word types, then recomputes d (at the highest order run). It does not permute tokenizer labels. The test-split comparison is descriptive (its discounts come from validation).
6. s_verdict: the calibration compares the order-5 fixed-grid d with the prior run's values only for vocabulary sizes that have a prior value (8,000 and 16,000). At 1,000 there is no prior value, so no comparison is made and the entry is reported as not applicable. Verdict rule: |d| < 0.02 or a CI that includes zero gives "grid-dependent"; a chosen discount of 0.995 for either tokenizer gives "edge-bound; not resolved in this round". Delete the sentence claiming the comparison tests demo-scale results against the earlier run.
7. s_outputs: writes a full results JSON (method_out.json), a dev-curve CSV (bits per symbol for every discount), and three dataset JSON files (full, mini and preview word-type score files). Do not describe the CSV as holding Spearman correlations.
8. s_results: the printed table shows d and its 95% bootstrap interval for each vocabulary size, order and discount-choice variant. The first plot draws the demo d values with their intervals. The second plot draws the curated reference data (full-run predicted log-probabilities for word types, at order 5, with BPE and unigram at 8k and 16k) and does not come from the demo run. Make clear the two plots are different data sources.
Keep the rest of the text as written.

Address this before completing your current task.
```

### [6] SYSTEM-USER prompt · 2026-12-22 10:27:20 UTC

```
The coordinator sent a message while you were working:
One more fix to s_outputs only. The cell writes six files, not five: split_indices.json (the article indices used for each sample), method_out.json (the full results dictionary), dev_curves.csv (bits per symbol at every discount on validation), and three word-type score JSON files: full, mini (first 200 types per dataset) and preview (first 20). Reply with the single block "=== BLOCK s_outputs ===" and its corrected text only.

Address this before completing your current task.
```

### [7] SYSTEM-USER prompt · 2026-12-22 10:34:17 UTC

```
The coordinator sent a message while you were working:
The demo settings changed. Please rewrite these four blocks (intro, s_config, s_verdict, s_results) for the new settings, and reply with those four blocks only, in the same delimiter format. Keep every other fact and sentence that is still true.

New demo settings: 300 language-model articles, 300 tail articles, 5 validation articles, 5 test articles; vocabulary sizes 1,000 and 4,000; n-gram orders 1, 3 and 5; discount grid 0.3, 0.5, 0.7, 0.9, 0.995; 200 bootstrap resamples (100 for the test split and the placebo). Full run: 1,164 and 1,740 articles, all validation and test articles, vocabularies 8,000 and 16,000, orders 1, 3 and 5, a 19-point grid, 2,000 resamples (1,000 for test and placebo).

Specifics:
- intro: the demo reproduces the pipeline on a 300-article sample with vocabularies 1,000 and 4,000 (not 8,000 and 16,000) and prints a results table. Drop the old "two n-gram orders, 50 articles" wording.
- s_config: the values are the reduced demo settings above; the cell comments give the full-run values. Remove "the smallest value that produces output"; say the values were chosen to keep the run short on a laptop CPU.
- s_verdict: the fixed-grid comparison with the earlier run applies only to vocabulary sizes 8,000 and 16,000; at 1,000 and 4,000 there is no prior value and the entry is not applicable. Keep the verdict rules as they were (grid-dependent / edge-bound labels).
- s_results: the printed table has one row per vocabulary size, order and discount-choice variant. Plot 1 shows demo d values with their intervals; plot 2 shows the curated full-run reference values at 8,000 and 16,000. Keep the two-sources note.

Address this before completing your current task.
```

### [8] SYSTEM-USER prompt · 2026-12-22 10:38:11 UTC

```
Write two pieces of reader-facing prose for a research demo notebook and its repository. Audience: a researcher reviewing the study. Plain, precise English, no hype, no names, no machine paths. Return exactly the delimited blocks below, nothing else.

Study: does the choice of subword tokenizer (byte-pair encoding, BPE, versus unigram) change how well a character-level interpolated Kneser-Ney n-gram model ranks English word types by frequency? Data: WikiText-103 raw English (Hugging Face, pinned revision). Score per word type: model log-probability; outcome: Spearman correlation with log count in a held-out tail sample. Reported quantity: d = rho(BPE) minus rho(unigram), with 95% paired bootstrap intervals over word types. The discount is chosen on validation only by lowest bits per symbol. Pre-registered verdict rule: |d| < 0.02 or a CI that includes zero gives "grid-dependent"; a chosen discount of 0.995 gives "edge-bound".

Full-run results of the original artifact (context only): at 16k, order 5, d = -0.0226 (CI -0.0247 to -0.0203); at 8k, d = -0.0073; placebo -0.0016; test split at 16k +0.0223; the calibration against the earlier fixed-grid run failed its 0.002 tolerance, so extended-grid numbers are not comparable to it.

The demo that was just run (the notebook's reduced settings: 300 language-model articles, 300 tail articles, 5 validation and 5 test articles, 50,288 tail word types, vocabularies 1,000 and 4,000, orders 1, 3 and 5, a five-point discount grid, 200 bootstrap resamples). Results, d with 95% interval:
- vocabulary 1,000: order 1 d = -0.0009 [-0.0025, 0.0008]; order 3 d = +0.0084 [0.0059, 0.0116]; order 5 d = +0.0226 [0.0193, 0.0262] (fixed-grid variant +0.0220).
- vocabulary 4,000: order 1 d = -0.0242 [-0.0264, -0.0219]; order 3 d = -0.0139 [-0.0169, -0.0114]; order 5 d = -0.0134 [-0.0165, -0.0101].
- placebo (tail counts permuted, order 5): +0.0006 at 1,000; +0.0014 at 4,000.
- chosen discounts at order 5: BPE 0.5 and unigram 0.3 at 1,000; BPE 0.5 and unigram 0.5 at 4,000. Several order-1 and order-3 choices sit at the grid edge 0.995 (the verdict is about order 5 at the largest vocabulary, where |d| = 0.0134 < 0.02, so the label is grid-dependent).
- Verdict label: grid-dependent.
- Reference values in the curated file (100 word types from the full run, order 5, Spearman with log count on those 100 types only, so NOT comparable to the d values above): 8k BPE 0.714 vs unigram 0.677; 16k BPE 0.696 vs unigram 0.735.

Blocks to write:
1. interp: closing markdown for the notebook (3 to 6 short paragraphs, may use a short bullet list). Say what the printed table and the two plots show; state that the sign of d changes with vocabulary size and order in this demo (positive at 1,000 for orders 3 and 5, negative at 4,000 for every order), that the placebo is near zero, and that the verdict is grid-dependent. State plainly what this means for the claim: at this sample size the sign is not stable, so this demo does not establish a tokenizer effect in either direction; the full-scale numbers need the full settings. Note that the two plots draw from different sources (demo run vs full-run reference on 100 types) and that the reference Spearman values are not on the same basis as d.
2. readme: a README.md for the repository folder, markdown, about 200 to 300 words, with these sections in this order: "## What this is" (one paragraph), "## Layout" (a bullet per file: code_demo.ipynb, the notebook with the executed outputs of the reduced run; mini_demo_data.json, 100 curated word types with counts and full-run predictions, fetched by the notebook from GitHub with a local fallback; demo_outputs/, files written by the executed notebook: method_out.json (results dictionary), dev_curves.csv (validation bits per symbol per discount), split_indices.json (article indices), full_method_out.json, mini_method_out.json and preview_method_out.json (per-word-type scores); .aii/manifest.yaml, storage decisions for large files), "## How to run" (open code_demo.ipynb in Jupyter or Colab and run all cells; the first run downloads WikiText-103 from Hugging Face, the install cell installs the pinned packages when not on Colab; the reduced run takes about two minutes on a laptop CPU; the full-scale settings are listed as comments in the configuration cell and were not run in this demo), "## Restoring removed files" (state that no file in this folder was marked for deletion, so there is nothing to restore; full_method_out.json is kept on the run's storage volume and is not in the published repository because of its size; the notebook regenerates it).

Output format, exactly:
=== BLOCK interp ===
<text>
=== BLOCK readme ===
<text>
```

### [9] SYSTEM-USER prompt · 2026-12-22 10:39:51 UTC

```
The coordinator sent a message while you were working:
One correction to the readme block only. The file full_method_out.json is about 13 MB, and the publish step skips only files of 100 MB or more, so it is NOT left out of the published repository. Replace the last paragraph of "Restoring removed files" with: "No file in this folder was marked for deletion, so there is nothing to restore. full_method_out.json (about 13 MB) is kept on the run's storage volume at this path; it is listed as a kept file in .aii/manifest.yaml, and the notebook regenerates it on a fresh run." Reply with the single block "=== BLOCK readme ===" and its full corrected text. Keep the interp block as it was.

Address this before completing your current task.
```

### [10] SYSTEM-USER prompt · 2026-12-22 10:44:16 UTC

```
<CRITICAL_ERROR>
The module-end file check FAILED (attempt 1/3).

PROBLEMS:
  - .aii/manifest.yaml: 'demo_outputs/full_method_out.json' matches nothing that needs a decision — remove it (text, code and files under the auto-keep floor are always kept)

FIX IT:
1. Add one entry per uncovered path to `.aii/manifest.yaml` (create it if missing).
   Every path is RELATIVE TO YOUR CWD and must resolve inside it. Globs and
   whole directories are fine — a whole `hf_cache/` is ONE entry.

   entries:
     - path: results/
       keep: six GPU-hours of sweep output, not reproducible in this run
     - path: hf_cache/
       delete: redownloadable
       source: "huggingface-cli download meta-llama/Llama-3-8B"
     - path: checkpoints/
       delete: regenerable
       source: "uv run train.py --epochs 3"

   `keep:` takes a one-line reason. `delete:` takes `redownloadable` or
   `regenerable` and a `source:` that brings the files back.
2. Make sure `README.md` reads like a GitHub repository README: what you did,
   the layout (a line per important file/dir), how to run it, and a
   "Restoring removed files" section with the command for EVERY delete entry.
3. Text and code files never need a decision, and neither does anything under
   the auto-keep floor. Only large binaries and cache directories do.
</CRITICAL_ERROR>
```

### [11] SYSTEM-USER prompt · 2026-12-22 10:44:18 UTC

```
The coordinator sent a message while you were working:
The manifest no longer lists full_method_out.json: text files never need a storage decision. Rewrite only the last paragraph of "Restoring removed files" so that it says: no file in this folder was marked for deletion, so there is nothing to restore; full_method_out.json (about 13 MB, a text file) is an ordinary output that the notebook regenerates on a fresh run. Do not mention the manifest in that paragraph. Reply with the single paragraph only.

Address this before completing your current task.
```
