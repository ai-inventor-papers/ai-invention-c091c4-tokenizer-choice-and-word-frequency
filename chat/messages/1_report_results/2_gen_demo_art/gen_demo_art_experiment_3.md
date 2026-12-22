# gen_demo_art_experiment_3 — report_results

> Phase: `gen_paper_repo` · `gen_demo_art`
> Run: `gen_paper_repo_9e6d283d6882` — Subword tokenizer choice changes character n-gram frequency prediction
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `gen_demo_art_experiment_3` (terminal_claude_agent, claude-haiku-5-5)

### [1] CONFIG · 2026-12-22 10:24:16 UTC

```
model: Claude Haiku 5.5 | effort: high | permission: bypassPermissions
```

### [2] SYSTEM-USER prompt · 2026-12-22 10:24:22 UTC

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
Your workspace: `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/`:
GOOD: `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/file.py`, `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.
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
id: art_DyBdym8pW7hR
type: experiment
title: Tokenizer choice and word frequency prediction in a character n-gram model
summary: >-
  This experiment compares BPE and unigram tokenizers on a character 5-gram Kneser-Ney language model trained on WikiText-103
  raw text. Each tokenizer segments English words into subword pieces, and the character model scores the resulting piece
  sequences. The measure is the Spearman rank correlation between the model score for each word type and the word's log frequency
  in held-out text. The difference d equals the BPE correlation minus the unigram correlation, so a negative d means unigram
  predicts frequency better. At vocabulary size 16 000 and order 5, the total d is -0.027 with a 95% bootstrap CI of [-0.029,
  -0.025], replicated on two independent data draws at -0.0275 and -0.0255. After partialling out word length and piece count,
  the controlled d shrinks to -0.019 with CI [-0.023, -0.014]. The per-symbol d (score divided by sequence length) reverses
  sign to +0.005. Under the preregistered decision rule, this pattern is classified as a piece-count or symbol-count artifact:
  the total gap is real but does not survive the per-symbol control. At vocabulary 8 000, the total d is -0.012 with CI [-0.014,
  -0.010], and both partial and per-symbol d values fall below the 0.02 threshold, so the gap is classified as not supported.
  All placebo tests (200 permutations of shuffled frequencies) produce intervals containing zero, confirming that the measured
  d values are not statistical artifacts of the correlation procedure. Sanity checks pass: the length-only character model
  achieves rho 0.0995 (prior reference 0.101), and the whole-word character model reaches rho 0.509 (reference 0.495). The
  discount parameter hit the top of the search grid (0.96 to 0.98) in every configuration, which is a limitation. The experiment
  covers English only, uses three data draws, and does not include any neural language model baseline. An independent re-derivation
  from the raw word table using scipy confirms d = -0.02712 and a placebo interval containing zero. Partial statistics were
  not independently re-derived.
workspace_path: >-
  /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3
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
Raw data URL: https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-2/experiment-3/demo/mini_demo_data.json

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
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-2/experiment-3/demo/mini_demo_data.json"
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
To test-run the notebook in a clean environment (simulating Colab), use the disposable venv at `/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b`. It is on this machine's local disk, outside your workspace, which is on a slow network volume: never create a venv inside your workspace.
```bash
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b
UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv pip install -q --python /work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/bin/python jupyter ipykernel
/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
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
TODO 6. Verify: (1) code_demo.ipynb contains GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-2/experiment-3/demo/mini_demo_data.json" exactly, (2) mini_demo_data.json exists, (3) uses GitHub URL pattern not just open('mini_demo_data.json').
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

### [3] ASSISTANT · 2026-12-22 10:24:24 UTC

```
I'll start by reading the two required skills and listing the workspace.
```

### [4] TOOL CALL — Skill · 2026-12-22 10:24:24 UTC

```
aii-colab
```

### [5] TOOL RESULT — Skill · 2026-12-22 10:24:24 UTC

```
{"success": true, "commandName": "aii-colab"}
```

### [6] TOOL CALL — Skill · 2026-12-22 10:24:24 UTC

```
aii-long-running-tasks
```

### [7] TOOL RESULT — Skill · 2026-12-22 10:24:24 UTC

```
{"success": true, "commandName": "aii-long-running-tasks"}
```

### [8] TOOL CALL — Bash · 2026-12-22 10:24:24 UTC

```
List workspace contents:
ls -la && ls -la .aii 2>/dev/null; find . -maxdepth 2 | head -50
```

### [9] TOOL RESULT — Bash · 2026-12-22 10:24:24 UTC

```
{"stdout": "total 44\ndrwx------ 3 s28023 s28023  4096 Dec 22 10:24 .\ndrwx------ 3 s28023 s28023  4096 Dec 22 10:24 ..\ndrwxrwx--- 2 s28023 s28023  4096 Dec 22 10:24 .aii\n-rw-r----- 1 root   s28023 30622 Dec 22 10:24 .repl_agent.ptylog\ntotal 8\ndrwxrwx--- 2 s28023 s28023 4096 Dec 22 10:24 .\ndrwx------ 3 s28023 s28023 4096 Dec 22 10:24 ..\n.\n./.aii\n./.repl_agent.ptylog", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [10] ASSISTANT · 2026-12-22 10:24:26 UTC

```
Both skills are read. My workspace is nearly empty, so the source material must be in the artifact's own workspace. I'll look there next.
```

### [11] TOOL CALL — Bash · 2026-12-22 10:24:26 UTC

```
List the artifact source workspace:
cd /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3 2>&1 && ls -la && du -sh * 2>/dev/null; echo ---; ls -la /ai-inventor 2>&1 | head -30
```

### [12] TOOL RESULT — Bash · 2026-12-22 10:24:26 UTC

```
{"stdout": "total 94952\ndr-xr-xr-x 7 root root     4096 Jan  1  1970 .\ndr-xr-xr-x 5 root root     4096 Jan  1  1970 ..\ndr-xr-xr-x 2 root root     4096 Jan  1  1970 .aii\n-r--r--r-- 1 root root  3873520 Jan  1  1970 .repl_agent.ptylog\n-r--r--r-- 1 root root     4028 Jan  1  1970 .terminal_claude_agent_struct_out.json\n-r--r--r-- 1 root root     6017 Jan  1  1970 README.md\ndr-xr-xr-x 2 root root     4096 Jan  1  1970 checks\ndr-xr-xr-x 2 root root     4096 Jan  1  1970 data\n-r--r--r-- 1 root root 46436796 Jan  1  1970 full_method_out.json\ndr-xr-xr-x 2 root root     4096 Jan  1  1970 logs\n-r--r--r-- 1 root root    31171 Jan  1  1970 method.py\n-r--r--r-- 1 root root 46436796 Jan  1  1970 method_out.json\n-r--r--r-- 1 root root   365035 Jan  1  1970 mini_method_out.json\n-r--r--r-- 1 root root     3313 Jan  1  1970 prep_data.py\n-r--r--r-- 1 root root     5265 Jan  1  1970 preregistration.md\n-r--r--r-- 1 root root     7292 Jan  1  1970 preview_method_out.json\n-r--r--r-- 1 root root      529 Jan  1  1970 pyproject.toml\n-r--r--r-- 1 root root     5465 Jan  1  1970 reproducibility.md\ndr-xr-xr-x 3 root root     4096 Jan  1  1970 results\n8.0K\tREADME.md\n12K\tchecks\n104M\tdata\n45M\tfull_method_out.json\n28K\tlogs\n32K\tmethod.py\n45M\tmethod_out.json\n360K\tmini_method_out.json\n4.0K\tprep_data.py\n8.0K\tpreregistration.md\n8.0K\tpreview_method_out.json\n4.0K\tpyproject.toml\n8.0K\treproducibility.md\n263M\tresults\n---\ntotal 1728\ndrwxr-xr-x  1 root root    4096 Dec 22 09:42 .\ndrwxr-xr-x  1 root root    4096 Dec 22 10:23 ..\ndrwxr-xr-x  3 root root    4096 Nov 19 20:00 .agents\ndrwxr-xr-x 10 root root    4096 Nov 22 14:00 .amg-hooks\n-rw-r--r--  1 root root     309 Nov 22 14:00 .amg-hooks-accepted-fetches.yaml\ndrwxr-xr-x  1 root root    4096 Nov 19 20:00 .claude\ndrwxr-xr-x  7 root root    4096 Nov 22 14:00 .git\n-rw-r--r--  1 root root   13930 Nov 22 14:00 .gitignore\n-rw-r--r--  1 root root     124 Nov 22 14:00 .gitmodules\n-rw-r--r--  1 root root       0 Nov 22 14:00 .nojekyll\n-rw-r--r--  1 root root       5 Nov 22 14:00 .python-version\n-rw-r--r--  1 root root   14038 Nov 22 14:00 COMMIT_CHECKLIST.md\n-rw-r--r--  1 root root   10717 Nov 22 14:00 LICENSE\n-rw-r--r--  1 root root   31759 Nov 22 14:00 README.md\n-rw-r--r--  1 root root   13203 Nov 22 14:00 _typos.toml\ndrwxr-xr-x  6 root root    4096 Dec 22 09:41 aii_config\ndrwxr-xr-x  1 root root    4096 Nov 22 14:00 aii_launcher\ndrwxr-xr-x  1 root root    4096 Dec 22 09:42 aii_lib\ndrwxr-xr-x  1 root root    4096 Dec 22 09:42 aii_pipeline\ndrwxr-xr-x  2 root root    4096 Nov 22 14:00 aii_public\ndrwxr-xr-x  1 root root    4096 Nov 22 14:00 aii_runpod\ndrwxr-xr-x  2 root root    4096 Nov 22 14:00 aii_server\ndrwxr-xr-x  4 root root    4096 Nov 22 14:00 claude_cred_manager\n-rw-r--r--  1 root root   10958 Nov 22 14:00 conftest.py\n-rw-r--r--  1 root root   11194 Nov 22 14:00 dead_allowlist.txt\ndrwxr-xr-x  6 root root    4096 Nov 20 08:24 deploy\ndrwxr-xr-x  1 root root    4096 Dec 22 09:42 docker\n-rw-r--r--  1 root root    7342 Nov 22 14:00 docker-bake.hcl\ndrwxr-xr-x  5 root root    4096 Nov 22 14:00 docs", "stderr": "\nShell cwd was reset to /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [13] ASSISTANT · 2026-12-22 10:24:28 UTC

```
The source workspace has `method.py`, a preview file, and a `data/` directory. I'll read the script, the preview, and `prep_data.py` to see the structure.
```

### [14] TOOL CALL — Read · 2026-12-22 10:24:28 UTC

```
/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3/method.py
```

### [15] TOOL RESULT — Read · 2026-12-22 10:24:28 UTC

```
{"type": "text", "file": {"filePath": "/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3/method.py", "content": "#!/usr/bin/env python\n\"\"\"Tokenizer gap under piece-count control: BPE vs unigram tokenization and a character\nKneser-Ney model's fit to English word frequencies (WikiText-103 raw).\n\nStages\n  build  : per (LM draw, vocabulary size): train BPE and Unigram, segment types, fit interpolated\n           Kneser-Ney (orders 3 and 5) on... [truncated, 32884 chars total]
```

### [16] TOOL CALL — Read · 2026-12-22 10:24:28 UTC

```
/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3/prep_data.py
```

### [17] TOOL RESULT — Read · 2026-12-22 10:24:28 UTC

```
{"type": "text", "file": {"filePath": "/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3/prep_data.py", "content": "\"\"\"Step 1: build the four disjoint article slices, validation and test text (NFKC-normalized).\"\"\"\nimport json, re, unicodedata, hashlib\nfrom pathlib import Path\nimport numpy as np\nimport pyarrow.parquet as pq\n\nROOT = Path(__file__).resolve().parent\nCOMMIT = \"b08601e04326c79dfdd32d625aee71d232d685c3\"\nREPO = \"Salesforce/wikitext\"\nSUB = \"wikitext-103-raw-v1\"\n\n\ndef fetch(fname):\n    \"\"\"Download one parquet file at the pinned commit through the Hub cache (HF_HOME is honoured).\"\"\"\n    from huggingface_hub import hf_hub_download\n    return Path(hf_hub_download(REPO, f\"{SUB}/{fname}\", repo_type=\"dataset\", revision=COMMIT))\nHEADING = re.compile(r\"^ = [^=].* = $\")\nDATA = ROOT / \"data\"\nDATA.mkdir(exist_ok=True)\n\ndef read_lines(fnames):\n    out = []\n    for f in fnames:\n        out.extend(pq.read_table(fetch(f)).column(\"text\").to_pylist())\n    return out\n\ndef split_articles(lines):\n    arts, cur = [], []\n    for ln in lines:\n        ln = ln.rstrip(\"\\n\")\n        if HEADING.match(ln) and cur:\n            arts.append(cur); cur = []\n        cur.append(ln)\n    if cur:\n        arts.append(cur)\n    return arts\n\ndef nfkc_text(lines):\n    return unicodedata.normalize(\"NFKC\", \"\\n\".join(lines)) + \"\\n\"\n\nif __name__ == \"__main__\":\n    train_lines = read_lines([\"train-00000-of-00002.parquet\", \"train-00001-of-00002.parquet\"])\n    arts = split_articles(train_lines)\n    n = len(arts)\n    print(\"train lines\", len(train_lines), \"articles\", n)\n    # sanity: articles start with a level-1 heading\n    perm = np.random.default_rng(0).permutation(n)\n    slices = {\"lm_A\": perm[0:1164], \"lm_B\": perm[1164:2328], \"tail_A\": perm[2328:4068], \"tail_B\": perm[4068:5808]}\n    sets = {k: set(v.tolist()) for k, v in slices.items()}\n    keys = list(sets)\n    for i in range(len(keys)):\n        for j in range(i + 1, len(keys)):\n            assert not (sets[keys[i]] & sets[keys[j]]), (keys[i], keys[j])\n    info = {\"n_articles\": n, \"slice_sizes\": {k: len(v) for k, v in slices.items()}}\n    for k, idx in slices.items():\n        lines = []\n        for a in idx.tolist():\n            lines.extend(arts[a])\n        txt = nfkc_text(lines)\n        (DATA / f\"{k}.txt\").write_text(txt, encoding=\"utf-8\")\n        info[k + \"_chars\"] = len(txt)\n        print(k, len(txt))\n    for name, files in [(\"valid\", [\"validation-00000-of-00001.parquet\"]), (\"test\", [\"test-00000-of-00001.parquet\"])]:\n        lines = read_lines(files)\n        txt = nfkc_text(lines)\n        (DATA / f\"{name}.txt\").write_text(txt, encoding=\"utf-8\")\n        info[name + \"_chars\"] = len(txt)\n    # alphabet (fixed across draws): word characters of the full normalized train, validation and test text,\n    # plus the symbols '|', ' ' and '#'. Stored as a small JSON list instead of the full training text.\n    chars = set()\n    for txt in [nfkc_text(train_lines), (DATA / \"valid.txt\").read_text(encoding=\"utf-8\"),\n                (DATA / \"test.txt\").read_text(encoding=\"utf-8\")]:\n        chars |= set(c for c in set(txt) if re.fullmatch(r\"[^\\W_]|'\", c))\n    chars |= {\"|\", \" \", \"#\"}\n    (DATA / \"alphabet.json\").write_text(json.dumps(sorted(chars), ensure_ascii=False), encoding=\"utf-8\")\n    info[\"alphabet_size\"] = len(chars)\n    info[\"commit\"] = COMMIT\n    (ROOT / \"results\" / \"data_info.json\").write_text(json.dumps(info, indent=2))\n    print(json.dumps(info, indent=2))\n", "numLines": 80, "startLine": 1, "totalLines": 80}}
```

### [18] TOOL CALL — Read · 2026-12-22 10:24:28 UTC

```
/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3/preview_method_out.json
```

### [19] TOOL RESULT — Read · 2026-12-22 10:24:28 UTC

```
{"type": "text", "file": {"filePath": "/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3/preview_method_out.json", "content": "{\"datasets\": [{\"dataset\": \"wikitext103_tail_A_word_types\", \"examples\": [{\"input\": \"0\", \"output\": \"2323\", \"metadata_fold\": 1, \"metadata_chars\": 1, \"metadata_pieces_bpe_16k\": 1, \"metadata_pieces_unigram_16k\": 1, \"predict_bpe_order5_16k_total_logprob\": \"-6.459500\", \"predict_unigram_order5_16k_total_logprob\": \"-6.458891\", \"predict_bpe_order5_8k_total_logprob\": \"-5.650820\", \"predict_unigram_order5_8k_total_logprob\": \"-6.114520\"}, {\"input\": \"00\", \"output\": \"502\", \"metadata_fold\": 1, \"metadata_chars\": 2, \"metadata_pieces_bpe_16k\": 1, \"metadata_pieces_unigram_16k\": 1, \"predict_bpe_order5_16k_total_logprob\": \"-8.202634\", \"predict_unigram_order5_16k_total_logprob\": \"-8.214988\", \"predict_bpe_order5_8k_total_logprob\": \"-7.394640\", \"predict_unigram_order5_8k_total_logprob\": \"-7.868177\"}, {\"input\": \"000\", \"output\": \"4486\", \"metadata_fold\": 1, \"metadata_chars\": 3, \"metadata_pieces_bpe_16k\": 1, \"metadata_pieces_unigram_16k\": 1, \"predict_bpe_order5_16k_total_logprob\": \"-8.334954\", \"predict_unigram_order5_16k_total_logprob\": \"-8.271281\", \"predict_bpe_order5_8k_total_logprob\": \"-7.536239\", \"predict_unigram_order5_8k_total_logprob\": \"-7.933223\"}, {\"input\": \"0000\", \"output\": \"17\", \"metadata_fold\": 1, \"metadata_chars\": 4, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-9.475820\", \"predict_unigram_order5_16k_total_logprob\": \"-10.232284\", \"predict_bpe_order5_8k_total_logprob\": \"-10.122915\", \"predict_unigram_order5_8k_total_logprob\": \"-9.813240\"}, {\"input\": \"00000\", \"output\": \"1\", \"metadata_fold\": 1, \"metadata_chars\": 5, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-13.129519\", \"predict_unigram_order5_16k_total_logprob\": \"-15.414024\", \"predict_bpe_order5_8k_total_logprob\": \"-13.688820\", \"predict_unigram_order5_8k_total_logprob\": \"-15.465796\"}, {\"input\": \"00001\", \"output\": \"1\", \"metadata_fold\": 1, \"metadata_chars\": 5, \"metadata_pieces_bpe_16k\": 3, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-12.775963\", \"predict_unigram_order5_16k_total_logprob\": \"-21.362395\", \"predict_bpe_order5_8k_total_logprob\": \"-13.706203\", \"predict_unigram_order5_8k_total_logprob\": \"-15.494336\"}, {\"input\": \"000014\", \"output\": \"1\", \"metadata_fold\": 1, \"metadata_chars\": 6, \"metadata_pieces_bpe_16k\": 3, \"metadata_pieces_unigram_16k\": 3, \"predict_bpe_order5_16k_total_logprob\": \"-18.025872\", \"predict_unigram_order5_16k_total_logprob\": \"-23.390031\", \"predict_bpe_order5_8k_total_logprob\": \"-19.030496\", \"predict_unigram_order5_8k_total_logprob\": \"-23.746763\"}, {\"input\": \"000019\", \"output\": \"1\", \"metadata_fold\": 1, \"metadata_chars\": 6, \"metadata_pieces_bpe_16k\": 3, \"metadata_pieces_unigram_16k\": 3, \"predict_bpe_order5_16k_total_logprob\": \"-17.203655\", \"predict_unigram_order5_16k_total_logprob\": \"-22.792690\", \"predict_bpe_order5_8k_total_logprob\": \"-18.204037\", \"predict_unigram_order5_8k_total_logprob\": \"-22.920233\"}, {\"input\": \"0001\", \"output\": \"1\", \"metadata_fold\": 1, \"metadata_chars\": 4, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-14.250444\", \"predict_unigram_order5_16k_total_logprob\": \"-15.157460\", \"predict_bpe_order5_8k_total_logprob\": \"-13.452443\", \"predict_unigram_order5_8k_total_logprob\": \"-14.821432\"}, {\"input\": \"00013\", \"output\": \"1\", \"metadata_fold\": 1, \"metadata_chars\": 5, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-19.299008\", \"predict_unigram_order5_16k_total_logprob\": \"-22.705323\", \"predict_bpe_order5_8k_total_logprob\": \"-18.571888\", \"predict_unigram_order5_8k_total_logprob\": \"-22.433259\"}, {\"input\": \"000165\", \"output\": \"1\", \"metadata_fold\": 1, \"metadata_chars\": 6, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-24.653319\", \"predict_unigram_order5_16k_total_logprob\": \"-33.295453\", \"predict_bpe_order5_8k_total_logprob\": \"-24.451363\", \"predict_unigram_order5_8k_total_logprob\": \"-32.158534\"}, {\"input\": \"00024\", \"output\": \"2\", \"metadata_fold\": 1, \"metadata_chars\": 5, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-21.065422\", \"predict_unigram_order5_16k_total_logprob\": \"-22.288104\", \"predict_bpe_order5_8k_total_logprob\": \"-20.352794\", \"predict_unigram_order5_8k_total_logprob\": \"-21.911130\"}, {\"input\": \"0003\", \"output\": \"4\", \"metadata_fold\": 1, \"metadata_chars\": 4, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-16.839019\", \"predict_unigram_order5_16k_total_logprob\": \"-18.150789\", \"predict_bpe_order5_8k_total_logprob\": \"-16.041363\", \"predict_unigram_order5_8k_total_logprob\": \"-17.570507\"}, {\"input\": \"00040\", \"output\": \"1\", \"metadata_fold\": 1, \"metadata_chars\": 5, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-21.186817\", \"predict_unigram_order5_16k_total_logprob\": \"-26.281921\", \"predict_bpe_order5_8k_total_logprob\": \"-20.343804\", \"predict_unigram_order5_8k_total_logprob\": \"-26.158127\"}, {\"input\": \"000th\", \"output\": \"6\", \"metadata_fold\": 1, \"metadata_chars\": 5, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-14.849533\", \"predict_unigram_order5_16k_total_logprob\": \"-15.990393\", \"predict_bpe_order5_8k_total_logprob\": \"-14.030757\", \"predict_unigram_order5_8k_total_logprob\": \"-15.653469\"}, {\"input\": \"001\", \"output\": \"13\", \"metadata_fold\": 1, \"metadata_chars\": 3, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-10.254490\", \"predict_unigram_order5_16k_total_logprob\": \"-9.793424\", \"predict_bpe_order5_8k_total_logprob\": \"-9.463117\", \"predict_unigram_order5_8k_total_logprob\": \"-9.450959\"}, {\"input\": \"001164\", \"output\": \"1\", \"metadata_fold\": 1, \"metadata_chars\": 6, \"metadata_pieces_bpe_16k\": 3, \"metadata_pieces_unigram_16k\": 3, \"predict_bpe_order5_16k_total_logprob\": \"-25.490287\", \"predict_unigram_order5_16k_total_logprob\": \"-25.060356\", \"predict_bpe_order5_8k_total_logprob\": \"-25.243817\", \"predict_unigram_order5_8k_total_logprob\": \"-25.631885\"}, {\"input\": \"0015\", \"output\": \"1\", \"metadata_fold\": 1, \"metadata_chars\": 4, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-13.873194\", \"predict_unigram_order5_16k_total_logprob\": \"-15.778017\", \"predict_bpe_order5_8k_total_logprob\": \"-13.100792\", \"predict_unigram_order5_8k_total_logprob\": \"-15.453395\"}, {\"input\": \"002\", \"output\": \"11\", \"metadata_fold\": 1, \"metadata_chars\": 3, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-10.460009\", \"predict_unigram_order5_16k_total_logprob\": \"-10.253226\", \"predict_bpe_order5_8k_total_logprob\": \"-9.638194\", \"predict_unigram_order5_8k_total_logprob\": \"-9.828344\"}, {\"input\": \"0020\", \"output\": \"2\", \"metadata_fold\": 1, \"metadata_chars\": 4, \"metadata_pieces_bpe_16k\": 2, \"metadata_pieces_unigram_16k\": 2, \"predict_bpe_order5_16k_total_logprob\": \"-13.831782\", \"predict_unigram_order5_16k_total_logprob\": \"-13.450238\", \"predict_bpe_order5_8k_total_logprob\": \"-13.126313\", \"predict_unigram_order5_8k_total_logprob\": \"-13.314023\"}]}]}", "numLines": 1, "startLine": 1, "totalLines": 1}}
```

### [20] ASSISTANT · 2026-12-22 10:24:48 UTC

```
The script has two stages. `build` trains tokenizers and scores 104 MB of corpus text, which won't fit the 10-minute notebook limit. `stats` works on per-word arrays and fits the demo. Before I settle the design, I need to check whether the per-symbol counts needed by `stats` are available in the results.
```

### [21] TOOL CALL — Bash · 2026-12-22 10:24:48 UTC

```
Inspect results directory and word table header:
cd /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3 && ls -la results | head -30 && ls results/derived | head -30 && head -c 600 results/word_table.csv; echo; wc -l results/word_table.csv; python3 -c "
import json
d=json.load(open('mini_method_out.json'))
ex=d['datasets'][0]['examples']; print(len(ex)); print(ex[0].keys())
"
```

### [22] TOOL RESULT — Bash · 2026-12-22 10:24:48 UTC

```
{"stdout": "total 45244\ndr-xr-xr-x 3 root root     4096 Jan  1  1970 .\ndr-xr-xr-x 7 root root     4096 Jan  1  1970 ..\n-r--r--r-- 1 root root      364 Jan  1  1970 data_info.json\ndr-xr-xr-x 2 root root     4096 Jan  1  1970 derived\n-r--r--r-- 1 root root    79455 Jan  1  1970 method_out.json\n-r--r--r-- 1 root root    11459 Jan  1  1970 placebo.json\n-r--r--r-- 1 root root       85 Jan  1  1970 preregistration_sha256.txt\n-r--r--r-- 1 root root     8771 Jan  1  1970 report.md\n-r--r--r-- 1 root root     6260 Jan  1  1970 smoke_method_out.json\n-r--r--r-- 1 root root 46193360 Jan  1  1970 word_table.csv\nalphabet.json\nbuild_summary.json\nlm_A__tail_A__v16000.meta.json\nlm_A__tail_A__v16000.npz\nlm_A__tail_A__v8000.meta.json\nlm_A__tail_A__v8000.npz\nlm_A__tail_B__v16000.meta.json\nlm_A__tail_B__v16000.npz\nlm_A__tail_B__v8000.meta.json\nlm_A__tail_B__v8000.npz\nlm_B__tail_A__v16000.meta.json\nlm_B__tail_A__v16000.npz\nlm_B__tail_A__v8000.meta.json\nlm_B__tail_A__v8000.npz\nword,tail_A_count,chars,bpe_v8000_o3_pieces,bpe_v8000_o3_S,bpe_v8000_o3_P,uni_v8000_o3_pieces,uni_v8000_o3_S,uni_v8000_o3_P,bpe_v8000_o5_pieces,bpe_v8000_o5_S,bpe_v8000_o5_P,uni_v8000_o5_pieces,uni_v8000_o5_S,uni_v8000_o5_P,bpe_v16000_o3_pieces,bpe_v16000_o3_S,bpe_v16000_o3_P,uni_v16000_o3_pieces,uni_v16000_o3_S,uni_v16000_o3_P,bpe_v16000_o5_pieces,bpe_v16000_o5_S,bpe_v16000_o5_P,uni_v16000_o5_pieces,uni_v16000_o5_S,uni_v16000_o5_P\r\n0,2323.0,1.0,1.0,-5.990365018252916,-2.995182509126458,1.0,-5.991063389921887,-2.9955316949609436,1.0,-5.650819624290412,-2.825409812145206,1.0,-6.114520454747054,\n127272 results/word_table.csv\n1000\ndict_keys(['input', 'output', 'metadata_fold', 'metadata_chars', 'metadata_pieces_bpe_16k', 'metadata_pieces_unigram_16k', 'predict_bpe_order5_16k_total_logprob', 'predict_unigram_order5_16k_total_logprob', 'predict_bpe_order5_8k_total_logprob', 'predict_unigram_order5_8k_total_logprob'])", "stderr": "\nShell cwd was reset to /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [23] ASSISTANT · 2026-12-22 10:25:10 UTC

```
The per-symbol counts can be recovered as `S/P` from `word_table.csv`, so the stats stage can run on a 100-word subset. I'll write a small script that builds `mini_demo_data.json` from that table and checks the recovered counts are integers.
```

### [24] TOOL CALL — Write · 2026-12-22 10:25:10 UTC

```
File: /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/make_mini_demo_data.py

"""Build mini_demo_data.json: a curated 100-word subset of the word table produced by method.py.

Source: results/word_table.csv of the experiment (primary draw lm_A / tail_A, vocabularies 8000 and 16000,
order-5 character Kneser-Ney). Per word the table holds the tail count, the character length, the piece
count per tokenizer, the total log-probability S and the per-symbol log-probability P = S / counts.
The number of scored symbols `counts` is recovered as S / P (it is an integer: len(joined pieces) + 1).
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

SRC = Path("/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3/results/word_table.csv")
OUT = Path(__file__).resolve().parent / "mini_demo_data.json"
N_EXAMPLES = 100
SEED = 0
CONFIGS = [("bpe", 16000), ("uni", 16000), ("bpe", 8000), ("uni", 8000)]  # order 5 only

rows = []
with open(SRC, newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        rows.append(r)
print("word table rows:", len(rows), file=sys.stderr)

rng = np.random.default_rng(SEED)
pick = sorted(rng.choice(len(rows), size=N_EXAMPLES, replace=False).tolist())

examples = []
max_dev = 0.0
for i in pick:
    r = rows[i]
    ex = {
        "input": r["word"],
        "output": str(int(float(r["tail_A_count"]))),
        "metadata_fold": 1,
        "metadata_chars": int(float(r["chars"])),
    }
    for kind, vocab in CONFIGS:
        S = float(r[f"{kind}_v{vocab}_o5_S"])
        P = float(r[f"{kind}_v{vocab}_o5_P"])
        counts = S / P
        dev = abs(counts - round(counts))
        max_dev = max(max_dev, dev)
        tag = f"{kind}_{vocab // 1000}k"
        ex[f"metadata_pieces_{tag}"] = int(float(r[f"{kind}_v{vocab}_o5_pieces"]))
        ex[f"metadata_symbols_{tag}"] = int(round(counts))
        ex[f"predict_{tag}_order5_total_logprob"] = S
    examples.append(ex)

print("max |counts - round(counts)|:", max_dev, file=sys.stderr)
assert max_dev < 1e-6, "scored-symbol counts are not integers"

obj = {
    "datasets": [
        {
            "dataset": "wikitext103_tail_A_word_types_demo",
            "examples": examples,
        }
    ]
}
OUT.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", OUT, len(examples), "examples", file=sys.stderr)
```

### [25] TOOL RESULT — Write · 2026-12-22 10:25:10 UTC

```
{"type": "create", "filePath": "/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/make_mini_demo_data.py", "content": "\"\"\"Build mini_demo_data.json: a curated 100-word subset of the word table produced by method.py.\n\nSource: results/word_table.csv of the experiment (primary draw lm_A / tail_A, vocabularies 8000 and 16000,\norder-5 character Kneser-Ney). Per word the table holds the tail count, the character length, the piece\ncount per tokenizer, the total log-probability S and the per-symbol log-probability P = S / counts.\nThe number of scored symbols `counts` is recovered as S / P (it is an integer: len(joined pieces) + 1).\n\"\"\"\nimport csv\nimport json\nimport sys\nfrom pathlib import Path\n\nimport numpy as np\n\nSRC = Path(\"/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3/results/word_table.csv\")\nOUT = Path(__file__).resolve().parent / \"mini_demo_data.json\"\nN_EXAMPLES = 100\nSEED = 0\nCONFIGS = [(\"bpe\", 16000), (\"uni\", 16000), (\"bpe\", 8000), (\"uni\", 8000)]  # order 5 only\n\nrows = []\nwith open(SRC, newline=\"\", encoding=\"utf-8\") as f:\n    for r in csv.DictReader(f):\n        rows.append(r)\nprint(\"word table rows:\", len(rows), file=sys.stderr)\n\nrng = np.random.default_rng(SEED)\npick = sorted(rng.choice(len(rows), size=N_EXAMPLES, replace=False).tolist())\n\nexamples = []\nmax_dev = 0.0\nfor i in pick:\n    r = rows[i]\n    ex = {\n        \"input\": r[\"word\"],\n        \"output\": str(int(float(r[\"tail_A_count\"]))),\n        \"metadata_fold\": 1,\n        \"metadata_chars\": int(float(r[\"chars\"])),\n    }\n    for kind, vocab in CONFIGS:\n        S = float(r[f\"{kind}_v{vocab}_o5_S\"])\n        P = float(r[f\"{kind}_v{vocab}_o5_P\"])\n        counts = S / P\n        dev = abs(counts - round(counts))\n        max_dev = max(max_dev, dev)\n        tag = f\"{kind}_{vocab // 1000}k\"\n        ex[f\"metadata_pieces_{tag}\"] = int(float(r[f\"{kind}_v{vocab}_o5_pieces\"]))\n        ex[f\"metadata_symbols_{tag}\"] = int(round(counts))\n        ex[f\"predict_{tag}_order5_total_logprob\"] = S\n    examples.append(ex)\n\nprint(\"max |counts - round(counts)|:\", max_dev, file=sys.stderr)\nassert max_dev < 1e-6, \"scored-symbol counts are not integers\"\n\nobj = {\n    \"datasets\": [\n        {\n            \"dataset\": \"wikitext103_tail_A_word_types_demo\",\n            \"examples\": examples,\n        }\n    ]\n}\nOUT.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding=\"utf-8\")\nprint(\"wrote\", OUT, len(examples), \"examples\", file=sys.stderr)\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [26] TOOL CALL — Bash · 2026-12-22 10:25:14 UTC

```
Build the 100-word demo data file and check it:
timeout 300 python3 make_mini_demo_data.py && ls -la mini_demo_data.json && python3 -c "
import json; d=json.load(open('mini_demo_data.json')); e=d['datasets'][0]['examples']; print(len(e)); print(json.dumps(e[0])[:600])"
```

### [27] TOOL RESULT — Bash · 2026-12-22 10:25:14 UTC

```
{"stdout": "word table rows: 127271\nmax |counts - round(counts)|: 1.7763568394002505e-15\nwrote /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/mini_demo_data.json 100 examples\n-rw------- 1 s28023 s28023 65290 Dec 22 10:25 mini_demo_data.json\n100\n{\"input\": \"1080p\", \"output\": \"4\", \"metadata_fold\": 1, \"metadata_chars\": 5, \"metadata_pieces_bpe_16k\": 3, \"metadata_symbols_bpe_16k\": 8, \"predict_bpe_16k_order5_total_logprob\": -17.241220225793462, \"metadata_pieces_uni_16k\": 3, \"metadata_symbols_uni_16k\": 8, \"predict_uni_16k_order5_total_logprob\": -17.616716764160792, \"metadata_pieces_bpe_8k\": 3, \"metadata_symbols_bpe_8k\": 8, \"predict_bpe_8k_order5_total_logprob\": -17.39628616766826, \"metadata_pieces_uni_8k\": 3, \"metadata_symbols_uni_8k\": 8, \"predict_uni_8k_order5_total_logprob\": -17.372068836587516}", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [28] ASSISTANT · 2026-12-22 10:25:22 UTC

```
The demo table is built: 100 words, all 4 tokenizer-vocab configs, and integer symbol counts. Per the pasted rules, all reader-facing prose goes through the `writer` subagent. I'll brief it now for the setup and section text, and write the code cells in parallel.
```

### [29] TOOL CALL — Agent · 2026-12-22 10:25:22 UTC

```
{'subagent_type': 'writer', 'description': 'Write notebook intro markdown cells', 'prompt': 'You are writing reader-facing markdown for a Jupyter demo notebook. Return ONLY a JSON object (no code fence, no commentary) with these keys, each value a markdown string: "title" (cell 1), "install" (intro to the install cell), "imports" (intro to the imports and figure style), "data" (intro to the data loading), "config" (intro to the config cell), "helpers" (intro to the statistics helper functions), "load_table" (intro to loading the word table into per-configuration arrays), "run_stats" (intro to running the statistics), "results" (intro to the results table and plot). Keep each to 2-6 sentences, plain and precise, no hype, no numbers (results are not known yet).\n\nFACTS to get right:\n- Artifact: "Tokenizer choice and word frequency prediction in a character n-gram model". Question: does the choice of tokenizer (BPE vs unigram) change how well a small character-level 5-gram Kneser-Ney model scores English word types against their log frequency in held-out text? Measure: Spearman correlation between model score and log tail count, per tokenizer; d = BPE rho minus unigram rho (negative d means unigram predicts frequency better). Controls: partial Spearman (controlling for piece count and word length), per-symbol score (score divided by number of scored symbols), piece-count-stratified Spearman. Vocabularies 8000 and 16000. Paired bootstrap CIs over word types, label-permutation placebo.\n- The full study was run on WikiText-103 raw text (about 1,164 articles per language model slice, held-out tail slices), CPU only. The full pipeline has two stages: "build" (train BPE and unigram tokenizers, fit the KN model, score every word type; hours-long relative to this notebook) and "stats" (statistics, bootstrap, placebo, verdict).\n- THIS NOTEBOOK runs ONLY the stats stage, on a curated subset of 100 word types drawn at random (seed 0) from the primary draw\'s word table. Its data is mini_demo_data.json, loaded from a GitHub URL with a local fallback. The subset is 100 word types, so its estimates are noisy and will not reproduce the full-study numbers; that is the point of the demo, not a result.\n- Not run in the notebook: the build stage (tokenizer training and KN scoring on the corpus), the preregistration hash check, the replicate-draw verdict (needs the other data draws), the test-split and whole-word reference checks.\n- Install cell: installs numpy, scipy, tokenizers, matplotlib at the exact versions Colab pre-installs; on Colab these are skipped because Colab already has them.\n- Config cell: N_BOOT (paired bootstrap resamples), N_PLACEBO (label permutations), DELTA_MIN (0.02 threshold), WORKERS. Start small; the notebook scales them up.\n- Figure style: a fixed serif style with a shared colour palette, paste-verbatim from the run\'s style.\n\nAudience: a researcher reviewing the work who has not seen the code. Write in English, use "the notebook", "the demo", "word types". Do not use the word "delve". Do not invent numbers.'}
```

### [30] SYSTEM-USER prompt · 2026-12-22 10:25:24 UTC

```
You are writing reader-facing markdown for a Jupyter demo notebook. Return ONLY a JSON object (no code fence, no commentary) with these keys, each value a markdown string: "title" (cell 1), "install" (intro to the install cell), "imports" (intro to the imports and figure style), "data" (intro to the data loading), "config" (intro to the config cell), "helpers" (intro to the statistics helper functions), "load_table" (intro to loading the word table into per-configuration arrays), "run_stats" (intro to running the statistics), "results" (intro to the results table and plot). Keep each to 2-6 sentences, plain and precise, no hype, no numbers (results are not known yet).

FACTS to get right:
- Artifact: "Tokenizer choice and word frequency prediction in a character n-gram model". Question: does the choice of tokenizer (BPE vs unigram) change how well a small character-level 5-gram Kneser-Ney model scores English word types against their log frequency in held-out text? Measure: Spearman correlation between model score and log tail count, per tokenizer; d = BPE rho minus unigram rho (negative d means unigram predicts frequency better). Controls: partial Spearman (controlling for piece count and word length), per-symbol score (score divided by number of scored symbols), piece-count-stratified Spearman. Vocabularies 8000 and 16000. Paired bootstrap CIs over word types, label-permutation placebo.
- The full study was run on WikiText-103 raw text (about 1,164 articles per language model slice, held-out tail slices), CPU only. The full pipeline has two stages: "build" (train BPE and unigram tokenizers, fit the KN model, score every word type; hours-long relative to this notebook) and "stats" (statistics, bootstrap, placebo, verdict).
- THIS NOTEBOOK runs ONLY the stats stage, on a curated subset of 100 word types drawn at random (seed 0) from the primary draw's word table. Its data is mini_demo_data.json, loaded from a GitHub URL with a local fallback. The subset is 100 word types, so its estimates are noisy and will not reproduce the full-study numbers; that is the point of the demo, not a result.
- Not run in the notebook: the build stage (tokenizer training and KN scoring on the corpus), the preregistration hash check, the replicate-draw verdict (needs the other data draws), the test-split and whole-word reference checks.
- Install cell: installs numpy, scipy, tokenizers, matplotlib at the exact versions Colab pre-installs; on Colab these are skipped because Colab already has them.
- Config cell: N_BOOT (paired bootstrap resamples), N_PLACEBO (label permutations), DELTA_MIN (0.02 threshold), WORKERS. Start small; the notebook scales them up.
- Figure style: a fixed serif style with a shared colour palette, paste-verbatim from the run's style.

Audience: a researcher reviewing the work who has not seen the code. Write in English, use "the notebook", "the demo", "word types". Do not use the word "delve". Do not invent numbers.
```

### [31] TOOL CALL — Read · 2026-12-22 10:25:24 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md
```

### [32] TOOL RESULT — Read · 2026-12-22 10:25:24 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md", "content": "# Writing rules for every text this skill writes\n\nRead this file first, before writing or revising anything. These rules win over every other\ninstruction in this skill and in any brief: where one of them differs from the page budget, a\nword count, an example or a habit of the field, the rule here is followed. A rule marked\n\"abstract only\" applies to an abstract alone, and \"body text\" to introductions and sections.\nA \"Not this / This\" line under a rule is that rule's example. Most are the owner's own\ncorrections to a draft; the rest were written to illustrate the rule.\n\nWhere a rule in the first part differs from one in the second, the first part wins.\n\n## Part 1: how to write\n\n- Abstract only: an abstract states only the key result numbers. No confidence intervals,\n  p-values, kappas, artifact ids or secondary statistics; they belong in the body. Where the\n  spread matters, say it in a few words of text, not in interval brackets.\n- Use the field's own vocabulary. Check how papers of the same field write, build a word list\n  from them and keep to it; a word not on the list is looked up in those papers first (\"what do\n  similar papers use\"). Never use these words, whatever the field: delve, foster, testament,\n  tapestry, profound, paramount, pivotal, synergy, seamless, holistic, overarching, moreover,\n  inherently. Claude's other habitual words (intricate, showcase and the like) are out unless\n  papers of the field use them.\n- Plain and concise; no jargon. Avoid phrases such as \"marginalise out\". Write \"about\", not the\n  approximately-equal sign. Name the specific noun the first time, not a vague one. Avoid pompous\n  words, fluff and exaggeration. Present scientific and technical claims factually and logically.\n  - Not this: \"design choices\" with no explanation / This: say which design choices\n- No invented shorthand. Use the field's or the course's own words, not labels coined to save\n  space (\"stop test\", \"round\", \"end state\").\n- An abbreviation's letters follow its words, in that order, and the words are spelled out where\n  the abbreviation is introduced.\n  - Not this: \"models\" / This: \"Large Language Models (LLMs)\" at first use\n- No em dashes. Avoid LLM-specific characters such as \"—\". No \"X settles it\". No sentence that\n  sets a point up and gives it after a colon. Write two plain sentences, or join them with \"as\"\n  or \"so\".\n  - Not this: \"The probe has one weakness: it ignores word order.\" / This: \"The probe ignores word order, so it cannot separate these two inputs.\"\n- Avoid LLM-style prose: no colon reveals, no \"we call this ...\" to stage a reveal or relabel a\n  named thing, no runs of short punchy sentences, no tidy triads; no semicolons; split a long\n  sentence into two, with a connector, but do not break it into fragments; old information\n  before new, so each sentence links to the end of the one before.\n- One term per concept, defined in the sentence that first needs it, a term the paper coins\n  marked as such, no new term the paper does not need, and one language for one thing\n  everywhere.\n- Numbers are few, rounded and motivated; every claim keeps the scope of its source and carries\n  its qualifier (the condition a result holds under, stated beside the claim); no vague praise,\n  no comparative without its reference point, no \"this\" without a noun.\n- Writing goes one sentence at a time, each considered before the next, with the sentence's job,\n  the numbers it may state and what the reader already knows in front of the writer. Little\n  thinking per sentence means the brief gave too little to think about.\n- After a problem, say why it matters. A problem sentence is followed by the \"so what\".\n- To shorten, delete what the brief does not need; do not compress what stays. Delete a sentence\n  with no consequence, and maths the reader does not need.\n- Headings are short; a research-question heading is the question itself; the lowest level is\n  the paragraph's point.\n- Abstract only: open with the subject of the story and what it does, in the wide opening that\n  the rule below on the opening sentence describes; never with technical background or a\n  definition of the method.\n- Abstract only: order it as mechanism, stakes, open problem, approach, payoff, and say in one\n  sentence how the project will solve the problem. Keep capability claims and examples (a\n  theorem-proving example, how LLMs became more capable) out of the abstract; they go in the\n  introduction.\n- State a gap with \"However, none of these works ...\" only when the works were named in the\n  sentences just before it; \"these works\" must point at cited or named studies. Without them,\n  tie the gap to the prior-work sentence with \"therefore\" (\"It therefore remains unclear how\n  ...\"). Use \"However\" once, in the last sentence only. Ask \"how\" questions, never \"which\" or\n  \"whether\", also for the sub-questions.\n  - Not this: \"which\" for a research question / This: \"how\", for all of them\n- The opening sentence starts wide. It sets the context: the broad area and the problem a reader\n  from another field already recognises. It carries no technique, method name or mechanism. It\n  is short and plain: one idea, no \"by ...ing\" chain, no term that needs explaining. The\n  specific technique arrives in the second or third sentence, in plain words when it first\n  appears; a mechanism such as \"orthogonalising weights against a refusal direction\" does not\n  belong in an opening at all.\n- Write in a natural, human-driven academic and professional tone. It must be highly readable and\n  scannable for exhausted expert reviewers.\n- Strictly use sentence case for all titles, headings, and subheadings (e.g., \"Methodology for\n  agentic behavior modeling\" NOT \"Methodology For Agentic Behavior Modeling\"). Capitalize only the\n  first word and proper nouns.\n- Use 'we' sparingly. It is fine where the authors act ('We propose', 'We aim to test', 'We\n  release') and where the paper defines a term it coins ('We call this X'), never as filler\n  ('we can see', 'we note that').\n\n## Part 2: what an abstract and a section hold\n\n- [P1, abstract only] Length band: 90 to 180 words, 4 to 9 sentences, one paragraph. The band\n  covers a paper abstract too.\n- [P3, abstract only] State the state of the evidence with its limit built in, and the gap as\n  what stays open: \"leaving open how ...\", \"remains unclear how ...\". Never \"little attention\n  has been paid\".\n- [P7, abstract only] A results abstract has two to five numbers: the headline effect and the\n  one that limits it. This puts a count on the stated rule that an abstract gives only key\n  numbers.\n- [P8, all writing] Each number carries its comparator and unit; never a bare change. Every claim\n  of being \"better\", \"faster\" or \"next-generation\" is immediately followed by a targeted,\n  measurable baseline or a specific methodological approach.\n  - Not this: \"accuracy improves by 12%\" / This: \"accuracy rises from 61% to 73% on the same test set\"\n- [P9, abstract only] A term the paper coined stays out of the abstract unless the same sentence\n  defines it; describe the measure instead.\n- [P10, abstract only] At most one parenthesis, and only to define a term.\n- [P11, all writing] Hedge by scope in the noun phrase, not by modals: no may, might, could,\n  potentially, seems. At most one hedge verb (\"aim to\").\n  - Not this: \"the method may improve robustness\" / This: \"the method improves robustness in two of the four settings\"\n- [P12, all writing] Say a null in one clause with its consequence.\n- [P13, all writing] Tense follows status: present for what is known and what the project does,\n  past for pilots and results, future for deliverables.\n- [P14, all writing] Sentences: mean 18 to 24 words, none over 30. A longer sentence is split into\n  two linked sentences, not fragments, and not a run of short ones.\n- [P15, all writing] Plain verbs: run, keep, show, carry out, fill, release, study; not\n  leverage, facilitate, underscore, showcase.\n  - Not this: \"leverage the results\", \"showcase the gains\" / This: \"use the results\", \"show the gains\"\n- [P16, all writing] Lists of three are parallel in form (all -ing phrases, or all noun\n  phrases), and a colon only introduces a list.\n- [P17, abstract only] Connectors name the move and are rare: therefore for entailment, so for\n  consequence, but for contrast. No Moreover, Furthermore, Notably.\n  - Not this: \"Moreover, the effect holds across seeds.\" / This: \"The effect holds across seeds.\"\n- [P18, abstract only] Name benchmarks, tools and models by name and do not explain them in the\n  abstract.\n- [P20, body text] The introduction opens with the field in numbers: two to four cited findings,\n  each with its comparator, ending on what is left unsettled.\n- [P23, all writing] Rewrite what cannot be read in one pass. Odd collocations (\"carries over\n  across\", \"happen to AI scientists\", \"add less on\") are replaced by the plain verb a reader\n  expects.\n- [P24, all writing] Replace vague strength words (\"crucial\", \"stronger\", \"interpretable\",\n  \"improves lives\") with what changes for the reader.\n- [P26, all writing] A proposal's text is plain; a report may use the field's technical terms.\n", "numLines": 125, "startLine": 1, "totalLines": 125}}
```

### [33] TOOL RESULT — Agent · 2026-12-22 10:26:32 UTC

```
{"status": "completed", "prompt": "You are writing reader-facing markdown for a Jupyter demo notebook. Return ONLY a JSON object (no code fence, no commentary) with these keys, each value a markdown string: \"title\" (cell 1), \"install\" (intro to the install cell), \"imports\" (intro to the imports and figure style), \"data\" (intro to the data loading), \"config\" (intro to the config cell), \"helpers\" (intro to the statistics helper functions), \"load_table\" (intro to loading the word table into per-configuration arrays), \"run_stats\" (intro to running the statistics), \"results\" (intro to the results table and plot). Keep each to 2-6 sentences, plain and precise, no hype, no numbers (results are not known yet).\n\nFACTS to get right:\n- Artifact: \"Tokenizer choice and word frequency prediction in a character n-gram model\". Question: does the choice of tokenizer (BPE vs unigram) change how well a small character-level 5-gram Kneser-Ney model scores English word types against their log frequency in held-out text? Measure: Spearman correlation between model score and log tail count, per tokenizer; d = BPE rho minus unigram rho (negative d means unigram predicts frequency better). Controls: partial Spearman (controlling for piece count and word length), per-symbol score (score divided by number of scored symbols), piece-count-stratified Spearman. Vocabularies 8000 and 16000. Paired bootstrap CIs over word types, label-permutation placebo.\n- The full study was run on WikiText-103 raw text (about 1,164 articles per language model slice, held-out tail slices), CPU only. The full pipeline has two stages: \"build\" (train BPE and unigram tokenizers, fit the KN model, score every word type; hours-long relative to this notebook) and \"stats\" (statistics, bootstrap, placebo, verdict).\n- THIS NOTEBOOK runs ONLY the stats stage, on a curated subset of 100 word types drawn at random (seed 0) from the primary draw's word table. Its data is mini_demo_data.json, loaded from a GitHub URL with a local fallback. The subset is 100 word types, so its estimates are noisy and will not reproduce the full-study numbers; that is the point of the demo, not a result.\n- Not run in the notebook: the build stage (tokenizer training and KN scoring on the corpus), the preregistration hash check, the replicate-draw verdict (needs the other data draws), the test-split and whole-word reference checks.\n- Install cell: installs numpy, scipy, tokenizers, matplotlib at the exact versions Colab pre-installs; on Colab these are skipped because Colab already has them.\n- Config cell: N_BOOT (paired bootstrap resamples), N_PLACEBO (label permutations), DELTA_MIN (0.02 threshold), WORKERS. Start small; the notebook scales them up.\n- Figure style: a fixed serif style with a shared colour palette, paste-verbatim from the run's style.\n\nAudience: a researcher reviewing the work who has not seen the code. Write in English, use \"the notebook\", \"the demo\", \"word types\". Do not use the word \"delve\". Do not invent numbers.", "agentId": "ade9ad24413f06300", "agentType": "writer", "toolsUsed": ["Read"], "harnessNoteCount": 0, "harnessTailCount": 0, "adviceNotes": [], "harnessSectionHash": "42d9b4204ac7d323", "content": [{"type": "text", "text": "{\"title\":\"# Tokenizer choice and word frequency prediction in a character n-gram model\\n\\n**Demo notebook** (stats stage only, 100-word-type subset)\",\"install\":\"The cell below installs numpy, scipy, tokenizers, and matplotlib at the exact versions Colab pre-installs. On Colab the installs are skipped because the packages are already present.\",\"imports\":\"The next cell loads the analysis libraries and sets a fixed serif figure style with a shared colour palette. Every plot in the notebook uses this style so that figures are visually consistent.\",\"data\":\"The notebook loads `mini_demo_data.json`, a curated subset of 100 word types drawn at random (seed 0) from the primary draw's word table. It first tries a GitHub URL, then falls back to a local copy. Because the subset is small, its estimates are noisy and will not reproduce the full-study numbers.\",\"config\":\"This cell sets four constants that control the statistical runs: `N_BOOT` (paired bootstrap resamples), `N_PLACEBO` (label permutations), `DELTA_MIN` (the 0.02 threshold), and `WORKERS` (parallel processes). The notebook starts with small values and scales them up in later cells.\",\"helpers\":\"The functions below compute the statistics reported in the results table. They cover Spearman and partial Spearman correlations, per-symbol score normalization, piece-count-stratified correlation, paired bootstrap confidence intervals, and a label-permutation placebo. The partial correlations control for piece count and word length, and the per-symbol score divides the raw score by the number of scored symbols.\",\"load_table\":\"This cell reads the word table from the loaded JSON and splits it into per-configuration arrays. Each configuration pairs a tokenizer (BPE or unigram) with a vocabulary size. Each array holds the model score, log tail count, piece count, word length, and number of scored symbols for every word type in the subset.\",\"run_stats\":\"The cell below runs the full statistics stage on the 100-word-type subset. It computes Spearman correlations between model score and log tail count for each tokenizer and the difference d, defined as BPE rho minus unigram rho. A negative d means the unigram tokenizer predicts word frequency better than BPE. The cell also computes partial correlations, per-symbol scores, stratified correlations, bootstrap confidence intervals, and the label-permutation placebo.\",\"results\":\"The final cell prints a summary table of correlations, differences, and confidence intervals. It also draws a figure comparing BPE and unigram configurations across vocabulary sizes. Because the demo runs on only 100 word types, the intervals are wide and the point estimates are noisy. The full study runs the same code on the complete word table to produce the reported numbers.\"}"}], "resolvedModel": "claude-opus-4-6[1m]", "totalDurationMs": 71072, "totalTokens": 13296, "totalToolUseCount": 1, "usage": {"output_tokens_details": {"thinking_tokens": 3211}, "input_tokens": 1, "cache_creation_input_tokens": 4128, "cache_read_input_tokens": 5312, "output_tokens": 3855, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 0, "ephemeral_5m_input_tokens": 4128}, "inference_geo": "global", "iterations": [{"input_tokens": 1, "output_tokens": 3855, "cache_read_input_tokens": 5312, "cache_creation_input_tokens": 4128, "cache_creation": {"ephemeral_5m_input_tokens": 4128, "ephemeral_1h_input_tokens": 0}, "type": "message"}], "speed": "standard", "fallback_credit": null}, "toolStats": {"readCount": 1, "searchCount": 0, "bashCount": 0, "editFileCount": 0, "linesAdded": 0, "linesRemoved": 0, "otherToolCount": 0}, "canContinueAgent": true}
```

### [34] ASSISTANT · 2026-12-22 10:26:32 UTC

```
{"title":"# Tokenizer choice and word frequency prediction in a character n-gram model\n\n**Demo notebook** (stats stage only, 100-word-type subset)","install":"The cell below installs numpy, scipy, tokenizers, and matplotlib at the exact versions Colab pre-installs. On Colab the installs are skipped because the packages are already present.","imports":"The next cell loads the analysis libraries and sets a fixed serif figure style with a shared colour palette. Every plot in the notebook uses this style so that figures are visually consistent.","data":"The notebook loads `mini_demo_data.json`, a curated subset of 100 word types drawn at random (seed 0) from the primary draw's word table. It first tries a GitHub URL, then falls back to a local copy. Because the subset is small, its estimates are noisy and will not reproduce the full-study numbers.","config":"This cell sets four constants that control the statistical runs: `N_BOOT` (paired bootstrap resamples), `N_PLACEBO` (label permutations), `DELTA_MIN` (the 0.02 threshold), and `WORKERS` (parallel processes). The notebook starts with small values and scales them up in later cells.","helpers":"The functions below compute the statistics reported in the results table. They cover Spearman and partial Spearman correlations, per-symbol score normalization, piece-count-stratified correlation, paired bootstrap confidence intervals, and a label-permutation placebo. The partial correlations control for piece count and word length, and the per-symbol score divides the raw score by the number of scored symbols.","load_table":"This cell reads the word table from the loaded JSON and splits it into per-configuration arrays. Each configuration pairs a tokenizer (BPE or unigram) with a vocabulary size. Each array holds the model score, log tail count, piece count, word length, and number of scored symbols for every word type in the subset.","run_stats":"The cell below runs the full statistics stage on the 100-word-type subset. It computes Spearman correlations between model score and log tail count for each tokenizer and the difference d, defined as BPE rho minus unigram rho. A negative d means the unigram tokenizer predicts word frequency better than BPE. The cell also computes partial correlations, per-symbol scores, stratified correlations, bootstrap confidence intervals, and the label-permutation placebo.","results":"The final cell prints a summary table of correlations, differences, and confidence intervals. It also draws a figure comparing BPE and unigram configurations across vocabulary sizes. Because the demo runs on only 100 word types, the intervals are wide and the point estimates are noisy. The full study runs the same code on the complete word table to produce the reported numbers."}
```

### [35] ASSISTANT · 2026-12-22 10:27:00 UTC

```
The writer returned the setup and section text. One sentence in its `results` cell overstates the link to the full study, so I'll ask for a correction when I send the final prose. Next I'll assemble the notebook. The code cells are copied from `method.py` with only the minimal changes: `__file__` replaced by `Path.cwd()`, the file-based loaders replaced by the table loader, and the bootstrap/placebo jobs taking the config directly.
```

### [36] TOOL CALL — Bash · 2026-12-22 10:27:00 UTC

```
Check scratch directory and uv availability:
mkdir -p "$TMPDIR/nbbuild" 2>/dev/null; echo "$TMPDIR"; ls /tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad 2>&1 | head; which uv; uv --version
```

### [37] TOOL RESULT — Bash · 2026-12-22 10:27:00 UTC

```
{"stdout": "/tmp/\n/usr/bin/uv\nuv 0.6.14", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [38] TOOL CALL — Bash · 2026-12-22 10:27:02 UTC

```
Create scratchpad directory:
mkdir -p /tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad && echo ok
```

### [39] TOOL RESULT — Bash · 2026-12-22 10:27:02 UTC

```
{"stdout": "ok", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [40] ASSISTANT · 2026-12-22 10:27:06 UTC

```
Scratch space is ready. I'll save the writer's returned text verbatim as the prose source, then write the notebook builder.
```

### [41] TOOL CALL — Write · 2026-12-22 10:27:06 UTC

```
File: /tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad/prose.json

{
"title": "# Tokenizer choice and word frequency prediction in a character n-gram model\n\n**Demo notebook** (stats stage only, 100-word-type subset)",
"install": "The cell below installs numpy, scipy, tokenizers, and matplotlib at the exact versions Colab pre-installs. On Colab the installs are skipped because the packages are already present.",
"imports": "The next cell loads the analysis libraries and sets a fixed serif figure style with a shared colour palette. Every plot in the notebook uses this style so that figures are visually consistent.",
"data": "The notebook loads `mini_demo_data.json`, a curated subset of 100 word types drawn at random (seed 0) from the primary draw's word table. It first tries a GitHub URL, then falls back to a local copy. Because the subset is small, its estimates are noisy and will not reproduce the full-study numbers.",
"config": "This cell sets four constants that control the statistical runs: `N_BOOT` (paired bootstrap resamples), `N_PLACEBO` (label permutations), `DELTA_MIN` (the 0.02 threshold), and `WORKERS` (parallel processes). The notebook starts with small values and scales them up in later cells.",
"helpers": "The functions below compute the statistics reported in the results table. They cover Spearman and partial Spearman correlations, per-symbol score normalization, piece-count-stratified correlation, paired bootstrap confidence intervals, and a label-permutation placebo. The partial correlations control for piece count and word length, and the per-symbol score divides the raw score by the number of scored symbols.",
"load_table": "This cell reads the word table from the loaded JSON and splits it into per-configuration arrays. Each configuration pairs a tokenizer (BPE or unigram) with a vocabulary size. Each array holds the model score, log tail count, piece count, word length, and number of scored symbols for every word type in the subset.",
"run_stats": "The cell below runs the full statistics stage on the 100-word-type subset. It computes Spearman correlations between model score and log tail count for each tokenizer and the difference d, defined as BPE rho minus unigram rho. A negative d means the unigram tokenizer predicts word frequency better than BPE. The cell also computes partial correlations, per-symbol scores, stratified correlations, bootstrap confidence intervals, and the label-permutation placebo.",
"results": "The final cell prints a summary table of correlations, differences, and confidence intervals. It also draws a figure comparing BPE and unigram configurations across vocabulary sizes. Because the demo runs on only 100 word types, the intervals are wide and the point estimates are noisy. The full study runs the same code on the complete word table to produce the reported numbers."
}
```

### [42] TOOL RESULT — Write · 2026-12-22 10:27:06 UTC

```
{"type": "create", "filePath": "/tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad/prose.json", "content": "{\n\"title\": \"# Tokenizer choice and word frequency prediction in a character n-gram model\\n\\n**Demo notebook** (stats stage only, 100-word-type subset)\",\n\"install\": \"The cell below installs numpy, scipy, tokenizers, and matplotlib at the exact versions Colab pre-installs. On Colab the installs are skipped because the packages are already present.\",\n\"imports\": \"The next cell loads the analysis libraries and sets a fixed serif figure style with a shared colour palette. Every plot in the notebook uses this style so that figures are visually consistent.\",\n\"data\": \"The notebook loads `mini_demo_data.json`, a curated subset of 100 word types drawn at random (seed 0) from the primary draw's word table. It first tries a GitHub URL, then falls back to a local copy. Because the subset is small, its estimates are noisy and will not reproduce the full-study numbers.\",\n\"config\": \"This cell sets four constants that control the statistical runs: `N_BOOT` (paired bootstrap resamples), `N_PLACEBO` (label permutations), `DELTA_MIN` (the 0.02 threshold), and `WORKERS` (parallel processes). The notebook starts with small values and scales them up in later cells.\",\n\"helpers\": \"The functions below compute the statistics reported in the results table. They cover Spearman and partial Spearman correlations, per-symbol score normalization, piece-count-stratified correlation, paired bootstrap confidence intervals, and a label-permutation placebo. The partial correlations control for piece count and word length, and the per-symbol score divides the raw score by the number of scored symbols.\",\n\"load_table\": \"This cell reads the word table from the loaded JSON and splits it into per-configuration arrays. Each configuration pairs a tokenizer (BPE or unigram) with a vocabulary size. Each array holds the model score, log tail count, piece count, word length, and number of scored symbols for every word type in the subset.\",\n\"run_stats\": \"The cell below runs the full statistics stage on the 100-word-type subset. It computes Spearman correlations between model score and log tail count for each tokenizer and the difference d, defined as BPE rho minus unigram rho. A negative d means the unigram tokenizer predicts word frequency better than BPE. The cell also computes partial correlations, per-symbol scores, stratified correlations, bootstrap confidence intervals, and the label-permutation placebo.\",\n\"results\": \"The final cell prints a summary table of correlations, differences, and confidence intervals. It also draws a figure comparing BPE and unigram configurations across vocabulary sizes. Because the demo runs on only 100 word types, the intervals are wide and the point estimates are noisy. The full study runs the same code on the complete word table to produce the reported numbers.\"\n}\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [43] ASSISTANT · 2026-12-22 10:27:25 UTC

```
Next is the builder. It assembles the code cells from the original functions and writes the `.ipynb`.
```

### [44] TOOL CALL — Write · 2026-12-22 10:27:25 UTC

```
File: /tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad/build_nb.py

"""Assemble code_demo.ipynb from prose.json (writer text) and the code cells below."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = Path("/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR")
prose = json.loads((HERE / "prose.json").read_text(encoding="utf-8"))

INSTALL = '''import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])

# Core packages (pre-installed on Colab, install locally to match Colab env)
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'scipy==1.16.3', 'tokenizers==0.22.2', 'matplotlib==3.10.0')
'''

IMPORTS = '''import argparse, gc, hashlib, json, math, re, sys, time
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.stats import rankdata
from tokenizers import Tokenizer, models, pre_tokenizers, trainers

# Notebook adaptation: the script used __file__; a notebook has no __file__, so the working directory is used.
ROOT = Path.cwd()
UNK = "[UNK]"
DELTA_MIN = 0.02


def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)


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
'''

DATA_HELPER = '''GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-2/experiment-3/demo/mini_demo_data.json"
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
'''

LOAD = '''data = load_data()
print("word types in demo subset:", len(data["datasets"][0]["examples"]))
'''

CONFIG = '''# Start at small values; the scaling cells raise them. Original full-run values in comments.
N_BOOT = 20         # paired bootstrap resamples over word types (original: 2000)
N_PLACEBO = 5       # label permutations for the placebo (original: 200)
WORKERS = 2         # parallel processes for the statistics (original: 2)
'''

HELPERS = '''def pearson(a, b):
    a = a - a.mean()
    b = b - b.mean()
    den = math.sqrt(float((a * a).sum()) * float((b * b).sum()))
    return float((a * b).sum() / den) if den > 0 else float("nan")


def spearman(a, b):
    return pearson(rankdata(a), rankdata(b))


def make_bins(piece, min_types=200):
    """Piece-count strata: consecutive piece-count values pooled until at least min_types types;
    a trailing bin with fewer types is merged into the previous one. Fixed from the full sample."""
    vals, cnts = np.unique(piece, return_counts=True)
    bin_of_val = {}
    b, acc, cur = 0, 0, []
    for v, c in zip(vals, cnts):
        cur.append(v); acc += c
        if acc >= min_types:
            for u in cur:
                bin_of_val[u] = b
            b += 1; acc = 0; cur = []
    if cur:
        if b == 0:
            for u in cur:
                bin_of_val[u] = 0
            b = 1
        else:
            for u in cur:
                bin_of_val[u] = b - 1
    bins = np.array([bin_of_val[v] for v in piece], dtype=np.int64)
    return bins, b


def tok_stats(S, P, piece, L, y, bins, nb):
    """Six statistics for one tokenizer: Spearman, partial Spearman (controls piece count and
    length) and piece-count-stratified Spearman, each for total and per-symbol score."""
    n = len(y)
    rY = rankdata(y)
    rL = rankdata(L)
    rP = rankdata(piece)
    X = np.column_stack([np.ones(n), rP, rL])
    if np.linalg.matrix_rank(X) < 3:
        X = X[:, :2]
    coefY = np.linalg.lstsq(X, rY, rcond=None)[0]
    resY = rY - X @ coefY
    out = {}
    for name, v in [("total", S), ("per", P)]:
        rv = rankdata(v)
        out["rho_" + name] = pearson(rv, rY)
        coef = np.linalg.lstsq(X, rv, rcond=None)[0]
        out["partial_" + name] = pearson(rv - X @ coef, resY)
        num, den = 0.0, 0
        for bi in range(nb):
            m = bins == bi
            nbk = int(m.sum())
            if nbk < 3:
                continue
            r = pearson(rankdata(v[m]), rankdata(y[m]))
            if math.isfinite(r):
                num += nbk * r
                den += nbk
        out["strat_" + name] = num / den if den > 0 else float("nan")
    return out


def stats_both(cfg, idx=None, y=None):
    """Statistics for both tokenizers on the full sample, or on resample idx, with optional permuted y."""
    yy = cfg["y"] if y is None else y
    L = cfg["length"]
    if idx is not None:
        yy = yy[idx]; L = L[idx]
    out = {}
    for kind in ["bpe", "uni"]:
        t = cfg[kind]
        if idx is None:
            out[kind] = tok_stats(t["S"], t["P"], t["piece"], L, yy, t["bins"], t["nb"])
        else:
            out[kind] = tok_stats(t["S"][idx], t["P"][idx], t["piece"][idx], L, yy,
                                  t["bins"][idx], t["nb"])
    return out


def d_vector(st):
    return np.array([st["bpe"][q] - st["uni"][q] for q in [
        "rho_total", "rho_per", "partial_total", "partial_per", "strat_total", "strat_per"]])


DNAMES = ["rho_total", "rho_per", "partial_total", "partial_per", "strat_total", "strat_per"]


def pct_ci(x):
    x = x[np.isfinite(x)]
    return [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]


def ci_excludes_zero(ci):
    return ci[0] > 0 or ci[1] < 0
'''

LOAD_TABLE = '''def load_config(examples, vocab_k, order=5):
    """Same arrays as load_config(npz_path, order) in method.py, built from the demo table.
    The table stores the total log-probability S and the number of scored symbols, so P = S / counts."""
    cfg = dict(y=np.log(np.array([float(e["output"]) for e in examples], dtype=np.float64)),
               length=np.array([float(e["metadata_chars"]) for e in examples], dtype=np.float64),
               words=np.array([e["input"] for e in examples]))
    for kind in ["bpe", "uni"]:
        tag = f"{kind}_{vocab_k}k"
        S = np.array([e[f"predict_{tag}_order{order}_total_logprob"] for e in examples], dtype=np.float64)
        counts = np.array([e[f"metadata_symbols_{tag}"] for e in examples], dtype=np.float64)
        piece = np.array([e[f"metadata_pieces_{tag}"] for e in examples], dtype=np.float64)
        bins, nb = make_bins(piece)
        cfg[kind] = dict(S=S, P=S / counts, piece=piece, bins=bins, nb=nb)
    return cfg
'''

JOBS = '''def bootstrap_job(cfg, seed, B):
    rng = np.random.default_rng(seed)
    n = len(cfg["y"])
    boots = np.empty((B, len(DNAMES)))
    for b in range(B):
        idx = rng.integers(0, n, n)
        boots[b] = d_vector(stats_both(cfg, idx=idx))
    return boots


def placebo_job(cfg, seed, K):
    rng = np.random.default_rng(seed)
    d = np.empty((K, len(DNAMES)))
    for k in range(K):
        yp = rng.permutation(cfg["y"])
        d[k] = d_vector(stats_both(cfg, y=yp))
    return d


def config_job(args):
    cfg, vocab, seed, B, K = args
    t0 = time.time()
    point = stats_both(cfg)
    d_point = d_vector(point)
    boots = bootstrap_job(cfg, seed, B)
    plac = placebo_job(cfg, seed + 7, K)
    res = dict(vocab=vocab, n_types=int(len(cfg["y"])),
               piece_mean={k: float(cfg[k]["piece"].mean()) for k in ["bpe", "uni"]},
               stats={k: point[k] for k in point}, d={}, d_ci={}, d_boot_se={}, placebo={}, placebo_ci={},
               placebo_contains_zero={}, seconds=round(time.time() - t0, 1))
    for i, q in enumerate(DNAMES):
        res["d"][q] = float(d_point[i])
        res["d_ci"][q] = pct_ci(boots[:, i])
        res["d_boot_se"][q] = float(np.std(boots[:, i]))
        res["placebo"][q] = float(np.mean(plac[:, i]))
        pc = pct_ci(plac[:, i])
        res["placebo_ci"][q] = pc
        res["placebo_contains_zero"][q] = not ci_excludes_zero(pc)
    return res
'''

RUN = '''# The preregistration hash check and the replicate-draw verdict are not part of this demo:
# the demo table holds one draw, and the hash check needs the preregistration file.
VOCABS = [8000, 16000]   # both vocabularies, as in the study
ORDER = 5                # the demo table holds order 5 only
examples = data["datasets"][0]["examples"]
jobs, keys = [], []
for vocab in VOCABS:
    seed = 20260 + 10 * VOCABS.index(vocab) + ORDER
    cfg = load_config(examples, vocab // 1000, ORDER)
    jobs.append((cfg, vocab, seed, N_BOOT, N_PLACEBO))
    keys.append(f"v{vocab}_o{ORDER}")
log(f"stats: {len(jobs)} configs, bootstrap B={N_BOOT}, placebo K={N_PLACEBO}, workers={WORKERS}")
with Pool(WORKERS) as pool:
    results = pool.map(config_job, jobs, chunksize=1)
by_key = dict(zip(keys, results))
for key, r in by_key.items():
    log(f"  {key}: d_total={r['d']['rho_total']:+.4f} d_partial={r['d']['partial_total']:+.4f} "
        f"d_per={r['d']['rho_per']:+.4f} ({r['seconds']}s)")
'''

RESULTS = '''# Summary table: d = BPE minus unigram, with 95% bootstrap CI and placebo check
print(f"{'config':<10}{'d_total':>9}{'95% CI':>20}{'d_partial':>11}{'d_per':>9}{'placebo 0 in CI':>17}")
for key, r in by_key.items():
    ci = r["d_ci"]["rho_total"]
    print(f"{key:<10}{r['d']['rho_total']:>+9.4f}{f'[{ci[0]:+.4f}, {ci[1]:+.4f}]':>20}"
          f"{r['d']['partial_total']:>+11.4f}{r['d']['rho_per']:>+9.4f}"
          f"{str(r['placebo_contains_zero']['rho_total']):>17}")

# Heatmap of the signed d values (RdBu_r, centred on zero)
stat_names = ["rho_total", "partial_total", "rho_per"]
labels = ["total", "partial (controlled)", "per-symbol"]
keys_ = list(by_key)
M = np.array([[by_key[k]["d"][s] for k in keys_] for s in stat_names])
lim = float(np.abs(M).max()) or 1.0
fig, ax = plt.subplots(figsize=(5, 3))
im = ax.imshow(M, cmap="RdBu_r", vmin=-lim, vmax=lim)
ax.set_xticks(range(len(keys_)), keys_)
ax.set_yticks(range(len(labels)), labels)
ax.grid(False)
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        ax.text(j, i, f"{M[i, j]:+.3f}", ha="center", va="center")
fig.colorbar(im, ax=ax, label="d = BPE rho - unigram rho")
ax.set_title("Tokenizer gap d by configuration (demo subset)")
plt.show()
'''

# (kind, key or code)
CELLS = [
    ("md", prose["title"]),
    ("md", prose["install"]), ("code", INSTALL),
    ("md", prose["imports"]), ("code", IMPORTS),
    ("md", prose["data"]), ("code", DATA_HELPER), ("code", LOAD),
    ("md", prose["config"]), ("code", CONFIG),
    ("md", prose["helpers"]), ("code", HELPERS),
    ("md", prose["load_table"]), ("code", LOAD_TABLE), ("code", JOBS),
    ("md", prose["run_stats"]), ("code", RUN),
    ("md", prose["results"]), ("code", RESULTS),
]


def to_lines(s):
    lines = s.split("\n")
    return [l + "\n" for l in lines[:-1]] + [lines[-1]]


nb = {
    "cells": [],
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
for kind, src in CELLS:
    cell = {"cell_type": kind, "metadata": {}, "source": to_lines(src)}
    if kind == "code":
        cell.update({"execution_count": None, "outputs": []})
    nb["cells"].append(cell)

out = WS / "code_demo.ipynb"
out.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", out, len(nb["cells"]), "cells", file=sys.stderr)
```

### [45] TOOL RESULT — Write · 2026-12-22 10:27:25 UTC

```
{"type": "create", "filePath": "/tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad/build_nb.py", "content": "\"\"\"Assemble code_demo.ipynb from prose.json (writer text) and the code cells below.\"\"\"\nimport json\nimport sys\nfrom pathlib import Path\n\nHERE = Path(__file__).resolve().parent\nWS = Path(\"/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR\")\nprose = json.loads((HERE / \"prose.json\").read_text(encoding=\"utf-8\"))\n\nINSTALL = '''import subprocess, sys\ndef _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])\n\n# Core packages (pre-installed on Colab, install locally to match Colab env)\nif 'google.colab' not in sys.modules:\n    _pip('numpy==2.0.2', 'scipy==1.16.3', 'tokenizers==0.22.2', 'matplotlib==3.10.0')\n'''\n\nIMPORTS = '''import argparse, gc, hashlib, json, math, re, sys, time\nfrom collections import Counter\nfrom multiprocessing import Pool\nfrom pathlib import Path\n\nimport numpy as np\nfrom scipy.stats import rankdata\nfrom tokenizers import Tokenizer, models, pre_tokenizers, trainers\n\n# Notebook adaptation: the script used __file__; a notebook has no __file__, so the working directory is used.\nROOT = Path.cwd()\nUNK = \"[UNK]\"\nDELTA_MIN = 0.02\n\n\ndef log(msg):\n    line = f\"[{time.strftime('%H:%M:%S')}] {msg}\"\n    print(line, flush=True)\n\n\nimport matplotlib.pyplot as plt\n\n# One colour per role, the same in every notebook of this run and in the paper's figures.\nCOLOURS = {\n    \"method\": \"#0173B2\",  # the paper's own method, model or condition\n    \"baseline\": \"#949494\",  # the main baseline, control or reference\n    \"other_1\": \"#DE8F05\",  # the first further comparator\n    \"other_2\": \"#029E73\",  # the second\n    \"other_3\": \"#CC78BC\",  # the third\n    \"other_4\": \"#CA9161\",  # the fourth\n    \"other_5\": \"#56B4E9\",  # the fifth\n}\nplt.rcParams.update({\n    \"font.family\": \"serif\",\n    \"font.serif\": [\"CMU Serif\", \"Computer Modern Roman\", \"DejaVu Serif\"],\n    \"mathtext.fontset\": \"cm\",\n    \"font.size\": 11,\n    \"axes.spines.top\": False,\n    \"axes.spines.right\": False,\n    \"axes.grid\": True,\n    \"axes.grid.axis\": \"y\",\n    \"grid.color\": \"#CCCCCC\",\n    \"grid.alpha\": 0.6,\n    \"axes.axisbelow\": True,\n    \"axes.prop_cycle\": plt.cycler(color=list(COLOURS.values())),\n    \"image.cmap\": \"cividis\",\n    \"legend.frameon\": False,\n    \"figure.constrained_layout.use\": True,\n    \"figure.dpi\": 120,\n})\n'''\n\nDATA_HELPER = '''GITHUB_DATA_URL = \"https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-2/experiment-3/demo/mini_demo_data.json\"\nimport http.client\nimport json\nimport urllib.request\nfrom pathlib import Path\n\ndef load_data():\n    try:\n        with urllib.request.urlopen(GITHUB_DATA_URL, timeout=15) as response:\n            return json.loads(response.read().decode())\n    # Network errors, timeouts, a placeholder URL, bad JSON, a cut-off response.\n    except (OSError, ValueError, http.client.HTTPException) as e:\n        print(\"GitHub data unavailable, using local mini_demo_data.json:\", e)\n    local = Path(\"mini_demo_data.json\")\n    if local.exists(): return json.loads(local.read_text())\n    raise FileNotFoundError(\"Could not load mini_demo_data.json\")\n'''\n\nLOAD = '''data = load_data()\nprint(\"word types in demo subset:\", len(data[\"datasets\"][0][\"examples\"]))\n'''\n\nCONFIG = '''# Start at small values; the scaling cells raise them. Original full-run values in comments.\nN_BOOT = 20         # paired bootstrap resamples over word types (original: 2000)\nN_PLACEBO = 5       # label permutations for the placebo (original: 200)\nWORKERS = 2         # parallel processes for the statistics (original: 2)\n'''\n\nHELPERS = '''def pearson(a, b):\n    a = a - a.mean()\n    b = b - b.mean()\n    den = math.sqrt(float((a * a).sum()) * float((b * b).sum()))\n    return float((a * b).sum() / den) if den > 0 else float(\"nan\")\n\n\ndef spearman(a, b):\n    return pearson(rankdata(a), rankdata(b))\n\n\ndef make_bins(piece, min_types=200):\n    \"\"\"Piece-count strata: consecutive piece-count values pooled until at least min_types types;\n    a trailing bin with fewer types is merged into the previous one. Fixed from the full sample.\"\"\"\n    vals, cnts = np.unique(piece, return_counts=True)\n    bin_of_val = {}\n    b, acc, cur = 0, 0, []\n    for v, c in zip(vals, cnts):\n        cur.append(v); acc += c\n        if acc >= min_types:\n            for u in cur:\n                bin_of_val[u] = b\n            b += 1; acc = 0; cur = []\n    if cur:\n        if b == 0:\n            for u in cur:\n                bin_of_val[u] = 0\n            b = 1\n        else:\n            for u in cur:\n                bin_of_val[u] = b - 1\n    bins = np.array([bin_of_val[v] for v in piece], dtype=np.int64)\n    return bins, b\n\n\ndef tok_stats(S, P, piece, L, y, bins, nb):\n    \"\"\"Six statistics for one tokenizer: Spearman, partial Spearman (controls piece count and\n    length) and piece-count-stratified Spearman, each for total and per-symbol score.\"\"\"\n    n = len(y)\n    rY = rankdata(y)\n    rL = rankdata(L)\n    rP = rankdata(piece)\n    X = np.column_stack([np.ones(n), rP, rL])\n    if np.linalg.matrix_rank(X) < 3:\n        X = X[:, :2]\n    coefY = np.linalg.lstsq(X, rY, rcond=None)[0]\n    resY = rY - X @ coefY\n    out = {}\n    for name, v in [(\"total\", S), (\"per\", P)]:\n        rv = rankdata(v)\n        out[\"rho_\" + name] = pearson(rv, rY)\n        coef = np.linalg.lstsq(X, rv, rcond=None)[0]\n        out[\"partial_\" + name] = pearson(rv - X @ coef, resY)\n        num, den = 0.0, 0\n        for bi in range(nb):\n            m = bins == bi\n            nbk = int(m.sum())\n            if nbk < 3:\n                continue\n            r = pearson(rankdata(v[m]), rankdata(y[m]))\n            if math.isfinite(r):\n                num += nbk * r\n                den += nbk\n        out[\"strat_\" + name] = num / den if den > 0 else float(\"nan\")\n    return out\n\n\ndef stats_both(cfg, idx=None, y=None):\n    \"\"\"Statistics for both tokenizers on the full sample, or on resample idx, with optional permuted y.\"\"\"\n    yy = cfg[\"y\"] if y is None else y\n    L = cfg[\"length\"]\n    if idx is not None:\n        yy = yy[idx]; L = L[idx]\n    out = {}\n    for kind in [\"bpe\", \"uni\"]:\n        t = cfg[kind]\n        if idx is None:\n            out[kind] = tok_stats(t[\"S\"], t[\"P\"], t[\"piece\"], L, yy, t[\"bins\"], t[\"nb\"])\n        else:\n            out[kind] = tok_stats(t[\"S\"][idx], t[\"P\"][idx], t[\"piece\"][idx], L, yy,\n                                  t[\"bins\"][idx], t[\"nb\"])\n    return out\n\n\ndef d_vector(st):\n    return np.array([st[\"bpe\"][q] - st[\"uni\"][q] for q in [\n        \"rho_total\", \"rho_per\", \"partial_total\", \"partial_per\", \"strat_total\", \"strat_per\"]])\n\n\nDNAMES = [\"rho_total\", \"rho_per\", \"partial_total\", \"partial_per\", \"strat_total\", \"strat_per\"]\n\n\ndef pct_ci(x):\n    x = x[np.isfinite(x)]\n    return [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]\n\n\ndef ci_excludes_zero(ci):\n    return ci[0] > 0 or ci[1] < 0\n'''\n\nLOAD_TABLE = '''def load_config(examples, vocab_k, order=5):\n    \"\"\"Same arrays as load_config(npz_path, order) in method.py, built from the demo table.\n    The table stores the total log-probability S and the number of scored symbols, so P = S / counts.\"\"\"\n    cfg = dict(y=np.log(np.array([float(e[\"output\"]) for e in examples], dtype=np.float64)),\n               length=np.array([float(e[\"metadata_chars\"]) for e in examples], dtype=np.float64),\n               words=np.array([e[\"input\"] for e in examples]))\n    for kind in [\"bpe\", \"uni\"]:\n        tag = f\"{kind}_{vocab_k}k\"\n        S = np.array([e[f\"predict_{tag}_order{order}_total_logprob\"] for e in examples], dtype=np.float64)\n        counts = np.array([e[f\"metadata_symbols_{tag}\"] for e in examples], dtype=np.float64)\n        piece = np.array([e[f\"metadata_pieces_{tag}\"] for e in examples], dtype=np.float64)\n        bins, nb = make_bins(piece)\n        cfg[kind] = dict(S=S, P=S / counts, piece=piece, bins=bins, nb=nb)\n    return cfg\n'''\n\nJOBS = '''def bootstrap_job(cfg, seed, B):\n    rng = np.random.default_rng(seed)\n    n = len(cfg[\"y\"])\n    boots = np.empty((B, len(DNAMES)))\n    for b in range(B):\n        idx = rng.integers(0, n, n)\n        boots[b] = d_vector(stats_both(cfg, idx=idx))\n    return boots\n\n\ndef placebo_job(cfg, seed, K):\n    rng = np.random.default_rng(seed)\n    d = np.empty((K, len(DNAMES)))\n    for k in range(K):\n        yp = rng.permutation(cfg[\"y\"])\n        d[k] = d_vector(stats_both(cfg, y=yp))\n    return d\n\n\ndef config_job(args):\n    cfg, vocab, seed, B, K = args\n    t0 = time.time()\n    point = stats_both(cfg)\n    d_point = d_vector(point)\n    boots = bootstrap_job(cfg, seed, B)\n    plac = placebo_job(cfg, seed + 7, K)\n    res = dict(vocab=vocab, n_types=int(len(cfg[\"y\"])),\n               piece_mean={k: float(cfg[k][\"piece\"].mean()) for k in [\"bpe\", \"uni\"]},\n               stats={k: point[k] for k in point}, d={}, d_ci={}, d_boot_se={}, placebo={}, placebo_ci={},\n               placebo_contains_zero={}, seconds=round(time.time() - t0, 1))\n    for i, q in enumerate(DNAMES):\n        res[\"d\"][q] = float(d_point[i])\n        res[\"d_ci\"][q] = pct_ci(boots[:, i])\n        res[\"d_boot_se\"][q] = float(np.std(boots[:, i]))\n        res[\"placebo\"][q] = float(np.mean(plac[:, i]))\n        pc = pct_ci(plac[:, i])\n        res[\"placebo_ci\"][q] = pc\n        res[\"placebo_contains_zero\"][q] = not ci_excludes_zero(pc)\n    return res\n'''\n\nRUN = '''# The preregistration hash check and the replicate-draw verdict are not part of this demo:\n# the demo table holds one draw, and the hash check needs the preregistration file.\nVOCABS = [8000, 16000]   # both vocabularies, as in the study\nORDER = 5                # the demo table holds order 5 only\nexamples = data[\"datasets\"][0][\"examples\"]\njobs, keys = [], []\nfor vocab in VOCABS:\n    seed = 20260 + 10 * VOCABS.index(vocab) + ORDER\n    cfg = load_config(examples, vocab // 1000, ORDER)\n    jobs.append((cfg, vocab, seed, N_BOOT, N_PLACEBO))\n    keys.append(f\"v{vocab}_o{ORDER}\")\nlog(f\"stats: {len(jobs)} configs, bootstrap B={N_BOOT}, placebo K={N_PLACEBO}, workers={WORKERS}\")\nwith Pool(WORKERS) as pool:\n    results = pool.map(config_job, jobs, chunksize=1)\nby_key = dict(zip(keys, results))\nfor key, r in by_key.items():\n    log(f\"  {key}: d_total={r['d']['rho_total']:+.4f} d_partial={r['d']['partial_total']:+.4f} \"\n        f\"d_per={r['d']['rho_per']:+.4f} ({r['seconds']}s)\")\n'''\n\nRESULTS = '''# Summary table: d = BPE minus unigram, with 95% bootstrap CI and placebo check\nprint(f\"{'config':<10}{'d_total':>9}{'95% CI':>20}{'d_partial':>11}{'d_per':>9}{'placebo 0 in CI':>17}\")\nfor key, r in by_key.items():\n    ci = r[\"d_ci\"][\"rho_total\"]\n    print(f\"{key:<10}{r['d']['rho_total']:>+9.4f}{f'[{ci[0]:+.4f}, {ci[1]:+.4f}]':>20}\"\n          f\"{r['d']['partial_total']:>+11.4f}{r['d']['rho_per']:>+9.4f}\"\n          f\"{str(r['placebo_contains_zero']['rho_total']):>17}\")\n\n# Heatmap of the signed d values (RdBu_r, centred on zero)\nstat_names = [\"rho_total\", \"partial_total\", \"rho_per\"]\nlabels = [\"total\", \"partial (controlled)\", \"per-symbol\"]\nkeys_ = list(by_key)\nM = np.array([[by_key[k][\"d\"][s] for k in keys_] for s in stat_names])\nlim = float(np.abs(M).max()) or 1.0\nfig, ax = plt.subplots(figsize=(5, 3))\nim = ax.imshow(M, cmap=\"RdBu_r\", vmin=-lim, vmax=lim)\nax.set_xticks(range(len(keys_)), keys_)\nax.set_yticks(range(len(labels)), labels)\nax.grid(False)\nfor i in range(M.shape[0]):\n    for j in range(M.shape[1]):\n        ax.text(j, i, f\"{M[i, j]:+.3f}\", ha=\"center\", va=\"center\")\nfig.colorbar(im, ax=ax, label=\"d = BPE rho - unigram rho\")\nax.set_title(\"Tokenizer gap d by configuration (demo subset)\")\nplt.show()\n'''\n\n# (kind, key or code)\nCELLS = [\n    (\"md\", prose[\"title\"]),\n    (\"md\", prose[\"install\"]), (\"code\", INSTALL),\n    (\"md\", prose[\"imports\"]), (\"code\", IMPORTS),\n    (\"md\", prose[\"data\"]), (\"code\", DATA_HELPER), (\"code\", LOAD),\n    (\"md\", prose[\"config\"]), (\"code\", CONFIG),\n    (\"md\", prose[\"helpers\"]), (\"code\", HELPERS),\n    (\"md\", prose[\"load_table\"]), (\"code\", LOAD_TABLE), (\"code\", JOBS),\n    (\"md\", prose[\"run_stats\"]), (\"code\", RUN),\n    (\"md\", prose[\"results\"]), (\"code\", RESULTS),\n]\n\n\ndef to_lines(s):\n    lines = s.split(\"\\n\")\n    return [l + \"\\n\" for l in lines[:-1]] + [lines[-1]]\n\n\nnb = {\n    \"cells\": [],\n    \"metadata\": {\n        \"kernelspec\": {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"},\n        \"language_info\": {\"name\": \"python\", \"version\": \"3.12\"},\n    },\n    \"nbformat\": 4,\n    \"nbformat_minor\": 5,\n}\nfor kind, src in CELLS:\n    cell = {\"cell_type\": kind, \"metadata\": {}, \"source\": to_lines(src)}\n    if kind == \"code\":\n        cell.update({\"execution_count\": None, \"outputs\": []})\n    nb[\"cells\"].append(cell)\n\nout = WS / \"code_demo.ipynb\"\nout.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding=\"utf-8\")\nprint(\"wrote\", out, len(nb[\"cells\"]), \"cells\", file=sys.stderr)\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [46] ASSISTANT · 2026-12-22 10:27:29 UTC

```
The builder is written. I'll generate the notebook, then run the test sequence from the test-environment spec: a clean venv, Jupyter, and an execute pass with the 600-second timeout.
```

### [47] TOOL CALL — Bash · 2026-12-22 10:27:29 UTC

```
Build notebook and create the test venv:
python3 /tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad/build_nb.py && E=/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b && UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv venv -q --seed --python 3.12 $E && UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv pip install -q --python $E/bin/python jupyter ipykernel && echo VENV_OK
```

### [48] TOOL RESULT — Bash · 2026-12-22 10:27:35 UTC

```
{"stdout": "wrote /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/code_demo.ipynb 19 cells\nVENV_OK", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [49] TOOL CALL — Bash · 2026-12-22 10:27:39 UTC

```
Execute the demo notebook in the clean test venv:
E=/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b && time timeout 620 $E/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb 2>&1 | tail -40
```

### [50] TOOL RESULT — Bash · 2026-12-22 10:27:41 UTC

```
{"stdout": "  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbconvert/nbconvertapp.py\", line 426, in start\n    self.convert_notebooks()\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbconvert/nbconvertapp.py\", line 603, in convert_notebooks\n    self.convert_single_notebook(notebook_filename)\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbconvert/nbconvertapp.py\", line 569, in convert_single_notebook\n    output, resources = self.export_single_notebook(\n                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbconvert/nbconvertapp.py\", line 493, in export_single_notebook\n    output, resources = self.exporter.from_filename(\n                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbconvert/exporters/exporter.py\", line 200, in from_filename\n    return self.from_file(f, resources=resources, **kw)\n           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbconvert/exporters/exporter.py\", line 219, in from_file\n    return self.from_notebook_node(\n           ^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbconvert/exporters/notebook.py\", line 36, in from_notebook_node\n    nb_copy, resources = super().from_notebook_node(nb, resources, **kw)\n                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbconvert/exporters/exporter.py\", line 154, in from_notebook_node\n    nb_copy, resources = self._preprocess(nb_copy, resources)\n                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbconvert/exporters/exporter.py\", line 354, in _preprocess\n    self._validate_preprocessor(nbc, preprocessor)\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbconvert/exporters/exporter.py\", line 321, in _validate_preprocessor\n    nbformat.validate(nbc, relax_add_props=True)\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbformat/validator.py\", line 434, in validate\n    _validate(nbdict, ref, version, version_minor, relax_add_props)\n  File \"/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbformat/validator.py\", line 486, in _validate\n    raise error\nnbformat.validator.NotebookValidationError: {'cell_type': 'md', 'metadata': {}, 'source': '# Tokenizer choice and word frequency prediction in a character n-gram model\\n\\n**Demo notebook** (stats stage only, 100-word-type subset)', 'id': '346e3ded'} is not valid under any of the given schemas\n\nFailed validating 'oneOf' in md_cell['properties']['cells']['items']:\n\nOn instance['cells'][0]:\n{'cell_type': 'md',\n 'id': '346e3ded',\n 'metadata': {},\n 'source': '# Tokenizer choice and word frequency prediction in a character '\n           '...'}\n\nreal\t0m4.137s\nuser\t0m3.895s\nsys\t0m0.228s", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [51] ASSISTANT · 2026-12-22 10:27:45 UTC

```
The failure is in my builder, not the code: I wrote `"md"` where nbformat needs `"markdown"`. I'll fix that and rerun.
```

### [52] TOOL CALL — Bash · 2026-12-22 10:27:45 UTC

```
Fix cell type, rebuild, and execute the notebook:
S=/tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad && sed -i 's/cell = {"cell_type": kind,/cell = {"cell_type": "markdown" if kind == "md" else kind,/' $S/build_nb.py && grep -n 'cell_type' $S/build_nb.py && cd /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR && python3 $S/build_nb.py && E=/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b && time timeout 620 $E/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb 2>&1 | tail -40
```

### [53] TOOL RESULT — Bash · 2026-12-22 10:28:17 UTC

```
{"stdout": "332:    cell = {\"cell_type\": \"markdown\" if kind == \"md\" else kind, \"metadata\": {}, \"source\": to_lines(src)}\nwrote /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/code_demo.ipynb 19 cells\n[NbConvertApp] Converting notebook code_demo.ipynb to notebook\n/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b/lib/python3.12/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.\n  _validate(nbdict, ref, version, version_minor, relax_add_props)\n[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.\n[NbConvertApp] Writing 71440 bytes to code_demo.ipynb\n\nreal\t0m31.247s\nuser\t0m23.147s\nsys\t0m2.369s", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false, "staleReadFileStateHint": "[This command modified 1 file you've previously read: ../../../../../../../../tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad/build_nb.py. Call Read before editing.]"}
```

### [54] ASSISTANT · 2026-12-22 10:28:19 UTC

```
The notebook executed end to end in about 31 seconds. I'll check the executed outputs for errors and look at the printed results.
```

### [55] TOOL CALL — Bash · 2026-12-22 10:28:19 UTC

```
Read executed notebook outputs:
python3 -c "
import json
nb=json.load(open('code_demo.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    for o in c.get('outputs',[]):
        if o['output_type']=='error': print('ERR cell',i,o['ename'],o['evalue'])
        elif o['output_type']=='stream': print('cell',i,'stream:', ''.join(o['text'])[:1500])
        elif 'data' in o: print('cell',i,'display:', list(o['data'].keys()))
"
```

### [56] TOOL RESULT — Bash · 2026-12-22 10:28:19 UTC

```
{"stdout": "cell 7 stream: GitHub data unavailable, using local mini_demo_data.json: HTTP Error 404: Not Found\nword types in demo subset: 100\n\ncell 16 stream: [10:28:13] stats: 2 configs, bootstrap B=20, placebo K=5, workers=2\n\ncell 16 stream: [10:28:13]   v8000_o5: d_total=-0.0431 d_partial=-0.0424 d_per=-0.0351 (0.1s)\n\ncell 16 stream: [10:28:13]   v16000_o5: d_total=-0.0874 d_partial=-0.1845 d_per=-0.0843 (0.1s)\n\ncell 18 stream: config      d_total              95% CI  d_partial    d_per  placebo 0 in CI\nv8000_o5    -0.0431  [-0.0874, +0.0258]    -0.0424  -0.0351             True\nv16000_o5   -0.0874  [-0.1376, -0.0339]    -0.1845  -0.0843             True\n\ncell 18 display: ['image/png', 'text/plain']", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [57] ASSISTANT · 2026-12-22 10:28:25 UTC

```
The notebook runs cleanly. The GitHub fetch returns 404 as expected until the files are pushed, and the local fallback loads all 100 words. At 20 resamples the whole run took 0.1 s per configuration, so the original values (2000 bootstrap resamples, 200 permutations) should fit easily. I'll set those and re-test.
```

### [58] TOOL CALL — Bash · 2026-12-22 10:28:25 UTC

```
Scale to original bootstrap and placebo values and re-test:
S=/tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad && sed -i 's/^N_BOOT = 20 /N_BOOT = 2000 /; s/^N_PLACEBO = 5 /N_PLACEBO = 200 /' $S/build_nb.py && grep -n '^N_BOOT\|^N_PLACEBO' $S/build_nb.py && cd /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR && python3 $S/build_nb.py && E=/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b && time timeout 620 $E/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb 2>&1 | grep -v Warning | tail -5 && python3 -c "
import json
nb=json.load(open('code_demo.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    for o in c.get('outputs',[]):
        if o['output_type']=='error': print('ERR cell',i,o['ename'],o['evalue'])
        elif o['output_type']=='stream': print('cell',i,'stream:', ''.join(o['text'])[:1500])
"
```

### [59] TOOL RESULT — Bash · 2026-12-22 10:28:39 UTC

```
{"stdout": "93:N_BOOT = 2000         # paired bootstrap resamples over word types (original: 2000)\n94:N_PLACEBO = 200       # label permutations for the placebo (original: 200)\nwrote /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/code_demo.ipynb 19 cells\n[NbConvertApp] Converting notebook code_demo.ipynb to notebook\n  _validate(nbdict, ref, version, version_minor, relax_add_props)\n[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.\n[NbConvertApp] Writing 71448 bytes to code_demo.ipynb\n\nreal\t0m14.006s\nuser\t0m19.432s\nsys\t0m0.797s\ncell 7 stream: GitHub data unavailable, using local mini_demo_data.json: HTTP Error 404: Not Found\nword types in demo subset: 100\n\ncell 16 stream: [10:28:30] stats: 2 configs, bootstrap B=2000, placebo K=200, workers=2\n\ncell 16 stream: [10:28:37]   v8000_o5: d_total=-0.0431 d_partial=-0.0424 d_per=-0.0351 (6.2s)\n\ncell 16 stream: [10:28:37]   v16000_o5: d_total=-0.0874 d_partial=-0.1845 d_per=-0.0843 (6.1s)\n\ncell 18 stream: config      d_total              95% CI  d_partial    d_per  placebo 0 in CI\nv8000_o5    -0.0431  [-0.1157, +0.0287]    -0.0424  -0.0351             True\nv16000_o5   -0.0874  [-0.1529, -0.0296]    -0.1845  -0.0843             True", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false, "staleReadFileStateHint": "[This command modified 1 file you've previously read: ../../../../../../../../tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad/build_nb.py. Call Read before editing.]"}
```

### [60] ASSISTANT · 2026-12-22 10:28:53 UTC

```
The full original values (2000 resamples, 200 permutations) run in about 14 seconds end to end, and the point estimates match the earlier run as expected. Before writing the closing text I want the printed table to show every interval, not just the total-gap CI. I'll also add a closing cell that interprets results, which the structure requires, and remove the absolute server path from the data-builder script.
```

### [61] TOOL CALL — Bash · 2026-12-22 10:28:53 UTC

```
Edit builder results cell and script source path:
S=/tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad && python3 - "$S/build_nb.py" <<'EOF'
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
old_start = s.index("RESULTS = '''")
old_end = s.index("'''", old_start + len("RESULTS = '''")) + 3
new = """RESULTS = '''# Summary table: d = BPE minus unigram (95% bootstrap CI), controlled and per-symbol variants
def _ci(ci):
    return f"[{ci[0]:+.4f}, {ci[1]:+.4f}]"
print(f"{'config':<10}{'d_total':>9}{'CI total':>21}{'d_partial':>11}{'CI partial':>21}{'d_per':>9}{'CI per':>21}")
for key, r in by_key.items():
    print(f"{key:<10}{r['d']['rho_total']:>+9.4f}{_ci(r['d_ci']['rho_total']):>21}"
          f"{r['d']['partial_total']:>+11.4f}{_ci(r['d_ci']['partial_total']):>21}"
          f"{r['d']['rho_per']:>+9.4f}{_ci(r['d_ci']['rho_per']):>21}")
print()
print("placebo: 95% interval of d under label permutation contains zero?")
for key, r in by_key.items():
    print(f"  {key}: total {r['placebo_contains_zero']['rho_total']}, "
          f"partial {r['placebo_contains_zero']['partial_total']}, per {r['placebo_contains_zero']['rho_per']}")

# Heatmap of the signed d values (RdBu_r, centred on zero)
stat_names = ["rho_total", "partial_total", "rho_per"]
labels = ["total", "partial (controlled)", "per-symbol"]
keys_ = list(by_key)
M = np.array([[by_key[k]["d"][s] for k in keys_] for s in stat_names])
lim = float(np.abs(M).max()) or 1.0
fig, ax = plt.subplots(figsize=(5, 3))
im = ax.imshow(M, cmap="RdBu_r", vmin=-lim, vmax=lim)
ax.set_xticks(range(len(keys_)), keys_)
ax.set_yticks(range(len(labels)), labels)
ax.grid(False)
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        ax.text(j, i, f"{M[i, j]:+.3f}", ha="center", va="center")
fig.colorbar(im, ax=ax, label="d = BPE rho - unigram rho")
ax.set_title("Tokenizer gap d by configuration (demo subset)")
plt.show()
'''"""
s = s[:old_start] + new + s[old_end:]
s = s.replace('    ("md", prose["results"]), ("code", RESULTS),\n]',
              '    ("md", prose["results"]), ("code", RESULTS),\n    ("md", prose["closing"]),\n]')
open(p, "w", encoding="utf-8").write(s)
print("ok", '("md", prose["closing"])' in s)
EOF
P=/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/make_mini_demo_data.py && python3 - "$P" <<'EOF'
import sys
p=sys.argv[1]
s=open(p,encoding="utf-8").read()
s=s.replace('SRC = Path("/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_2/gen_art/gen_art_experiment_3/results/word_table.csv")',
            'SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else None  # path to results/word_table.csv of the experiment')
s=s.replace('print("word table rows:", len(rows), file=sys.stderr)','assert SRC is not None, "usage: python make_mini_demo_data.py <path/to/results/word_table.csv>"\nprint("word table rows:", len(rows), file=sys.stderr)')
s=s.replace('with open(SRC, newline="", encoding="utf-8") as f:','with open(SRC, newline="", encoding="utf-8") as f:')
open(p,"w",encoding="utf-8").write(s); print("ok")
EOF
grep -n "SRC" "$P" | head
```

### [62] TOOL RESULT — Bash · 2026-12-22 10:28:53 UTC

```
{"stdout": "ok True\nok\n15:SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else None  # path to results/word_table.csv of the experiment\n22:with open(SRC, newline=\"\", encoding=\"utf-8\") as f:\n25:assert SRC is not None, \"usage: python make_mini_demo_data.py <path/to/results/word_table.csv>\"", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [63] ASSISTANT · 2026-12-22 10:28:59 UTC

```
The new assert in the data script runs after the file is opened, so a missing argument would fail with an unhelpful error. I'll move it above the open.
```

### [64] TOOL CALL — Bash · 2026-12-22 10:28:59 UTC

```
Fix assert order, rebuild, and re-run the notebook:
P=/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/make_mini_demo_data.py && python3 - "$P" <<'EOF'
import sys
p=sys.argv[1]
s=open(p,encoding="utf-8").read()
a='assert SRC is not None, "usage: python make_mini_demo_data.py <path/to/results/word_table.csv>"\n'
s=s.replace(a,'')
s=s.replace('rows = []\nwith open(SRC', a+'rows = []\nwith open(SRC')
open(p,"w",encoding="utf-8").write(s)
EOF
sed -n 19,30p "$P"; S=/tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad; python3 -c "
import json,sys
p='$S/prose.json'; d=json.load(open(p)); d['closing']='PLACEHOLDER'; json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)"; cd /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR && python3 $S/build_nb.py && E=/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b && timeout 620 $E/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb 2>&1 | tail -1 && python3 -c "
import json
nb=json.load(open('code_demo.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    for o in c.get('outputs',[]):
        if o['output_type']=='error': print('ERR cell',i,o['ename'],o['evalue'])
        elif o['output_type']=='stream' and i>=16: print(''.join(o['text']))
"
```

### [65] TOOL RESULT — Bash · 2026-12-22 10:29:13 UTC

```
{"stdout": "CONFIGS = [(\"bpe\", 16000), (\"uni\", 16000), (\"bpe\", 8000), (\"uni\", 8000)]  # order 5 only\n\nassert SRC is not None, \"usage: python make_mini_demo_data.py <path/to/results/word_table.csv>\"\nrows = []\nwith open(SRC, newline=\"\", encoding=\"utf-8\") as f:\n    for r in csv.DictReader(f):\n        rows.append(r)\nprint(\"word table rows:\", len(rows), file=sys.stderr)\n\nrng = np.random.default_rng(SEED)\npick = sorted(rng.choice(len(rows), size=N_EXAMPLES, replace=False).tolist())\n\nwrote /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/code_demo.ipynb 20 cells\n[NbConvertApp] Writing 72266 bytes to code_demo.ipynb\n[10:29:04] stats: 2 configs, bootstrap B=2000, placebo K=200, workers=2\n\n[10:29:11]   v8000_o5: d_total=-0.0431 d_partial=-0.0424 d_per=-0.0351 (5.9s)\n\n[10:29:11]   v16000_o5: d_total=-0.0874 d_partial=-0.1845 d_per=-0.0843 (6.3s)\n\nconfig      d_total             CI total  d_partial           CI partial    d_per               CI per\nv8000_o5    -0.0431   [-0.1157, +0.0287]    -0.0424   [-0.2067, +0.1015]  -0.0351   [-0.1332, +0.0530]\nv16000_o5   -0.0874   [-0.1529, -0.0296]    -0.1845   [-0.3517, -0.0337]  -0.0843   [-0.1891, +0.0196]\n\nplacebo: 95% interval of d under label permutation contains zero?\n  v8000_o5: total True, partial True, per True\n  v16000_o5: total True, partial True, per True", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [66] ASSISTANT · 2026-12-22 10:29:27 UTC

```
The notebook now prints the full table, the placebo checks, and the heatmap. The prose I wrote for the closing cell was only a placeholder. I'll brief the writer with the printed demo numbers, the full study's reported numbers, and the scope limits. The writer returns the closing cell, a corrected `results` cell, and the README.
```

### [67] TOOL CALL — Agent · 2026-12-22 10:29:27 UTC

```
{'subagent_type': 'writer', 'description': 'Write closing cell, results fix, and README', 'prompt': 'Write reader-facing markdown for a demo notebook and its README. Return ONLY a JSON object (no code fence, no commentary) with keys: "closing", "results", "readme". Values are markdown strings.\n\nKEY RULE: never let the demo numbers read as results of the study. The demo is a 100-word-type subset; it checks that the statistics code runs and shows the shape of the output. Say so plainly in each place it matters.\n\nWHAT THE STUDY IS (artifact "Tokenizer choice and word frequency prediction in a character n-gram model"): Does the tokenizer (BPE vs unigram) change how well a character 5-gram Kneser-Ney model scores English word types against their log frequency in held-out text? Measure: Spearman rho between model score and log tail count, per tokenizer. d = BPE rho minus unigram rho, so negative d means unigram predicts frequency better. Controls: partial Spearman (controls piece count and word length), per-symbol score (score divided by sequence length), piece-count-stratified Spearman. Data: WikiText-103 raw, three data draws, English only, no neural baseline. Paired bootstrap over word types (2000 resamples); label-permutation placebo (200). Study numbers, as reported: at vocabulary 16000, total d = -0.027 (95% CI [-0.029, -0.025]); controlled d = -0.019 (CI [-0.023, -0.014]); per-symbol d reverses to +0.005; classified as a piece-count or symbol-count artifact under the preregistered rule. At vocabulary 8000, total d = -0.012 (CI [-0.014, -0.010]), and partial and per-symbol d fall below the 0.02 threshold, so classified not supported. Placebo intervals contain zero. The discount parameter hit the top of its search grid in every configuration (a limitation). Sanity checks passed.\n\nWHAT THE DEMO PRINTED (100 word types, 2000 bootstrap resamples, 200 placebo permutations, primary draw, order 5):\n- vocabulary 8000: d_total -0.0431, CI [-0.1157, +0.0287]; d_partial -0.0424, CI [-0.2067, +0.1015]; d_per -0.0351, CI [-0.1332, +0.0530].\n- vocabulary 16000: d_total -0.0874, CI [-0.1529, -0.0296]; d_partial -0.1845, CI [-0.3517, -0.0337]; d_per -0.0843, CI [-0.1891, +0.0196].\n- placebo intervals contain zero for every statistic in both configurations.\n- The demo does NOT run: the build stage (tokenizer training and scoring on the corpus), the preregistration hash check, the verdict logic (it needs the other data draws), and the test-split and whole-word checks.\n\nWRITE THESE THREE:\n\n"results" (the cell that precedes the results figure; 3-5 sentences): what the printed table and heatmap show. Correct this inaccuracy from an earlier draft: the earlier text said the full study "runs the same code on the complete word table". Instead say: the full study first builds the tokenizers and per-word scores from the corpus, then runs the same statistics on the complete word table of about 127,000 types; the notebook runs only the statistics on 100 types. Note the intervals are wide and the point estimates are noisy at n=100.\n\n"closing" (markdown cell that interprets the results, 1-2 short paragraphs, plus a bullet list of 3 things to check when the full table is used): The demo\'s negative sign at both vocabularies is consistent with the study\'s direction, but the magnitudes are not comparable (n=100, not the full table, one draw), and no claim should be drawn from these numbers. The 16000 total interval excludes zero here, but on 100 types this is not evidence of the study\'s effect. Say what the reader can conclude from running it (the statistics pipeline works end to end and reproduces the design). The three checks: scale to the full word table, add the two other data draws to run the verdict, and confirm the per-symbol sign.\n\n"readme" (README.md for the workspace, written as a GitHub repository README, about 60-90 lines): a title; a one-paragraph summary of what the demo does and does not do (stats stage only, 100 types, build stage not included); a "Layout" section with one line per file: code_demo.ipynb (the notebook), mini_demo_data.json (the 100-type subset, loaded from GitHub with a local fallback), make_mini_demo_data.py (builds the subset from the full experiment\'s results/word_table.csv, which takes the path as its one argument; it is not needed to run the notebook), .aii/manifest.yaml (storage decisions; this workspace has no large files, so no entries), README.md; a "How to run" section (open code_demo.ipynb in Jupyter or Colab and run all cells; the install cell installs the pinned versions locally and is skipped on Colab; default settings are the study\'s original bootstrap and placebo counts and finish in under a minute on a laptop CPU); a "Restoring removed files" section stating that no file in this workspace is marked for deletion, so there is nothing to restore; a "Limitations" section (100 types; English only; one draw; build stage not included; discount parameter at grid edge in the full study). Do not write any absolute file system paths.\n\nAudience: a researcher reviewing the work. Plain, precise English. No hype. Do not use the word "delve". Do not invent numbers beyond those given.'}
```

### [68] SYSTEM-USER prompt · 2026-12-22 10:29:31 UTC

```
Write reader-facing markdown for a demo notebook and its README. Return ONLY a JSON object (no code fence, no commentary) with keys: "closing", "results", "readme". Values are markdown strings.

KEY RULE: never let the demo numbers read as results of the study. The demo is a 100-word-type subset; it checks that the statistics code runs and shows the shape of the output. Say so plainly in each place it matters.

WHAT THE STUDY IS (artifact "Tokenizer choice and word frequency prediction in a character n-gram model"): Does the tokenizer (BPE vs unigram) change how well a character 5-gram Kneser-Ney model scores English word types against their log frequency in held-out text? Measure: Spearman rho between model score and log tail count, per tokenizer. d = BPE rho minus unigram rho, so negative d means unigram predicts frequency better. Controls: partial Spearman (controls piece count and word length), per-symbol score (score divided by sequence length), piece-count-stratified Spearman. Data: WikiText-103 raw, three data draws, English only, no neural baseline. Paired bootstrap over word types (2000 resamples); label-permutation placebo (200). Study numbers, as reported: at vocabulary 16000, total d = -0.027 (95% CI [-0.029, -0.025]); controlled d = -0.019 (CI [-0.023, -0.014]); per-symbol d reverses to +0.005; classified as a piece-count or symbol-count artifact under the preregistered rule. At vocabulary 8000, total d = -0.012 (CI [-0.014, -0.010]), and partial and per-symbol d fall below the 0.02 threshold, so classified not supported. Placebo intervals contain zero. The discount parameter hit the top of its search grid in every configuration (a limitation). Sanity checks passed.

WHAT THE DEMO PRINTED (100 word types, 2000 bootstrap resamples, 200 placebo permutations, primary draw, order 5):
- vocabulary 8000: d_total -0.0431, CI [-0.1157, +0.0287]; d_partial -0.0424, CI [-0.2067, +0.1015]; d_per -0.0351, CI [-0.1332, +0.0530].
- vocabulary 16000: d_total -0.0874, CI [-0.1529, -0.0296]; d_partial -0.1845, CI [-0.3517, -0.0337]; d_per -0.0843, CI [-0.1891, +0.0196].
- placebo intervals contain zero for every statistic in both configurations.
- The demo does NOT run: the build stage (tokenizer training and scoring on the corpus), the preregistration hash check, the verdict logic (it needs the other data draws), and the test-split and whole-word checks.

WRITE THESE THREE:

"results" (the cell that precedes the results figure; 3-5 sentences): what the printed table and heatmap show. Correct this inaccuracy from an earlier draft: the earlier text said the full study "runs the same code on the complete word table". Instead say: the full study first builds the tokenizers and per-word scores from the corpus, then runs the same statistics on the complete word table of about 127,000 types; the notebook runs only the statistics on 100 types. Note the intervals are wide and the point estimates are noisy at n=100.

"closing" (markdown cell that interprets the results, 1-2 short paragraphs, plus a bullet list of 3 things to check when the full table is used): The demo's negative sign at both vocabularies is consistent with the study's direction, but the magnitudes are not comparable (n=100, not the full table, one draw), and no claim should be drawn from these numbers. The 16000 total interval excludes zero here, but on 100 types this is not evidence of the study's effect. Say what the reader can conclude from running it (the statistics pipeline works end to end and reproduces the design). The three checks: scale to the full word table, add the two other data draws to run the verdict, and confirm the per-symbol sign.

"readme" (README.md for the workspace, written as a GitHub repository README, about 60-90 lines): a title; a one-paragraph summary of what the demo does and does not do (stats stage only, 100 types, build stage not included); a "Layout" section with one line per file: code_demo.ipynb (the notebook), mini_demo_data.json (the 100-type subset, loaded from GitHub with a local fallback), make_mini_demo_data.py (builds the subset from the full experiment's results/word_table.csv, which takes the path as its one argument; it is not needed to run the notebook), .aii/manifest.yaml (storage decisions; this workspace has no large files, so no entries), README.md; a "How to run" section (open code_demo.ipynb in Jupyter or Colab and run all cells; the install cell installs the pinned versions locally and is skipped on Colab; default settings are the study's original bootstrap and placebo counts and finish in under a minute on a laptop CPU); a "Restoring removed files" section stating that no file in this workspace is marked for deletion, so there is nothing to restore; a "Limitations" section (100 types; English only; one draw; build stage not included; discount parameter at grid edge in the full study). Do not write any absolute file system paths.

Audience: a researcher reviewing the work. Plain, precise English. No hype. Do not use the word "delve". Do not invent numbers beyond those given.
```

### [69] TOOL CALL — Read · 2026-12-22 10:29:31 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md
```

### [70] TOOL RESULT — Read · 2026-12-22 10:29:31 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md", "content": "# Writing rules for every text this skill writes\n\nRead this file first, before writing or revising anything. These rules win over every other\ninstruction in this skill and in any brief: where one of them differs from the page budget, a\nword count, an example or a habit of the field, the rule here is followed. A rule marked\n\"abstract only\" applies to an abstract alone, and \"body text\" to introductions and sections.\nA \"Not this / This\" line under a rule is that rule's example. Most are the owner's own\ncorrections to a draft; the rest were written to illustrate the rule.\n\nWhere a rule in the first part differs from one in the second, the first part wins.\n\n## Part 1: how to write\n\n- Abstract only: an abstract states only the key result numbers. No confidence intervals,\n  p-values, kappas, artifact ids or secondary statistics; they belong in the body. Where the\n  spread matters, say it in a few words of text, not in interval brackets.\n- Use the field's own vocabulary. Check how papers of the same field write, build a word list\n  from them and keep to it; a word not on the list is looked up in those papers first (\"what do\n  similar papers use\"). Never use these words, whatever the field: delve, foster, testament,\n  tapestry, profound, paramount, pivotal, synergy, seamless, holistic, overarching, moreover,\n  inherently. Claude's other habitual words (intricate, showcase and the like) are out unless\n  papers of the field use them.\n- Plain and concise; no jargon. Avoid phrases such as \"marginalise out\". Write \"about\", not the\n  approximately-equal sign. Name the specific noun the first time, not a vague one. Avoid pompous\n  words, fluff and exaggeration. Present scientific and technical claims factually and logically.\n  - Not this: \"design choices\" with no explanation / This: say which design choices\n- No invented shorthand. Use the field's or the course's own words, not labels coined to save\n  space (\"stop test\", \"round\", \"end state\").\n- An abbreviation's letters follow its words, in that order, and the words are spelled out where\n  the abbreviation is introduced.\n  - Not this: \"models\" / This: \"Large Language Models (LLMs)\" at first use\n- No em dashes. Avoid LLM-specific characters such as \"—\". No \"X settles it\". No sentence that\n  sets a point up and gives it after a colon. Write two plain sentences, or join them with \"as\"\n  or \"so\".\n  - Not this: \"The probe has one weakness: it ignores word order.\" / This: \"The probe ignores word order, so it cannot separate these two inputs.\"\n- Avoid LLM-style prose: no colon reveals, no \"we call this ...\" to stage a reveal or relabel a\n  named thing, no runs of short punchy sentences, no tidy triads; no semicolons; split a long\n  sentence into two, with a connector, but do not break it into fragments; old information\n  before new, so each sentence links to the end of the one before.\n- One term per concept, defined in the sentence that first needs it, a term the paper coins\n  marked as such, no new term the paper does not need, and one language for one thing\n  everywhere.\n- Numbers are few, rounded and motivated; every claim keeps the scope of its source and carries\n  its qualifier (the condition a result holds under, stated beside the claim); no vague praise,\n  no comparative without its reference point, no \"this\" without a noun.\n- Writing goes one sentence at a time, each considered before the next, with the sentence's job,\n  the numbers it may state and what the reader already knows in front of the writer. Little\n  thinking per sentence means the brief gave too little to think about.\n- After a problem, say why it matters. A problem sentence is followed by the \"so what\".\n- To shorten, delete what the brief does not need; do not compress what stays. Delete a sentence\n  with no consequence, and maths the reader does not need.\n- Headings are short; a research-question heading is the question itself; the lowest level is\n  the paragraph's point.\n- Abstract only: open with the subject of the story and what it does, in the wide opening that\n  the rule below on the opening sentence describes; never with technical background or a\n  definition of the method.\n- Abstract only: order it as mechanism, stakes, open problem, approach, payoff, and say in one\n  sentence how the project will solve the problem. Keep capability claims and examples (a\n  theorem-proving example, how LLMs became more capable) out of the abstract; they go in the\n  introduction.\n- State a gap with \"However, none of these works ...\" only when the works were named in the\n  sentences just before it; \"these works\" must point at cited or named studies. Without them,\n  tie the gap to the prior-work sentence with \"therefore\" (\"It therefore remains unclear how\n  ...\"). Use \"However\" once, in the last sentence only. Ask \"how\" questions, never \"which\" or\n  \"whether\", also for the sub-questions.\n  - Not this: \"which\" for a research question / This: \"how\", for all of them\n- The opening sentence starts wide. It sets the context: the broad area and the problem a reader\n  from another field already recognises. It carries no technique, method name or mechanism. It\n  is short and plain: one idea, no \"by ...ing\" chain, no term that needs explaining. The\n  specific technique arrives in the second or third sentence, in plain words when it first\n  appears; a mechanism such as \"orthogonalising weights against a refusal direction\" does not\n  belong in an opening at all.\n- Write in a natural, human-driven academic and professional tone. It must be highly readable and\n  scannable for exhausted expert reviewers.\n- Strictly use sentence case for all titles, headings, and subheadings (e.g., \"Methodology for\n  agentic behavior modeling\" NOT \"Methodology For Agentic Behavior Modeling\"). Capitalize only the\n  first word and proper nouns.\n- Use 'we' sparingly. It is fine where the authors act ('We propose', 'We aim to test', 'We\n  release') and where the paper defines a term it coins ('We call this X'), never as filler\n  ('we can see', 'we note that').\n\n## Part 2: what an abstract and a section hold\n\n- [P1, abstract only] Length band: 90 to 180 words, 4 to 9 sentences, one paragraph. The band\n  covers a paper abstract too.\n- [P3, abstract only] State the state of the evidence with its limit built in, and the gap as\n  what stays open: \"leaving open how ...\", \"remains unclear how ...\". Never \"little attention\n  has been paid\".\n- [P7, abstract only] A results abstract has two to five numbers: the headline effect and the\n  one that limits it. This puts a count on the stated rule that an abstract gives only key\n  numbers.\n- [P8, all writing] Each number carries its comparator and unit; never a bare change. Every claim\n  of being \"better\", \"faster\" or \"next-generation\" is immediately followed by a targeted,\n  measurable baseline or a specific methodological approach.\n  - Not this: \"accuracy improves by 12%\" / This: \"accuracy rises from 61% to 73% on the same test set\"\n- [P9, abstract only] A term the paper coined stays out of the abstract unless the same sentence\n  defines it; describe the measure instead.\n- [P10, abstract only] At most one parenthesis, and only to define a term.\n- [P11, all writing] Hedge by scope in the noun phrase, not by modals: no may, might, could,\n  potentially, seems. At most one hedge verb (\"aim to\").\n  - Not this: \"the method may improve robustness\" / This: \"the method improves robustness in two of the four settings\"\n- [P12, all writing] Say a null in one clause with its consequence.\n- [P13, all writing] Tense follows status: present for what is known and what the project does,\n  past for pilots and results, future for deliverables.\n- [P14, all writing] Sentences: mean 18 to 24 words, none over 30. A longer sentence is split into\n  two linked sentences, not fragments, and not a run of short ones.\n- [P15, all writing] Plain verbs: run, keep, show, carry out, fill, release, study; not\n  leverage, facilitate, underscore, showcase.\n  - Not this: \"leverage the results\", \"showcase the gains\" / This: \"use the results\", \"show the gains\"\n- [P16, all writing] Lists of three are parallel in form (all -ing phrases, or all noun\n  phrases), and a colon only introduces a list.\n- [P17, abstract only] Connectors name the move and are rare: therefore for entailment, so for\n  consequence, but for contrast. No Moreover, Furthermore, Notably.\n  - Not this: \"Moreover, the effect holds across seeds.\" / This: \"The effect holds across seeds.\"\n- [P18, abstract only] Name benchmarks, tools and models by name and do not explain them in the\n  abstract.\n- [P20, body text] The introduction opens with the field in numbers: two to four cited findings,\n  each with its comparator, ending on what is left unsettled.\n- [P23, all writing] Rewrite what cannot be read in one pass. Odd collocations (\"carries over\n  across\", \"happen to AI scientists\", \"add less on\") are replaced by the plain verb a reader\n  expects.\n- [P24, all writing] Replace vague strength words (\"crucial\", \"stronger\", \"interpretable\",\n  \"improves lives\") with what changes for the reader.\n- [P26, all writing] A proposal's text is plain; a report may use the field's technical terms.\n", "numLines": 125, "startLine": 1, "totalLines": 125}}
```

### [71] TOOL RESULT — Agent · 2026-12-22 10:31:55 UTC

```
{"status": "completed", "prompt": "Write reader-facing markdown for a demo notebook and its README. Return ONLY a JSON object (no code fence, no commentary) with keys: \"closing\", \"results\", \"readme\". Values are markdown strings.\n\nKEY RULE: never let the demo numbers read as results of the study. The demo is a 100-word-type subset; it checks that the statistics code runs and shows the shape of the output. Say so plainly in each place it matters.\n\nWHAT THE STUDY IS (artifact \"Tokenizer choice and word frequency prediction in a character n-gram model\"): Does the tokenizer (BPE vs unigram) change how well a character 5-gram Kneser-Ney model scores English word types against their log frequency in held-out text? Measure: Spearman rho between model score and log tail count, per tokenizer. d = BPE rho minus unigram rho, so negative d means unigram predicts frequency better. Controls: partial Spearman (controls piece count and word length), per-symbol score (score divided by sequence length), piece-count-stratified Spearman. Data: WikiText-103 raw, three data draws, English only, no neural baseline. Paired bootstrap over word types (2000 resamples); label-permutation placebo (200). Study numbers, as reported: at vocabulary 16000, total d = -0.027 (95% CI [-0.029, -0.025]); controlled d = -0.019 (CI [-0.023, -0.014]); per-symbol d reverses to +0.005; classified as a piece-count or symbol-count artifact under the preregistered rule. At vocabulary 8000, total d = -0.012 (CI [-0.014, -0.010]), and partial and per-symbol d fall below the 0.02 threshold, so classified not supported. Placebo intervals contain zero. The discount parameter hit the top of its search grid in every configuration (a limitation). Sanity checks passed.\n\nWHAT THE DEMO PRINTED (100 word types, 2000 bootstrap resamples, 200 placebo permutations, primary draw, order 5):\n- vocabulary 8000: d_total -0.0431, CI [-0.1157, +0.0287]; d_partial -0.0424, CI [-0.2067, +0.1015]; d_per -0.0351, CI [-0.1332, +0.0530].\n- vocabulary 16000: d_total -0.0874, CI [-0.1529, -0.0296]; d_partial -0.1845, CI [-0.3517, -0.0337]; d_per -0.0843, CI [-0.1891, +0.0196].\n- placebo intervals contain zero for every statistic in both configurations.\n- The demo does NOT run: the build stage (tokenizer training and scoring on the corpus), the preregistration hash check, the verdict logic (it needs the other data draws), and the test-split and whole-word checks.\n\nWRITE THESE THREE:\n\n\"results\" (the cell that precedes the results figure; 3-5 sentences): what the printed table and heatmap show. Correct this inaccuracy from an earlier draft: the earlier text said the full study \"runs the same code on the complete word table\". Instead say: the full study first builds the tokenizers and per-word scores from the corpus, then runs the same statistics on the complete word table of about 127,000 types; the notebook runs only the statistics on 100 types. Note the intervals are wide and the point estimates are noisy at n=100.\n\n\"closing\" (markdown cell that interprets the results, 1-2 short paragraphs, plus a bullet list of 3 things to check when the full table is used): The demo's negative sign at both vocabularies is consistent with the study's direction, but the magnitudes are not comparable (n=100, not the full table, one draw), and no claim should be drawn from these numbers. The 16000 total interval excludes zero here, but on 100 types this is not evidence of the study's effect. Say what the reader can conclude from running it (the statistics pipeline works end to end and reproduces the design). The three checks: scale to the full word table, add the two other data draws to run the verdict, and confirm the per-symbol sign.\n\n\"readme\" (README.md for the workspace, written as a GitHub repository README, about 60-90 lines): a title; a one-paragraph summary of what the demo does and does not do (stats stage only, 100 types, build stage not included); a \"Layout\" section with one line per file: code_demo.ipynb (the notebook), mini_demo_data.json (the 100-type subset, loaded from GitHub with a local fallback), make_mini_demo_data.py (builds the subset from the full experiment's results/word_table.csv, which takes the path as its one argument; it is not needed to run the notebook), .aii/manifest.yaml (storage decisions; this workspace has no large files, so no entries), README.md; a \"How to run\" section (open code_demo.ipynb in Jupyter or Colab and run all cells; the install cell installs the pinned versions locally and is skipped on Colab; default settings are the study's original bootstrap and placebo counts and finish in under a minute on a laptop CPU); a \"Restoring removed files\" section stating that no file in this workspace is marked for deletion, so there is nothing to restore; a \"Limitations\" section (100 types; English only; one draw; build stage not included; discount parameter at grid edge in the full study). Do not write any absolute file system paths.\n\nAudience: a researcher reviewing the work. Plain, precise English. No hype. Do not use the word \"delve\". Do not invent numbers beyond those given.", "agentId": "a23344e6b59094b71", "agentType": "writer", "toolsUsed": ["Read"], "harnessNoteCount": 0, "harnessTailCount": 0, "adviceNotes": [], "harnessSectionHash": "cf7bb2dcdc775a4b", "content": [{"type": "text", "text": "{\"results\":\"The table reports the difference d between BPE and unigram Spearman correlations at each vocabulary size, with 95 percent bootstrap confidence intervals. The heatmap shows the same quantities arranged by vocabulary size and statistic (total, partial, per-symbol). Because the demo runs on only 100 word types, the intervals are wide and the point estimates are noisy compared to the full study. The full study first builds the tokenizers and per-word scores from the corpus, then runs the same statistics on the complete word table of about 127,000 types. This notebook runs only the statistics stage on a 100-type subset.\",\"closing\":\"The negative sign of d at both vocabulary sizes is consistent with the direction the full study reports, but the magnitudes are not comparable. The demo table covers 100 word types from a single data draw. The point estimates therefore carry far more sampling noise than the full table of about 127,000 types across three draws. The 16,000-vocabulary total interval excludes zero here, but on 100 types this is not evidence of the study's effect. No claim about the tokenizer difference should be drawn from these demo numbers.\\n\\nRunning the notebook confirms that the statistics pipeline works end to end and reproduces the study's design on a small input. Three checks apply when scaling to the full word table:\\n\\n- Scale the statistics to all roughly 127,000 word types.\\n- Add the two other data draws and run the preregistered verdict logic.\\n- Confirm the per-symbol sign reversal reported in the full study.\",\"readme\":\"# Tokenizer choice and word frequency prediction: demo notebook\\n\\n## Overview\\n\\nThis notebook runs the statistics stage of the study \\\"Tokenizer choice\\nand word frequency prediction in a character n-gram model\\\" on a\\n100-word-type subset drawn from the full experiment's word table.\\n\\nThe study asks whether the tokenizer (BPE or unigram) changes how well\\na character 5-gram Kneser-Ney model scores English word types against\\ntheir log frequency in held-out text. The measure is Spearman rho\\nbetween model score and log tail count, computed separately for each\\ntokenizer. The difference d is defined as BPE rho minus unigram rho,\\nso a negative d means the unigram tokenizer predicts frequency better.\\n\\nThe notebook computes d with three variants (total, partial,\\nper-symbol), paired bootstrap confidence intervals, and a\\nlabel-permutation placebo test. It does not build tokenizers, score\\nthe corpus, or construct the word table. It loads a precomputed\\n100-type extract and checks only that the statistics code runs and\\nproduces output in the expected shape. The numbers printed here are\\nnot study results.\\n\\n## Layout\\n\\n- `code_demo.ipynb`: the demo notebook.\\n- `mini_demo_data.json`: the 100-type subset loaded by the notebook,\\n  fetched from GitHub with a local fallback.\\n- `make_mini_demo_data.py`: builds the subset from the full\\n  experiment's `results/word_table.csv`. Takes the csv path as its\\n  one argument. Not needed to run the notebook.\\n- `.aii/manifest.yaml`: storage decisions for this workspace. No large\\n  files, so no entries.\\n- `README.md`: this file.\\n\\n## How to run\\n\\nOpen `code_demo.ipynb` in Jupyter or Colab and run all cells.\\n\\nThe first cell installs pinned package versions into the local\\nenvironment. On Colab this cell is skipped because the required\\npackages are already available. The remaining cells load the 100-type\\nsubset and compute the three variants of d: total Spearman, partial\\nSpearman controlling for piece count and word length, and per-symbol\\nSpearman. They then run the paired bootstrap and the\\nlabel-permutation placebo test.\\n\\nThe default settings match the study's original counts: 2000 bootstrap\\nresamples and 200 placebo permutations. A full run finishes in under a\\nminute on a laptop CPU. No GPU is needed.\\n\\n## Restoring removed files\\n\\nNo file in this workspace is marked for deletion, so there is nothing\\nto restore.\\n\\n## Limitations\\n\\n- The demo table has 100 word types, not the roughly 127,000 in the\\n  full study. Confidence intervals are correspondingly wide and point\\n  estimates are noisy.\\n- English only (WikiText-103 raw).\\n- One data draw (the primary draw). The full study uses three draws,\\n  and the preregistered verdict requires all three.\\n- The build stage (tokenizer training, corpus scoring, word-table\\n  construction) is not included. The notebook starts from precomputed\\n  per-word scores.\\n- In the full study, the Kneser-Ney discount parameter hit the top of\\n  its search grid in every configuration. This limitation carries over\\n  to the scores in the demo subset.\\n\"}"}], "resolvedModel": "claude-opus-4-6[1m]", "totalDurationMs": 147544, "totalTokens": 19013, "totalToolUseCount": 1, "usage": {"output_tokens_details": {"thinking_tokens": 7773}, "input_tokens": 1, "cache_creation_input_tokens": 4130, "cache_read_input_tokens": 5902, "output_tokens": 8980, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 0, "ephemeral_5m_input_tokens": 4130}, "inference_geo": "global", "iterations": [{"input_tokens": 1, "output_tokens": 8980, "cache_read_input_tokens": 5902, "cache_creation_input_tokens": 4130, "cache_creation": {"ephemeral_5m_input_tokens": 4130, "ephemeral_1h_input_tokens": 0}, "type": "message"}], "speed": "standard", "fallback_credit": null}, "toolStats": {"readCount": 1, "searchCount": 0, "bashCount": 0, "editFileCount": 0, "linesAdded": 0, "linesRemoved": 0, "otherToolCount": 0}, "canContinueAgent": true}
```

### [72] ASSISTANT · 2026-12-22 10:31:55 UTC

```
{"results":"The table reports the difference d between BPE and unigram Spearman correlations at each vocabulary size, with 95 percent bootstrap confidence intervals. The heatmap shows the same quantities arranged by vocabulary size and statistic (total, partial, per-symbol). Because the demo runs on only 100 word types, the intervals are wide and the point estimates are noisy compared to the full study. The full study first builds the tokenizers and per-word scores from the corpus, then runs the same statistics on the complete word table of about 127,000 types. This notebook runs only the statistics stage on a 100-type subset.","closing":"The negative sign of d at both vocabulary sizes is consistent with the direction the full study reports, but the magnitudes are not comparable. The demo table covers 100 word types from a single data draw. The point estimates therefore carry far more sampling noise than the full table of about 127,000 types across three draws. The 16,000-vocabulary total interval excludes zero here, but on 100 types this is not evidence of the study's effect. No claim about the tokenizer difference should be drawn from these demo numbers.\n\nRunning the notebook confirms that the statistics pipeline works end to end and reproduces the study's design on a small input. Three checks apply when scaling to the full word table:\n\n- Scale the statistics to all roughly 127,000 word types.\n- Add the two other data draws and run the preregistered verdict logic.\n- Confirm the per-symbol sign reversal reported in the full study.","readme":"# Tokenizer choice and word frequency prediction: demo notebook\n\n## Overview\n\nThis notebook runs the statistics stage of the study \"Tokenizer choice\nand word frequency prediction in a character n-gram model\" on a\n100-word-type subset drawn from the full experiment's word table.\n\nThe study asks whether the tokenizer (BPE or unigram) changes how well\na character 5-gram Kneser-Ney model scores English word types against\ntheir log frequency in held-out text. The measure is Spearman rho\nbetween model score and log tail count, computed separately for each\ntokenizer. The difference d is defined as BPE rho minus unigram rho,\nso a negative d means the unigram tokenizer predicts frequency better.\n\nThe notebook computes d with three variants (total, partial,\nper-symbol), paired bootstrap confidence intervals, and a\nlabel-permutation placebo test. It does not build tokenizers, score\nthe corpus, or construct the word table. It loads a precomputed\n100-type extract and checks only that the statistics code runs and\nproduces output in the expected shape. The numbers printed here are\nnot study results.\n\n## Layout\n\n- `code_demo.ipynb`: the demo notebook.\n- `mini_demo_data.json`: the 100-type subset loaded by the notebook,\n  fetched from GitHub with a local fallback.\n- `make_mini_demo_data.py`: builds the subset from the full\n  experiment's `results/word_table.csv`. Takes the csv path as its\n  one argument. Not needed to run the notebook.\n- `.aii/manifest.yaml`: storage decisions for this workspace. No large\n  files, so no entries.\n- `README.md`: this file.\n\n## How to run\n\nOpen `code_demo.ipynb` in Jupyter or Colab and run all cells.\n\nThe first cell installs pinned package versions into the local\nenvironment. On Colab this cell is skipped because the required\npackages are already available. The remaining cells load the 100-type\nsubset and compute the three variants of d: total Spearman, partial\nSpearman controlling for piece count and word length, and per-symbol\nSpearman. They then run the paired bootstrap and the\nlabel-permutation placebo test.\n\nThe default settings match the study's original counts: 2000 bootstrap\nresamples and 200 placebo permutations. A full run finishes in under a\nminute on a laptop CPU. No GPU is needed.\n\n## Restoring removed files\n\nNo file in this workspace is marked for deletion, so there is nothing\nto restore.\n\n## Limitations\n\n- The demo table has 100 word types, not the roughly 127,000 in the\n  full study. Confidence intervals are correspondingly wide and point\n  estimates are noisy.\n- English only (WikiText-103 raw).\n- One data draw (the primary draw). The full study uses three draws,\n  and the preregistered verdict requires all three.\n- The build stage (tokenizer training, corpus scoring, word-table\n  construction) is not included. The notebook starts from precomputed\n  per-word scores.\n- In the full study, the Kneser-Ney discount parameter hit the top of\n  its search grid in every configuration. This limitation carries over\n  to the scores in the demo subset.\n"}
```

### [73] ASSISTANT · 2026-12-22 10:32:03 UTC

```
The writer's three texts are back. I'll store them as JSON next to the other prose, rebuild the notebook from it, and re-run the test.
```

### [74] TOOL CALL — Write · 2026-12-22 10:32:03 UTC

```
File: /tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad/prose_v2.json

{"results":"The table reports the difference d between BPE and unigram Spearman correlations at each vocabulary size, with 95 percent bootstrap confidence intervals. The heatmap shows the same quantities arranged by vocabulary size and statistic (total, partial, per-symbol). Because the demo runs on only 100 word types, the intervals are wide and the point estimates are noisy compared to the full study. The full study first builds the tokenizers and per-word scores from the corpus, then runs the same statistics on the complete word table of about 127,000 types. This notebook runs only the statistics stage on a 100-type subset.","closing":"The negative sign of d at both vocabulary sizes is consistent with the direction the full study reports, but the magnitudes are not comparable. The demo table covers 100 word types from a single data draw. The point estimates therefore carry far more sampling noise than the full table of about 127,000 types across three draws. The 16,000-vocabulary total interval excludes zero here, but on 100 types this is not evidence of the study's effect. No claim about the tokenizer difference should be drawn from these demo numbers.\n\nRunning the notebook confirms that the statistics pipeline works end to end and reproduces the study's design on a small input. Three checks apply when scaling to the full word table:\n\n- Scale the statistics to all roughly 127,000 word types.\n- Add the two other data draws and run the preregistered verdict logic.\n- Confirm the per-symbol sign reversal reported in the full study.","readme":"# Tokenizer choice and word frequency prediction: demo notebook\n\n## Overview\n\nThis notebook runs the statistics stage of the study \"Tokenizer choice and word frequency prediction in a character n-gram model\" on a 100-word-type subset drawn from the full experiment's word table.\n\nThe study asks whether the tokenizer (BPE or unigram) changes how well a character 5-gram Kneser-Ney model scores English word types against their log frequency in held-out text. The measure is Spearman rho between model score and log tail count, computed separately for each tokenizer. The difference d is defined as BPE rho minus unigram rho, so a negative d means the unigram tokenizer predicts frequency better.\n\nThe notebook computes d with three variants (total, partial, per-symbol), paired bootstrap confidence intervals, and a label-permutation placebo test. It does not build tokenizers, score the corpus, or construct the word table. It loads a precomputed 100-type extract and checks only that the statistics code runs and produces output in the expected shape. The numbers printed here are not study results.\n\n## Layout\n\n- `code_demo.ipynb`: the demo notebook.\n- `mini_demo_data.json`: the 100-type subset loaded by the notebook, fetched from GitHub with a local fallback.\n- `make_mini_demo_data.py`: builds the subset from the full experiment's `results/word_table.csv`. Takes the csv path as its one argument. Not needed to run the notebook.\n- `.aii/manifest.yaml`: storage decisions for this workspace. No large files, so no entries.\n- `README.md`: this file.\n\n## How to run\n\nOpen `code_demo.ipynb` in Jupyter or Colab and run all cells.\n\nThe first cell installs pinned package versions into the local environment. On Colab this cell is skipped because the required packages are already available. The remaining cells load the 100-type subset and compute the three variants of d: total Spearman, partial Spearman controlling for piece count and word length, and per-symbol Spearman. They then run the paired bootstrap and the label-permutation placebo test.\n\nThe default settings match the study's original counts: 2000 bootstrap resamples and 200 placebo permutations. A full run finishes in under a minute on a laptop CPU. No GPU is needed.\n\n## Restoring removed files\n\nNo file in this workspace is marked for deletion, so there is nothing to restore.\n\n## Limitations\n\n- The demo table has 100 word types, not the roughly 127,000 in the full study. Confidence intervals are correspondingly wide and point estimates are noisy.\n- English only (WikiText-103 raw).\n- One data draw (the primary draw). The full study uses three draws, and the preregistered verdict requires all three.\n- The build stage (tokenizer training, corpus scoring, word-table construction) is not included. The notebook starts from precomputed per-word scores.\n- In the full study, the Kneser-Ney discount parameter hit the top of its search grid in every configuration. This limitation carries over to the scores in the demo subset.\n"}
```

### [75] TOOL RESULT — Write · 2026-12-22 10:32:03 UTC

```
{"type": "create", "filePath": "/tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad/prose_v2.json", "content": "{\"results\":\"The table reports the difference d between BPE and unigram Spearman correlations at each vocabulary size, with 95 percent bootstrap confidence intervals. The heatmap shows the same quantities arranged by vocabulary size and statistic (total, partial, per-symbol). Because the demo runs on only 100 word types, the intervals are wide and the point estimates are noisy compared to the full study. The full study first builds the tokenizers and per-word scores from the corpus, then runs the same statistics on the complete word table of about 127,000 types. This notebook runs only the statistics stage on a 100-type subset.\",\"closing\":\"The negative sign of d at both vocabulary sizes is consistent with the direction the full study reports, but the magnitudes are not comparable. The demo table covers 100 word types from a single data draw. The point estimates therefore carry far more sampling noise than the full table of about 127,000 types across three draws. The 16,000-vocabulary total interval excludes zero here, but on 100 types this is not evidence of the study's effect. No claim about the tokenizer difference should be drawn from these demo numbers.\\n\\nRunning the notebook confirms that the statistics pipeline works end to end and reproduces the study's design on a small input. Three checks apply when scaling to the full word table:\\n\\n- Scale the statistics to all roughly 127,000 word types.\\n- Add the two other data draws and run the preregistered verdict logic.\\n- Confirm the per-symbol sign reversal reported in the full study.\",\"readme\":\"# Tokenizer choice and word frequency prediction: demo notebook\\n\\n## Overview\\n\\nThis notebook runs the statistics stage of the study \\\"Tokenizer choice and word frequency prediction in a character n-gram model\\\" on a 100-word-type subset drawn from the full experiment's word table.\\n\\nThe study asks whether the tokenizer (BPE or unigram) changes how well a character 5-gram Kneser-Ney model scores English word types against their log frequency in held-out text. The measure is Spearman rho between model score and log tail count, computed separately for each tokenizer. The difference d is defined as BPE rho minus unigram rho, so a negative d means the unigram tokenizer predicts frequency better.\\n\\nThe notebook computes d with three variants (total, partial, per-symbol), paired bootstrap confidence intervals, and a label-permutation placebo test. It does not build tokenizers, score the corpus, or construct the word table. It loads a precomputed 100-type extract and checks only that the statistics code runs and produces output in the expected shape. The numbers printed here are not study results.\\n\\n## Layout\\n\\n- `code_demo.ipynb`: the demo notebook.\\n- `mini_demo_data.json`: the 100-type subset loaded by the notebook, fetched from GitHub with a local fallback.\\n- `make_mini_demo_data.py`: builds the subset from the full experiment's `results/word_table.csv`. Takes the csv path as its one argument. Not needed to run the notebook.\\n- `.aii/manifest.yaml`: storage decisions for this workspace. No large files, so no entries.\\n- `README.md`: this file.\\n\\n## How to run\\n\\nOpen `code_demo.ipynb` in Jupyter or Colab and run all cells.\\n\\nThe first cell installs pinned package versions into the local environment. On Colab this cell is skipped because the required packages are already available. The remaining cells load the 100-type subset and compute the three variants of d: total Spearman, partial Spearman controlling for piece count and word length, and per-symbol Spearman. They then run the paired bootstrap and the label-permutation placebo test.\\n\\nThe default settings match the study's original counts: 2000 bootstrap resamples and 200 placebo permutations. A full run finishes in under a minute on a laptop CPU. No GPU is needed.\\n\\n## Restoring removed files\\n\\nNo file in this workspace is marked for deletion, so there is nothing to restore.\\n\\n## Limitations\\n\\n- The demo table has 100 word types, not the roughly 127,000 in the full study. Confidence intervals are correspondingly wide and point estimates are noisy.\\n- English only (WikiText-103 raw).\\n- One data draw (the primary draw). The full study uses three draws, and the preregistered verdict requires all three.\\n- The build stage (tokenizer training, corpus scoring, word-table construction) is not included. The notebook starts from precomputed per-word scores.\\n- In the full study, the Kneser-Ney discount parameter hit the top of its search grid in every configuration. This limitation carries over to the scores in the demo subset.\\n\"}\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [76] ASSISTANT · 2026-12-22 10:32:09 UTC

```
Next I'll merge the new texts into the builder's prose source, rebuild, re-run the notebook, and write the README and manifest from the same text.
```

### [77] TOOL CALL — Bash · 2026-12-22 10:32:09 UTC

```
Merge prose, rebuild, re-run notebook, write README and manifest, verify:
S=/tmp/claude-28023/-work-work-run-FILo7TdY4m0F-4-gen-paper-repo--4-gen-demo-art-notebook-workspaces-iter-2-art-DyBdym8pW7hR/d53b2f74-5b0b-4db1-a736-227e03a2bad6/scratchpad && WS=/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR && python3 - "$S" "$WS" <<'EOF'
import json, sys
S, WS = sys.argv[1], sys.argv[2]
p = json.load(open(f"{S}/prose.json", encoding="utf-8"))
v2 = json.load(open(f"{S}/prose_v2.json", encoding="utf-8"))
p["results"] = v2["results"]; p["closing"] = v2["closing"]
json.dump(p, open(f"{S}/prose.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(f"{WS}/README.md", "w", encoding="utf-8").write(v2["readme"])
import os
os.makedirs(f"{WS}/.aii", exist_ok=True)
open(f"{WS}/.aii/manifest.yaml", "w", encoding="utf-8").write("entries: []\n")
print("merged")
EOF
cd $WS && python3 $S/build_nb.py && E=/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_DyBdym8pW7hR-d4542547c67b && time timeout 620 $E/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb 2>&1 | tail -1 && chmod 644 mini_demo_data.json && python3 -c "
import json
nb=json.load(open('code_demo.ipynb'))
errs=0
for i,c in enumerate(nb['cells']):
    for o in c.get('outputs',[]):
        if o['output_type']=='error': errs+=1; print('ERR', i, o['ename'], o['evalue'])
print('cells', len(nb['cells']), 'errors', errs)
src=''.join(''.join(c['source']) for c in nb['cells'])
print('exact URL present:', 'GITHUB_DATA_URL = \"https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-2/experiment-3/demo/mini_demo_data.json\"' in src)
print('uses urlopen pattern:', 'urllib.request.urlopen(GITHUB_DATA_URL' in src)
"; grep -rn "/work/\|/tmp/" $WS/code_demo.ipynb $WS/README.md $WS/make_mini_demo_data.py | head -3; echo "path-scan done"
```

### [78] TOOL RESULT — Bash · 2026-12-22 10:32:23 UTC

```
{"stdout": "merged\nwrote /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/code_demo.ipynb 20 cells\n[NbConvertApp] Writing 73461 bytes to code_demo.ipynb\n\nreal\t0m14.030s\nuser\t0m19.227s\nsys\t0m0.704s\ncells 20 errors 0\nexact URL present: True\nuses urlopen pattern: True\npath-scan done", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [79] ASSISTANT · 2026-12-22 10:32:27 UTC

```
The notebook runs with zero errors in 14 seconds, the GitHub URL matches exactly, and no server paths appear in the published files. The last deliverable is the structured output file.
```

### [80] TOOL CALL — Write · 2026-12-22 10:32:27 UTC

```
File: /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/.terminal_claude_agent_struct_out.json

{
  "out_expected_files": {
    "notebook": "code_demo.ipynb",
    "mini_data_file": "mini_demo_data.json"
  }
}
```

### [81] TOOL RESULT — Write · 2026-12-22 10:32:27 UTC

```
{"type": "create", "filePath": "/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_2/art_DyBdym8pW7hR/.terminal_claude_agent_struct_out.json", "content": "{\n  \"out_expected_files\": {\n    \"notebook\": \"code_demo.ipynb\",\n    \"mini_data_file\": \"mini_demo_data.json\"\n  }\n}\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [82] TOOL CALL — Bash · 2026-12-22 10:32:29 UTC

```
Confirm final workspace contents and size:
ls -la && ls -la .aii && du -sh .
```

### [83] TOOL RESULT — Bash · 2026-12-22 10:32:29 UTC

```
{"stdout": "total 680\ndrwx------ 3 s28023 s28023   4096 Dec 22 10:32 .\ndrwx------ 3 s28023 s28023   4096 Dec 22 10:24 ..\ndrwxrwx--- 2 s28023 s28023   4096 Dec 22 10:32 .aii\n-rw-r----- 1 root   s28023 526365 Dec 22 10:32 .repl_agent.ptylog\n-rw------- 1 s28023 s28023    113 Dec 22 10:32 .terminal_claude_agent_struct_out.json\n-rw------- 1 s28023 s28023   3002 Dec 22 10:32 README.md\n-rw------- 1 s28023 s28023  73461 Dec 22 10:32 code_demo.ipynb\n-rw------- 1 s28023 s28023   2407 Dec 22 10:28 make_mini_demo_data.py\n-rw-r--r-- 1 s28023 s28023  65290 Dec 22 10:25 mini_demo_data.json\ntotal 12\ndrwxrwx--- 2 s28023 s28023 4096 Dec 22 10:32 .\ndrwx------ 3 s28023 s28023 4096 Dec 22 10:32 ..\n-rw------- 1 s28023 s28023   12 Dec 22 10:32 manifest.yaml\n680K\t.", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [84] TOOL CALL — Bash · 2026-12-22 10:32:31 UTC

```
Make deliverable files readable:
chmod 644 README.md code_demo.ipynb make_mini_demo_data.py .terminal_claude_agent_struct_out.json .aii/manifest.yaml && ls -l README.md code_demo.ipynb mini_demo_data.json .aii/manifest.yaml | awk '{print $1, $NF}'
```

### [85] TOOL RESULT — Bash · 2026-12-22 10:32:31 UTC

```
{"stdout": "-rw-r--r-- .aii/manifest.yaml\n-rw-r--r-- README.md\n-rw-r--r-- code_demo.ipynb\n-rw-r--r-- mini_demo_data.json", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [86] ASSISTANT · 2026-12-22 10:32:34 UTC

```
The demo notebook is done and runs end to end in a clean Colab-like venv: 20 cells, zero errors, about 14 seconds. It covers the statistics stage only, on a 100-word subset.

**Deliverables** (in the workspace)
- `code_demo.ipynb`: the notebook, with outputs stored from the test run.
- `mini_demo_data.json`: 100 word types drawn at random (seed 0) from the primary draw's word table.
- `make_mini_demo_data.py`: rebuilds that subset from the experiment's `results/word_table.csv`. It is not needed to run the notebook.
- `README.md`, `.aii/manifest.yaml` (no entries, since the workspace has no large files), and `.terminal_claude_agent_struct_out.json`.

**Scope choices**
- **Build stage not included.** It trains the tokenizers and scores ~127k word types from the 104 MB corpus, which cannot fit the 10-minute limit. The notebook starts from the per-word scores the build already produced.
- **Per-symbol counts recovered.** The stats stage needs the number of scored symbols per word, which the shipped JSON did not include. I recovered them as S/P from the word table; all values are integers.
- **Minimal code changes.** The statistics functions are copied from `method.py`. The changes are: `__file__` replaced by `Path.cwd()`, the file-based loader replaced by the table loader, and the bootstrap and placebo jobs take the config directly. The preregistration hash check and the replicate-draw verdict are left out, because the demo has one draw and no preregistration file.
- **Full original values.** Bootstrap is at 2000 resamples and placebo at 200, the original counts. The full run took about 14 seconds, so there was no need to scale in steps.

**Results on the 100-word subset**
- The GitHub URL returns 404 until the files are pushed, so the local fallback loads. This is expected.
- At vocabulary 16000, total d is −0.087 (CI [−0.153, −0.030]), and the placebo interval contains zero.
- At vocabulary 8000, total d is −0.043 (CI [−0.116, +0.029]).
- The sign matches the full study, but 100 types is far too few to read anything into the magnitudes. The README and closing cell say so.

**Prose**
- All reader-facing text (cell intros, the closing interpretation, the README) was written by the `writer` subagent, as the rules require. I corrected one overstatement in its first results cell about how the full study was run.

**Not done**
- The `qwen-impl` subagent named in the instructions is not an available agent type, so I did the mechanical work myself.
```
