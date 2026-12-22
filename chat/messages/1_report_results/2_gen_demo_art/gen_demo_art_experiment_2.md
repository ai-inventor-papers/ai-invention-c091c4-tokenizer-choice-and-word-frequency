# gen_demo_art_experiment_2 — report_results

> Phase: `gen_paper_repo` · `gen_demo_art`
> Run: `gen_paper_repo_9e6d283d6882` — Subword tokenizer choice changes character n-gram frequency prediction
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `gen_demo_art_experiment_2` (terminal_claude_agent, claude-haiku-5-5)

### [1] CONFIG · 2026-12-22 10:24:18 UTC

```
model: Claude Haiku 5.5 | effort: high | permission: bypassPermissions
```

### [2] SYSTEM-USER prompt · 2026-12-22 10:24:24 UTC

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
Your workspace: `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/`:
GOOD: `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/file.py`, `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace

Put downloads, unpacked archives, caches and intermediate files in `/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/scratch/`. A folder named `scratch` is never kept, anywhere: whatever a later step or a reader needs goes elsewhere in the workspace.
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
id: art_oRcl-JToH50F
type: experiment
title: BPE and unigram tokenizers vs word frequency
summary: >-
  This artifact measures whether the choice of subword tokenizer changes how much word-frequency information the segmentation
  carries. Byte-pair encoding (BPE) and unigram tokenizers were each trained at vocabulary sizes 8,000 and 16,000 on a 20-million-word
  window of English WikiText-103 training text, with the same pre-tokenizer. For each of 16,432 alphabetic lowercase word
  types (length 1 to 30) in the held-out WikiText-103 validation split, the artifact records the held-out count, the character
  length, and the number of pieces each tokenizer uses for the word alone. Statistics are the R-squared of log count on piece
  count, the Spearman rho, and the rho with word length partialled out, with 2000-resample bootstrap intervals on the BPE-minus-unigram
  differences. Outputs: results/method_out.json (all statistics), results/word_table.csv (one row per type, the handoff for
  later merging), results/report.md, and results/audit_rederive.json (an independent recomputation and a shuffled-outcome
  placebo). No character n-gram language model is trained here. Headline result: BPE pieces carry a stronger frequency signal
  than unigram pieces at both sizes; at 8k the R-squared is 0.250 for BPE and 0.133 for unigram, and the rho difference interval
  excludes the 0.02 threshold. The length-only baseline reaches R-squared 0.042, so piece counts carry frequency information
  beyond length. Limits: the training text is a 20M-word prefix, types are restricted to lowercase alphabetic words, and only
  three tokenizer-training windows were used for the repeat spread.
workspace_path: >-
  /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2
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
Raw data URL: https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json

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
GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json"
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
To test-run the notebook in a clean environment (simulating Colab), use the disposable venv at `/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_oRcl-JToH50F-8890bf72aebf`. It is on this machine's local disk, outside your workspace, which is on a slow network volume: never create a venv inside your workspace.
```bash
UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_oRcl-JToH50F-8890bf72aebf
UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv pip install -q --python /work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_oRcl-JToH50F-8890bf72aebf/bin/python jupyter ipykernel
/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_oRcl-JToH50F-8890bf72aebf/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb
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
TODO 6. Verify: (1) code_demo.ipynb contains GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json" exactly, (2) mini_demo_data.json exists, (3) uses GitHub URL pattern not just open('mini_demo_data.json').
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

### [3] ASSISTANT · 2026-12-22 10:24:26 UTC

```
I'll start by reading the workspace and the skills the task requires.
```

### [4] TOOL CALL — Bash · 2026-12-22 10:24:26 UTC

```
List workspace contents:
ls -la && find . -maxdepth 3 -not -path './scratch*' | head -100
```

### [5] TOOL CALL — Skill · 2026-12-22 10:24:26 UTC

```
aii-colab
```

### [6] TOOL RESULT — Bash · 2026-12-22 10:24:26 UTC

```
{"stdout": "total 36\ndrwx------ 3 s28026 s28026  4096 Dec 22 10:24 .\ndrwx------ 3 s28026 s28026  4096 Dec 22 10:24 ..\ndrwxrwx--- 2 s28026 s28026  4096 Dec 22 10:24 .aii\n-rw-r----- 1 root   s28026 21375 Dec 22 10:24 .repl_agent.ptylog\n.\n./.aii\n./.repl_agent.ptylog", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [7] TOOL CALL — Skill · 2026-12-22 10:24:26 UTC

```
aii-long-running-tasks
```

### [8] TOOL RESULT — Skill · 2026-12-22 10:24:26 UTC

```
{"success": true, "commandName": "aii-colab"}
```

### [9] TOOL RESULT — Skill · 2026-12-22 10:24:26 UTC

```
{"success": true, "commandName": "aii-long-running-tasks"}
```

### [10] ASSISTANT · 2026-12-22 10:24:28 UTC

```
The workspace holds only `.aii/` and a pty log, so the source script and data files must be in the artifact's own workspace. I'll check there.
```

### [11] TOOL CALL — Bash · 2026-12-22 10:24:28 UTC

```
Inspect artifact source workspace and shared cache:
ls -la /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2 2>&1; find /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2 -maxdepth 2 -exec ls -ld {} + 2>&1 | head -60; ls -la /work/work/run_FILo7TdY4m0F/.shared_cache 2>&1 | head; ls /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art 2>&1
```

### [12] TOOL RESULT — Bash · 2026-12-22 10:24:28 UTC

```
{"stdout": "total 7936\ndr-xr-xr-x 6 root root    4096 Jan  1  1970 .\ndr-xr-xr-x 5 root root    4096 Jan  1  1970 ..\ndr-xr-xr-x 2 root root    4096 Jan  1  1970 .aii\n-r--r--r-- 1 root root 1666295 Jan  1  1970 .repl_agent.ptylog\n-r--r--r-- 1 root root    2121 Jan  1  1970 .terminal_claude_agent_struct_out.json\n-r--r--r-- 1 root root    4031 Jan  1  1970 README.md\ndr-xr-xr-x 2 root root    4096 Jan  1  1970 artifacts\n-r--r--r-- 1 root root    2760 Jan  1  1970 audit_rederive.py\n-r--r--r-- 1 root root 6240713 Jan  1  1970 full_method_out.json\ndr-xr-xr-x 2 root root    4096 Jan  1  1970 logs\n-r--r--r-- 1 root root   21433 Jan  1  1970 method.py\n-r--r--r-- 1 root root   21546 Jan  1  1970 mini_method_out.json\n-r--r--r-- 1 root root   21514 Jan  1  1970 preview_method_out.json\n-r--r--r-- 1 root root    1020 Jan  1  1970 pyproject.toml\n-r--r--r-- 1 root root    4357 Jan  1  1970 reproducibility.md\ndr-xr-xr-x 2 root root    4096 Jan  1  1970 results\n-r--r--r-- 1 root root   91724 Jan  1  1970 uv.lock\ndr-xr-xr-x 6 root root    4096 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2\ndr-xr-xr-x 2 root root    4096 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/.aii\n-r--r--r-- 1 root root     197 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/.aii/manifest.yaml\n-r--r--r-- 1 root root     144 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/.aii/module_end.json\n-r--r--r-- 1 root root 1666295 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/.repl_agent.ptylog\n-r--r--r-- 1 root root    2121 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/.terminal_claude_agent_struct_out.json\n-r--r--r-- 1 root root    4031 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/README.md\ndr-xr-xr-x 2 root root    4096 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/artifacts\n-r--r--r-- 1 root root 1093885 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/artifacts/tok_bpe_16000.json\n-r--r--r-- 1 root root  534969 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/artifacts/tok_bpe_8000.json\n-r--r--r-- 1 root root 1016178 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/artifacts/tok_uni_16000.json\n-r--r--r-- 1 root root  506064 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/artifacts/tok_uni_8000.json\n-r--r--r-- 1 root root    2760 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/audit_rederive.py\n-r--r--r-- 1 root root 6240713 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/full_method_out.json\ndr-xr-xr-x 2 root root    4096 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/logs\n-r--r--r-- 1 root root    1271 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/logs/audit.log\n-r--r--r-- 1 root root    2077 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/logs/run.log\n-r--r--r-- 1 root root   21433 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/method.py\n-r--r--r-- 1 root root   21546 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/mini_method_out.json\n-r--r--r-- 1 root root   21514 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/preview_method_out.json\n-r--r--r-- 1 root root    1020 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/pyproject.toml\n-r--r--r-- 1 root root    4357 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/reproducibility.md\ndr-xr-xr-x 2 root root    4096 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/results\n-r--r--r-- 1 root root    1270 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/results/audit_rederive.json\n-r--r--r-- 1 root root   17244 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/results/method_out.json\n-r--r--r-- 1 root root    5818 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/results/report.md\n-r--r--r-- 1 root root     269 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/results/selftest.json\n-r--r--r-- 1 root root  729076 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/results/word_table.csv\n-r--r--r-- 1 root root   91724 Jan  1  1970 /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/uv.lock\nls: cannot access '/work/work/run_FILo7TdY4m0F/.shared_cache': No such file or directory\niter_1\nnotebook_workspaces", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [13] ASSISTANT · 2026-12-22 10:24:32 UTC

```
The source script and its outputs are in the artifact workspace, which is read-only. I'll read the script and the preview data.
```

### [14] TOOL CALL — Read · 2026-12-22 10:24:32 UTC

```
/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/method.py
```

### [15] TOOL RESULT — Read · 2026-12-22 10:24:32 UTC

```
{"type": "text", "file": {"filePath": "/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/method.py", "content": "#!/usr/bin/env python3\n\"\"\"Tokenizer pieces vs held-out word frequency (BPE vs unigram, 8k and 16k).\n\nPipeline (see README.md):\n  1. Corpus: WikiText-103 (raw, pinned revision). Training text = word windows of the\n     train split (seed 0 = first 20M words; seeds 1, 2 = following windows).\n     Held-out text = full validation split, used only for word counts.\n  2. Train HuggingFace `tokenizers` BPE and Unigram models at vocab 8000 and 16000 with\n     the same Whitespace pre-tokenizer and the same training file.\n  3. Word table: every held-out alphabetic lowercase type of length 1..30, with its count,\n     ln(count), character length, and the piece count each tokenizer assigns to the word alone.\n  4. Statistics: R^2 of ln(count) on piece count (linear fit), Spearman rho, length-partialled\n     Spearman rho (rank-based partial correlation), and within-length-bin OLS slopes.\n  5. Percentile bootstrap (over word types) for every statistic and for paired differences.\n  6. Robustness: count >= 2 subset. Repeats: tokenizer retraining on other train windows.\n\nUsage:\n  uv run method.py            # full run (primary seed 0, bootstrap 2000, repeats 1 and 2)\n  uv run method.py --quick    # 200k training words, 20k validation words, 200 resamples\n\"\"\"\nimport argparse\nimport gc\nimport json\nimport math\nimport re\nimport time\nfrom collections import Counter\nfrom pathlib import Path\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nfrom tokenizers import Tokenizer, models, pre_tokenizers, trainers\n\nROOT = Path(__file__).resolve().parent\nSCRATCH = ROOT / \"scratch\"\nART = ROOT / \"artifacts\"\nRES = ROOT / \"results\"\n\nDATASET = \"Salesforce/wikitext\"\nCONFIG = \"wikitext-103-raw-v1\"\nREVISION = \"b08601e04326c79dfdd32d625aee71d232d685c3\"  # resolved via HfApi().dataset_info\n\nTOKENIZERS = [(\"bpe\", 8000), (\"uni\", 8000), (\"bpe\", 16000), (\"uni\", 16000)]\nNAMES = [\"bpe_8k\", \"uni_8k\", \"bpe_16k\", \"uni_16k\"]\nPIECE_COL = {n: f\"piece_{n}\" for n in NAMES}\nBIN_MIN_TYPES = 50\nHYPOTHESIS_THRESHOLD = 0.02  # rho-difference threshold named in the artifact plan\n\nHEADER_RE = re.compile(r\"^\\s*=.*=\\s*$\")\nNON_ALPHA_RE = re.compile(r\"[^a-z]+\")\n\n\ndef line_words(line):\n    \"\"\"Normalize one raw WikiText line: drop headers, lowercase, keep a-z runs as words.\"\"\"\n    if HEADER_RE.match(line):\n        return []\n    return NON_ALPHA_RE.sub(\" \", line.lower()).split()\n\n\n# ----------------------------------------------------------------------------- corpus\ndef build_train_subsets(train_texts, windows):\n    \"\"\"One pass over the train split; writes each word window to scratch/train_subset_seed{s}.txt.\n\n    windows: {seed: (start_word, end_word)} as indices into the normalized train word stream.\n    \"\"\"\n    SCRATCH.mkdir(parents=True, exist_ok=True)\n    paths = {s: SCRATCH / f\"train_subset_seed{s}.txt\" for s in windows}\n    fhs = {s: open(paths[s], \"w\", encoding=\"utf-8\") for s in windows}\n    written = {s: 0 for s in windows}\n    max_end = max(e for _, e in windows.values())\n    g = 0\n    try:\n        for text in train_texts:\n            ws = line_words(text)\n            if not ws:\n                continue\n            for s, (a, b) in windows.items():\n                lo, hi = max(a, g), min(b, g + len(ws))\n                if lo < hi:\n                    fhs[s].write(\" \".join(ws[lo - g:hi - g]) + \"\\n\")\n                    written[s] += hi - lo\n            g += len(ws)\n            if g >= max_end:\n                break\n    finally:\n        for fh in fhs.values():\n            fh.close()\n    for s in windows:\n        if written[s] < windows[s][1] - windows[s][0]:\n            print(f\"WARNING seed {s}: window only has {written[s]} words (train stream {g})\")\n    return paths, written, g\n\n\ndef write_valid(valid_texts, n_valid_words):\n    words = []\n    for text in valid_texts:\n        words.extend(line_words(text))\n    total_tokens = len(words)\n    if n_valid_words is not None:\n        words = words[:n_valid_words]\n    SCRATCH.mkdir(parents=True, exist_ok=True)\n    with open(SCRATCH / \"valid.txt\", \"w\", encoding=\"utf-8\") as fh:\n        fh.write(\" \".join(words) + \"\\n\")\n    return Counter(words), total_tokens, len(words)\n\n\n# ----------------------------------------------------------------------------- tokenizers\ndef train_tokenizer(algo, vocab, train_path, out_json):\n    if algo == \"bpe\":\n        tok = Tokenizer(models.BPE(unk_token=\"[UNK]\"))\n        trainer = trainers.BpeTrainer(vocab_size=vocab, special_tokens=[\"[UNK]\"], show_progress=False)\n    else:\n        tok = Tokenizer(models.Unigram())\n        trainer = trainers.UnigramTrainer(\n            vocab_size=vocab, special_tokens=[\"[UNK]\"], unk_token=\"[UNK]\", show_progress=False\n        )\n    tok.pre_tokenizer = pre_tokenizers.Whitespace()\n    t0 = time.time()\n    tok.train([str(train_path)], trainer)\n    dt = time.time() - t0\n    out_json.parent.mkdir(parents=True, exist_ok=True)\n    tok.save(str(out_json))\n    return tok, {\"train_seconds\": round(dt, 1), \"vocab_reached\": tok.get_vocab_size()}\n\n\ndef piece_counts(tok, words):\n    return np.array([len(tok.encode(w, add_special_tokens=False).ids) for w in words], dtype=np.int64)\n\n\n# ----------------------------------------------------------------------------- statistics\ndef pearson_r2(x, y):\n    if np.ptp(x) == 0 or np.ptp(y) == 0:\n        return float(\"nan\")\n    return float(np.corrcoef(x, y)[0, 1] ** 2)\n\n\ndef spearman(x, y):\n    if np.ptp(x) == 0 or np.ptp(y) == 0:\n        return float(\"nan\")\n    return float(stats.spearmanr(x, y)[0])\n\n\ndef partial_spearman(x, y, z):\n    \"\"\"Spearman partial correlation of x and y controlling for z: rank-transform all three,\n    regress each rank on rank(z) with an intercept, correlate the residuals.\"\"\"\n    rx, ry, rz = stats.rankdata(x), stats.rankdata(y), stats.rankdata(z)\n    X = np.column_stack([np.ones_like(rz), rz])\n    ex = rx - X @ np.linalg.lstsq(X, rx, rcond=None)[0]\n    ey = ry - X @ np.linalg.lstsq(X, ry, rcond=None)[0]\n    # tolerance: when x (or y) is a function of z, its residual is floating-point noise\n    if ex.std() < 1e-9 or ey.std() < 1e-9:\n        return float(\"nan\")\n    return float(np.corrcoef(ex, ey)[0, 1])\n\n\ndef stat_block(piece, logf, clen):\n    return {\n        \"r2\": pearson_r2(piece.astype(float), logf),\n        \"rho\": spearman(piece, logf),\n        \"partial_rho\": partial_spearman(piece, logf, clen),\n    }\n\n\ndef length_bin(c):\n    if c <= 3:\n        return \"1-3\"\n    if c >= 11:\n        return \"11+\"\n    return str(int(c))\n\n\ndef bin_slopes(piece, logf, clen):\n    bins = np.array([length_bin(c) for c in clen])\n    out, wsum, wslope = {}, 0, 0.0\n    for lab in [\"1-3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11+\"]:\n        m = bins == lab\n        n = int(m.sum())\n        if n < BIN_MIN_TYPES or np.ptp(piece[m]) == 0:\n            out[lab] = {\"n_types\": n, \"slope\": None}\n            continue\n        slope = float(np.polyfit(piece[m].astype(float), logf[m], 1)[0])\n        out[lab] = {\"n_types\": n, \"slope\": slope}\n        wsum += n\n        wslope += n * slope\n    out[\"count_weighted_mean_slope\"] = (wslope / wsum) if wsum else None\n    return out\n\n\ndef point_estimates(data, logf, clen, mask=None):\n    \"\"\"data: {name: piece array}. Returns per-tokenizer stats plus the length-only baseline.\"\"\"\n    if mask is not None:\n        logf, clen = logf[mask], clen[mask]\n        data = {k: v[mask] for k, v in data.items()}\n    res = {}\n    for n in NAMES:\n        res[n] = stat_block(data[n], logf, clen)\n    res[\"length_only\"] = stat_block(clen, logf, clen)\n    res[\"n_types\"] = int(len(logf))\n    return res\n\n\ndef median_strata(data, logf, clen, above):\n    out = {}\n    for label, m in [(\"above_median\", above), (\"below_or_equal_median\", ~above)]:\n        out[label] = {\"n_types\": int(m.sum())}\n        for n in NAMES:\n            out[label][n] = {\"rho\": spearman(data[n][m], logf[m])}\n    return out\n\n\n# ----------------------------------------------------------------------------- bootstrap\nSTAT_KEYS = [\"r2\", \"rho\", \"partial_rho\"]\nDIFFS = {\n    \"bpe_minus_uni_8k\": (\"bpe_8k\", \"uni_8k\"),\n    \"bpe_minus_uni_16k\": (\"bpe_16k\", \"uni_16k\"),\n    \"bpe_16k_minus_8k\": (\"bpe_16k\", \"bpe_8k\"),\n    \"uni_16k_minus_8k\": (\"uni_16k\", \"uni_8k\"),\n}\n\n\ndef bootstrap(data, logf, clen, B, seed):\n    rng = np.random.default_rng(seed)\n    n = len(logf)\n    labels = NAMES + [\"length_only\"]\n    arr = np.full((B, len(labels), len(STAT_KEYS)), np.nan)\n    for b in range(B):\n        idx = rng.integers(0, n, size=n)\n        lf, cl = logf[idx], clen[idx]\n        for i, lab in enumerate(labels):\n            p = cl if lab == \"length_only\" else data[lab][idx]\n            blk = stat_block(p, lf, cl)\n            for j, k in enumerate(STAT_KEYS):\n                arr[b, i, j] = blk[k]\n    out = {\"B\": B, \"seed\": seed, \"n_types\": n, \"intervals\": {}}\n    for i, lab in enumerate(labels):\n        out[\"intervals\"][lab] = {}\n        for j, k in enumerate(STAT_KEYS):\n            out[\"intervals\"][lab][k] = _ci(arr[:, i, j])\n    for dname, (a, bb) in DIFFS.items():\n        ia, ib = labels.index(a), labels.index(bb)\n        out[\"intervals\"][dname] = {}\n        for j, k in enumerate(STAT_KEYS):\n            out[\"intervals\"][dname][k] = _ci(arr[:, ia, j] - arr[:, ib, j])\n    out[\"length_only_bootstrap_mean_minus_point\"] = {\n        k: (float(np.nanmean(arr[:, labels.index(\"length_only\"), j]))\n            if not np.all(np.isnan(arr[:, labels.index(\"length_only\"), j])) else None)\n        for j, k in enumerate(STAT_KEYS)\n    }\n    return out\n\n\ndef _ci(v):\n    v = v[~np.isnan(v)]\n    if v.size == 0:\n        return {\"estimate\": None, \"ci95_lo\": None, \"ci95_hi\": None, \"width\": None, \"n_resamples_valid\": 0}\n    lo, hi = np.percentile(v, [2.5, 97.5])\n    return {\"ci95_lo\": float(lo), \"ci95_hi\": float(hi), \"width\": float(hi - lo),\n            \"mean\": float(v.mean()), \"n_resamples_valid\": int(v.size)}\n\n\ndef classify_rho_difference(ci):\n    \"\"\"Relative to the +/-0.02 threshold in the hypothesis.\"\"\"\n    if ci[\"ci95_lo\"] is None:\n        return \"not computable\"\n    lo, hi = ci[\"ci95_lo\"], ci[\"ci95_hi\"]\n    if lo > HYPOTHESIS_THRESHOLD or hi < -HYPOTHESIS_THRESHOLD:\n        return \"difference exceeds 0.02 (CI excludes the threshold band)\"\n    if -HYPOTHESIS_THRESHOLD <= lo and hi <= HYPOTHESIS_THRESHOLD:\n        return \"no difference beyond 0.02 (CI inside the threshold band)\"\n    return \"inconclusive (CI straddles the 0.02 band)\"\n\n\n# ----------------------------------------------------------------------------- self checks\ndef selftest():\n    rng = np.random.default_rng(0)\n    checks = {}\n    # (a) outcome depends only on length -> partial rho of a length-determined piece count ~ 0\n    n = 5000\n    clen = rng.integers(1, 15, size=n)\n    piece = clen + rng.normal(0, 0.05, size=n)  # piece tracks length almost exactly\n    y = 0.8 * clen + rng.normal(0, 1.0, size=n)  # outcome depends only on length\n    checks[\"partial_rho_outcome_depends_only_on_length\"] = partial_spearman(piece, y, clen)\n    # (b) piece = char_len: partial rho must be degenerate (nan), not a spurious number\n    checks[\"partial_rho_piece_equals_length_is_nan\"] = partial_spearman(clen, y, clen)\n    # (c) spearman tie handling: many ties (count 1) should still give a valid rho in [-1, 1]\n    ties = rng.integers(1, 3, size=n).astype(float)\n    checks[\"spearman_with_heavy_ties\"] = spearman(ties, y)\n    # (d) a piece that carries an extra signal beyond length should have partial rho clearly > 0\n    extra = rng.normal(size=n)\n    piece2 = clen + extra\n    y2 = 0.5 * clen + 0.8 * extra + rng.normal(0, 0.5, size=n)\n    checks[\"partial_rho_with_extra_signal_expected_positive\"] = partial_spearman(piece2, y2, clen)\n    ok = (abs(checks[\"partial_rho_outcome_depends_only_on_length\"]) < 0.05\n          and math.isnan(checks[\"partial_rho_piece_equals_length_is_nan\"])\n          and -1 <= checks[\"spearman_with_heavy_ties\"] <= 1\n          and checks[\"partial_rho_with_extra_signal_expected_positive\"] > 0.3)\n    checks[\"all_passed\"] = bool(ok)\n    RES.mkdir(parents=True, exist_ok=True)\n    with open(RES / \"selftest.json\", \"w\") as fh:\n        json.dump(checks, fh, indent=2)\n    print(\"selftest:\", json.dumps(checks, indent=2))\n    if not ok:\n        raise SystemExit(\"selftest failed\")\n\n\n# ----------------------------------------------------------------------------- driver\ndef clean(o):\n    if isinstance(o, dict):\n        return {k: clean(v) for k, v in o.items()}\n    if isinstance(o, (list, tuple)):\n        return [clean(v) for v in o]\n    if isinstance(o, (np.integer,)):\n        return int(o)\n    if isinstance(o, (np.floating, float)):\n        return None if math.isnan(float(o)) else float(o)\n    return o\n\n\ndef run_seed(seed, train_path, word_table_words, counts, cfg, save_artifacts):\n    \"\"\"Train the four tokenizers on one training file and compute point statistics.\"\"\"\n    tok_info, data = {}, {}\n    for algo, V in TOKENIZERS:\n        name = f\"{algo}_{V // 1000}k\"\n        out_json = ART / f\"tok_{algo}_{V}.json\" if seed == 0 else SCRATCH / f\"tok_{algo}_{V}_seed{seed}.json\"\n        print(f\"[seed {seed}] training {name} ...\", flush=True)\n        tok, info = train_tokenizer(algo, V, train_path, out_json)\n        info[\"the_single_piece\"] = (tok.encode(\"the\", add_special_tokens=False).tokens\n                                    if (algo, V) == (\"bpe\", 16000) else None)\n        tok_info[name] = info\n        print(f\"[seed {seed}] {name}: {info}\", flush=True)\n        data[name] = piece_counts(tok, word_table_words)\n        del tok\n        gc.collect()\n    cnt = counts\n    logf = np.log(cnt.astype(float))\n    clen = np.array([len(w) for w in word_table_words], dtype=np.int64)\n    for n in NAMES:\n        p = data[n]\n        assert p.min() >= 1 and (p <= clen).all(), f\"piece count out of range for {n}\"\n    above = cnt > np.median(cnt)\n    return {\n        \"tokenizers\": tok_info,\n        \"data\": data,\n        \"logf\": logf,\n        \"clen\": clen,\n        \"above\": above,\n    }\n\n\ndef main():\n    ap = argparse.ArgumentParser()\n    ap.add_argument(\"--quick\", action=\"store_true\")\n    ap.add_argument(\"--boot\", type=int, default=2000)\n    ap.add_argument(\"--no-repeats\", action=\"store_true\")\n    args = ap.parse_args()\n    quick = args.quick\n    n_words = 200_000 if quick else 20_000_000\n    n_valid = 20_000 if quick else None\n    B = 200 if quick else args.boot\n    SCRATCH.mkdir(parents=True, exist_ok=True)\n    ART.mkdir(parents=True, exist_ok=True)\n    RES.mkdir(parents=True, exist_ok=True)\n\n    selftest()\n\n    from datasets import load_dataset\n\n    t0 = time.time()\n    ds = load_dataset(DATASET, CONFIG, revision=REVISION)\n    print(f\"dataset loaded in {time.time() - t0:.0f}s\", flush=True)\n    train_texts = ds[\"train\"][\"text\"]\n    valid_texts = ds[\"validation\"][\"text\"]\n\n    windows = {0: (0, n_words), 1: (n_words, 2 * n_words), 2: (2 * n_words, 3 * n_words)}\n    if args.no_repeats or quick:\n        windows = {0: windows[0]}\n    train_paths, written, stream_len = build_train_subsets(train_texts, windows)\n    print(f\"train words written per seed: {written}; train stream words: {stream_len}\", flush=True)\n    counter, valid_total, n_valid_used = write_valid(valid_texts, n_valid)\n    del ds, train_texts, valid_texts\n    gc.collect()\n\n    # word types: alphabetic lowercase, length 1..30\n    types = sorted(w for w in counter if 1 <= len(w) <= 30)\n    kept_count_sum = sum(counter[w] for w in types)\n    cnt = np.array([counter[w] for w in types], dtype=np.int64)\n    print(f\"validation tokens (normalized, full split) = {valid_total}; used = {n_valid_used}; \"\n          f\"types kept = {len(types)}; kept token mass = {kept_count_sum}\", flush=True)\n\n    primary = run_seed(0, train_paths[0], types, cnt, {}, True)\n    data, logf, clen, above = primary[\"data\"], primary[\"logf\"], primary[\"clen\"], primary[\"above\"]\n\n    # word table (primary seed; this CSV is the handoff for later merging)\n    table = pd.DataFrame({\n        \"word\": types,\n        \"count\": cnt,\n        \"log_freq\": logf,\n        \"char_len\": clen,\n        **{PIECE_COL[n]: data[n] for n in NAMES},\n        \"freq_median_bin\": np.where(above, \"above\", \"below_or_equal\"),\n    })\n    assert not table.isna().any().any(), \"NaN in word table\"\n    table.to_csv(RES / \"word_table.csv\", index=False)\n    print(f\"word table: {len(table)} rows\", flush=True)\n\n    point = point_estimates(data, logf, clen)\n    bins = {n: bin_slopes(data[n], logf, clen) for n in NAMES}\n    bins[\"length_only\"] = bin_slopes(clen, logf, clen)\n    strata = median_strata(data, logf, clen, above)\n    mask2 = cnt >= 2\n    robust2 = point_estimates(data, logf, clen, mask=mask2)\n    print(\"primary point estimates done; starting bootstrap\", flush=True)\n\n    boot = bootstrap(data, logf, clen, B, seed=0)\n    diff_verdict = {\n        \"rho_bpe_minus_uni_8k\": classify_rho_difference(boot[\"intervals\"][\"bpe_minus_uni_8k\"][\"rho\"]),\n        \"rho_bpe_minus_uni_16k\": classify_rho_difference(boot[\"intervals\"][\"bpe_minus_uni_16k\"][\"rho\"]),\n    }\n\n    repeats = {}\n    if not (quick or args.no_repeats):\n        for seed in (1, 2):\n            pr = run_seed(seed, train_paths.get(seed) or _path_for(seed, windows), types, cnt, {}, False)\n            repeats[f\"seed{seed}\"] = {\n                \"tokenizers\": pr[\"tokenizers\"],\n                \"point\": point_estimates(pr[\"data\"], pr[\"logf\"], pr[\"clen\"]),\n            }\n            del pr\n            gc.collect()\n\n    out = {\n        \"artifact\": \"Tokenizer pieces vs word frequency\",\n        \"dataset\": {\"name\": DATASET, \"config\": CONFIG, \"revision\": REVISION,\n                    \"train_window_words_per_seed\": written,\n                    \"train_stream_words_scanned\": stream_len,\n                    \"validation_tokens_full_split\": valid_total,\n                    \"validation_tokens_used_for_counts\": n_valid_used},\n        \"word_types\": {\"n_types_len1_30\": len(types), \"n_types_count_ge2\": int(mask2.sum()),\n                       \"n_types_count_eq1\": int((cnt == 1).sum()),\n                       \"kept_token_mass\": int(kept_count_sum),\n                       \"median_count\": float(np.median(cnt))},\n        \"seed\": 0,\n        \"tokenizers\": primary[\"tokenizers\"],\n        \"primary_point\": point,\n        \"primary_bin_slopes\": bins,\n        \"primary_median_strata_rho\": strata,\n        \"primary_bootstrap\": boot,\n        \"primary_rho_difference_vs_0.02_threshold\": diff_verdict,\n        \"robustness_count_ge2\": {\"n_types\": int(mask2.sum()), **robust2},\n        \"repeats\": repeats,\n        \"settings\": {\"quick\": quick, \"bootstrap_B\": B, \"bootstrap_seed\": 0,\n                     \"bin_min_types\": BIN_MIN_TYPES, \"rho_threshold\": HYPOTHESIS_THRESHOLD},\n        \"runtime_seconds\": round(time.time() - t0, 1),\n    }\n    write_schema_outputs(clean(out), table)\n    print(\"wrote full, mini and preview output JSON\", flush=True)\n\n\n# ----------------------------------------------------------------------------- output schema\ndef build_examples(table):\n    \"\"\"One example per word type (exp_gen_sol_out layout). input = the word, output = its held-out count.\n    predict_* = piece count per tokenizer (and the length-only baseline); metadata_* = per-word fields.\"\"\"\n    examples = []\n    for r in table.itertuples(index=False):\n        examples.append({\n            \"input\": str(r.word),\n            \"output\": str(int(r.count)),\n            \"predict_bpe_8k\": str(int(r.piece_bpe_8k)),\n            \"predict_uni_8k\": str(int(r.piece_uni_8k)),\n            \"predict_bpe_16k\": str(int(r.piece_bpe_16k)),\n            \"predict_uni_16k\": str(int(r.piece_uni_16k)),\n            \"predict_length_only\": str(int(r.char_len)),\n            \"metadata_log_freq\": float(r.log_freq),\n            \"metadata_char_len\": int(r.char_len),\n            \"metadata_freq_median_bin\": str(r.freq_median_bin),\n        })\n    return examples\n\n\ndef _truncate(o, n=200):\n    if isinstance(o, dict):\n        return {k: _truncate(v, n) for k, v in o.items()}\n    if isinstance(o, list):\n        return [_truncate(v, n) for v in o]\n    if isinstance(o, str) and len(o) > n:\n        return o[:n] + \"...\"\n    return o\n\n\ndef write_schema_outputs(stats_out, table):\n    \"\"\"full: every word type as an example; mini: first 3 examples; preview: mini with strings truncated.\"\"\"\n    examples = build_examples(table)\n    metadata = {\n        \"description\": (\"WikiText-103 raw validation word types (alphabetic lowercase, length 1-30). \"\n                        \"Each example is one word: input = word, output = held-out count; predict_* = \"\n                        \"piece count per tokenizer or length-only baseline. All statistics are in metadata.\"),\n        \"method_name\": \"tokenizer piece count vs held-out word frequency\",\n        \"statistics\": stats_out,\n    }\n    dataset_name = \"WikiText-103 raw validation word types\"\n    full = {\"metadata\": metadata, \"datasets\": [{\"dataset\": dataset_name, \"examples\": examples}]}\n    mini = {\"metadata\": metadata, \"datasets\": [{\"dataset\": dataset_name, \"examples\": examples[:3]}]}\n    preview = _truncate(mini)\n    assert len(full[\"datasets\"][0][\"examples\"]) == len(table), \"full output must hold every word type\"\n    for name, obj in [(\"full_method_out.json\", full), (\"mini_method_out.json\", mini),\n                      (\"preview_method_out.json\", preview)]:\n        with open(ROOT / name, \"w\") as fh:\n            json.dump(obj, fh, indent=2)\n    with open(RES / \"method_out.json\", \"w\") as fh:\n        json.dump(stats_out, fh, indent=2)\n\n\ndef _path_for(seed, windows):\n    return SCRATCH / f\"train_subset_seed{seed}.txt\"\n\n\nif __name__ == \"__main__\":\n    main()\n", "numLines": 520, "startLine": 1, "totalLines": 520}}
```

### [16] TOOL CALL — Bash · 2026-12-22 10:24:32 UTC

```
Preview data, pyproject and run log:
cd /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2 && head -c 3000 preview_method_out.json; echo; echo ----; cat pyproject.toml; echo ----; head -c 1500 mini_method_out.json; echo; cat logs/run.log | tail -30
```

### [17] TOOL RESULT — Bash · 2026-12-22 10:24:32 UTC

```
{"stdout": "{\n  \"metadata\": {\n    \"description\": \"WikiText-103 raw validation word types (alphabetic lowercase, length 1-30). Each example is one word: input = word, output = held-out count; predict_* = piece count per tokenizer or length-only baseli...\",\n    \"method_name\": \"tokenizer piece count vs held-out word frequency\",\n    \"statistics\": {\n      \"artifact\": \"Tokenizer pieces vs word frequency\",\n      \"dataset\": {\n        \"name\": \"Salesforce/wikitext\",\n        \"config\": \"wikitext-103-raw-v1\",\n        \"revision\": \"b08601e04326c79dfdd32d625aee71d232d685c3\",\n        \"train_window_words_per_seed\": {\n          \"0\": 20000000,\n          \"1\": 20000000,\n          \"2\": 20000000\n        },\n        \"train_stream_words_scanned\": 60000046,\n        \"validation_tokens_full_split\": 175628,\n        \"validation_tokens_used_for_counts\": 175628\n      },\n      \"word_types\": {\n        \"n_types_len1_30\": 16432,\n        \"n_types_count_ge2\": 9235,\n        \"n_types_count_eq1\": 7197,\n        \"kept_token_mass\": 175628,\n        \"median_count\": 2.0\n      },\n      \"seed\": 0,\n      \"tokenizers\": {\n        \"bpe_8k\": {\n          \"train_seconds\": 9.0,\n          \"vocab_reached\": 8000,\n          \"the_single_piece\": null\n        },\n        \"uni_8k\": {\n          \"train_seconds\": 26.3,\n          \"vocab_reached\": 8000,\n          \"the_single_piece\": null\n        },\n        \"bpe_16k\": {\n          \"train_seconds\": 8.9,\n          \"vocab_reached\": 16000,\n          \"the_single_piece\": [\n            \"the\"\n          ]\n        },\n        \"uni_16k\": {\n          \"train_seconds\": 22.1,\n          \"vocab_reached\": 16000,\n          \"the_single_piece\": null\n        }\n      },\n      \"primary_point\": {\n        \"bpe_8k\": {\n          \"r2\": 0.24977218449512628,\n          \"rho\": -0.5534816074368527,\n          \"partial_rho\": -0.5361371183189987\n        },\n        \"uni_8k\": {\n          \"r2\": 0.13311840686342416,\n          \"rho\": -0.4317118847297383,\n          \"partial_rho\": -0.417196420587176\n        },\n        \"bpe_16k\": {\n          \"r2\": 0.18084029399491958,\n          \"rho\": -0.5133603153069526,\n          \"partial_rho\": -0.4939087692032643\n        },\n        \"uni_16k\": {\n          \"r2\": 0.0879911895722673,\n          \"rho\": -0.34697141822260674,\n          \"partial_rho\": -0.33129065981317457\n        },\n        \"length_only\": {\n          \"r2\": 0.041941856736946836,\n          \"rho\": -0.16723152382576773,\n          \"partial_rho\": null\n        },\n        \"n_types\": 16432\n      },\n      \"primary_bin_slopes\": {\n        \"bpe_8k\": {\n          \"1-3\": {\n            \"n_types\": 770,\n            \"slope\": -1.3462049107362486\n          },\n          \"4\": {\n            \"n_types\": 1376,\n            \"slope\": -1.2732006760394776\n          },\n          \"5\": {\n            \"n_types\": 1953,\n            \"slope\": -1.0990339237727114\n          },\n          \"6\": {\n            \"n_types\": 2479,\n            \"slope\": -0.8553869111677774\n          },\n          \"7\": {\n            \"n_types\": 2586,\n            \"slope\": -0.7744834254603695\n          },\n  \n----\n[project]\nname = \"tokenizer-pieces-vs-word-frequency\"\nversion = \"0.1.0\"\nrequires-python = \"==3.12.*\"\ndependencies = [\n    \"aiohappyeyeballs==2.7.1\",\n    \"aiohttp==3.14.5\",\n    \"aiosignal==1.4.0\",\n    \"anyio==4.16.0\",\n    \"attrs==26.1.0\",\n    \"certifi==2026.11.20\",\n    \"charset-normalizer==3.5.3\",\n    \"click==8.5.1\",\n    \"datasets==3.6.0\",\n    \"dill==0.3.8\",\n    \"filelock==4.7.0\",\n    \"frozenlist==1.8.0\",\n    \"fsspec==2025.3.0\",\n    \"h11==0.16.0\",\n    \"hf-xet==1.8.2\",\n    \"httpcore2==2.18.1\",\n    \"httpx2==2.18.1\",\n    \"huggingface-hub==0.36.2\",\n    \"idna==3.22\",\n    \"multidict==7.3.0\",\n    \"multiprocess==0.70.16\",\n    \"numpy==2.5.5\",\n    \"packaging==26.4\",\n    \"pandas==3.1.2\",\n    \"propcache==0.5.4\",\n    \"pyarrow==27.0.0\",\n    \"python-dateutil==4.0.0\",\n    \"pyyaml==6.0.5\",\n    \"requests==2.34.2\",\n    \"scipy==1.18.1\",\n    \"tokenizers==0.21.4\",\n    \"tqdm==4.70.2\",\n    \"truststore==0.10.5\",\n    \"typing-extensions==4.16.0\",\n    \"tzdata==2026.6\",\n    \"urllib3==2.8.1\",\n    \"xxhash==4.1.0\",\n    \"yarl==1.25.1\",\n]\n----\n{\n  \"metadata\": {\n    \"description\": \"WikiText-103 raw validation word types (alphabetic lowercase, length 1-30). Each example is one word: input = word, output = held-out count; predict_* = piece count per tokenizer or length-only baseline. All statistics are in metadata.\",\n    \"method_name\": \"tokenizer piece count vs held-out word frequency\",\n    \"statistics\": {\n      \"artifact\": \"Tokenizer pieces vs word frequency\",\n      \"dataset\": {\n        \"name\": \"Salesforce/wikitext\",\n        \"config\": \"wikitext-103-raw-v1\",\n        \"revision\": \"b08601e04326c79dfdd32d625aee71d232d685c3\",\n        \"train_window_words_per_seed\": {\n          \"0\": 20000000,\n          \"1\": 20000000,\n          \"2\": 20000000\n        },\n        \"train_stream_words_scanned\": 60000046,\n        \"validation_tokens_full_split\": 175628,\n        \"validation_tokens_used_for_counts\": 175628\n      },\n      \"word_types\": {\n        \"n_types_len1_30\": 16432,\n        \"n_types_count_ge2\": 9235,\n        \"n_types_count_eq1\": 7197,\n        \"kept_token_mass\": 175628,\n        \"median_count\": 2.0\n      },\n      \"seed\": 0,\n      \"tokenizers\": {\n        \"bpe_8k\": {\n          \"train_seconds\": 9.0,\n          \"vocab_reached\": 8000,\n          \"the_single_piece\": null\n        },\n        \"uni_8k\": {\n          \"train_seconds\": 26.3,\n          \"vocab_reached\": 8000,\n          \"the_single_piece\": null\n        },\n        \"bpe_16k\": {\n          \"train_seconds\": 8.9,\n          \"vocab_reached\": 16000,\n          \"the_single_piece\": [\n            \ndataset loaded in 2s\ntrain words written per seed: {0: 20000000, 1: 20000000, 2: 20000000}; train stream words: 60000046\nvalidation tokens (normalized, full split) = 175628; used = 175628; types kept = 16432; kept token mass = 175628\n[seed 0] training bpe_8k ...\n[seed 0] bpe_8k: {'train_seconds': 9.0, 'vocab_reached': 8000, 'the_single_piece': None}\n[seed 0] training uni_8k ...\n[seed 0] uni_8k: {'train_seconds': 26.3, 'vocab_reached': 8000, 'the_single_piece': None}\n[seed 0] training bpe_16k ...\n[seed 0] bpe_16k: {'train_seconds': 8.9, 'vocab_reached': 16000, 'the_single_piece': ['the']}\n[seed 0] training uni_16k ...\n[seed 0] uni_16k: {'train_seconds': 22.1, 'vocab_reached': 16000, 'the_single_piece': None}\nword table: 16432 rows\nprimary point estimates done; starting bootstrap\n[seed 1] training bpe_8k ...\n[seed 1] bpe_8k: {'train_seconds': 10.2, 'vocab_reached': 8000, 'the_single_piece': None}\n[seed 1] training uni_8k ...\n[seed 1] uni_8k: {'train_seconds': 26.4, 'vocab_reached': 8000, 'the_single_piece': None}\n[seed 1] training bpe_16k ...\n[seed 1] bpe_16k: {'train_seconds': 9.0, 'vocab_reached': 16000, 'the_single_piece': ['the']}\n[seed 1] training uni_16k ...\n[seed 1] uni_16k: {'train_seconds': 22.6, 'vocab_reached': 16000, 'the_single_piece': None}\n[seed 2] training bpe_8k ...\n[seed 2] bpe_8k: {'train_seconds': 8.7, 'vocab_reached': 8000, 'the_single_piece': None}\n[seed 2] training uni_8k ...\n[seed 2] uni_8k: {'train_seconds': 24.0, 'vocab_reached': 8000, 'the_single_piece': None}\n[seed 2] training bpe_16k ...\n[seed 2] bpe_16k: {'train_seconds': 8.7, 'vocab_reached': 16000, 'the_single_piece': ['the']}\n[seed 2] training uni_16k ...\n[seed 2] uni_16k: {'train_seconds': 23.0, 'vocab_reached': 16000, 'the_single_piece': None}\nwrote full, mini and preview output JSON", "stderr": "\nShell cwd was reset to /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [18] ASSISTANT · 2026-12-22 10:24:58 UTC

```
The full pipeline trains eight tokenizers on a 180 MB corpus and runs a 2000-resample bootstrap, which will not fit in the 10-minute notebook budget. I'll build the demo around the word-level examples already in the output: the notebook will recompute every statistic from a curated subset of word types, and the tokenizer training step will be documented rather than rerun. First I'll check the tooling and build the 100-example subset.
```

### [19] TOOL CALL — Bash · 2026-12-22 10:24:58 UTC

```
Check tools and inspect full output structure:
which uv python3 && python3 --version && uv --version && (ls /work/work/run_FILo7TdY4m0F/.shared_cache 2>&1 | head -2); cd /work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2 && python3 -I -c "
import json
d=json.load(open('full_method_out.json'))
ex=d['datasets'][0]['examples']
print(len(ex), ex[0])
print(d['metadata']['statistics']['primary_point']['bpe_8k'])
"
```

### [20] TOOL RESULT — Bash · 2026-12-22 10:24:58 UTC

```
{"stdout": "/usr/bin/uv\n/usr/local/bin/python3\nPython 3.12.14\nuv 0.6.14\nls: cannot access '/work/work/run_FILo7TdY4m0F/.shared_cache': No such file or directory\n16432 {'input': 'a', 'output': '3677', 'predict_bpe_8k': '1', 'predict_uni_8k': '1', 'predict_bpe_16k': '1', 'predict_uni_16k': '1', 'predict_length_only': '1', 'metadata_log_freq': 8.209852481301272, 'metadata_char_len': 1, 'metadata_freq_median_bin': 'above'}\n{'r2': 0.24977218449512628, 'rho': -0.5534816074368527, 'partial_rho': -0.5361371183189987}", "stderr": "\nShell cwd was reset to /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [21] ASSISTANT · 2026-12-22 10:25:04 UTC

```
The full output has 16,432 word types with piece counts per tokenizer. I'll write a 100-type subset spread evenly across the frequency range, so it covers rare and common words and a mix of lengths.
```

### [22] TOOL CALL — Bash · 2026-12-22 10:25:04 UTC

```
Create curated 100-example demo data file:
python3 -I -c "
import json
src='/work/work/run_FILo7TdY4m0F/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/full_method_out.json'
d=json.load(open(src))
ex=sorted(d['datasets'][0]['examples'], key=lambda e: e['metadata_log_freq'])
n=100
idx=[round(i*(len(ex)-1)/(n-1)) for i in range(n)]
sub=[ex[i] for i in idx]
st=d['metadata']['statistics']
out={'metadata':{'description':'Demo subset of 100 WikiText-103 raw validation word types (alphabetic lowercase, length 1-30), chosen evenly across the frequency range of the full 16,432-type table. Each example: input = word, output = held-out count; predict_* = piece count per tokenizer (BPE/unigram, 8k/16k) or the length-only baseline. metadata_* hold log count, character length and the median-frequency bin.',
 'method_name':'tokenizer piece count vs held-out word frequency',
 'source_run':'full run (seed 0, 20M-word training window, bootstrap B=2000)',
 'full_run_primary_point':st['primary_point'],
 'full_run_n_types':st['word_types']['n_types_len1_30']},
 'datasets':[{'dataset':'WikiText-103 raw validation word types (demo subset)','examples':sub}]}
json.dump(out,open('mini_demo_data.json','w'),indent=1)
import collections
print(len(sub), collections.Counter(e['metadata_char_len'] for e in sub).most_common(4), min(e['metadata_log_freq'] for e in sub), max(e['metadata_log_freq'] for e in sub))
print(sum(1 for e in sub if int(e['output'])>=2))
"; ls -la mini_demo_data.json
```

### [23] TOOL RESULT — Bash · 2026-12-22 10:25:04 UTC

```
{"stdout": "100 [(8, 21), (5, 13), (6, 12), (7, 12)] 0.0 9.59458184363272\n56\n-rw------- 1 s28026 s28026 33414 Dec 22 10:25 mini_demo_data.json", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [24] ASSISTANT · 2026-12-22 10:25:48 UTC

```
The demo subset is written: 100 word types, 56 with count ≥ 2, lengths 1 to 30. Next I'll write the notebook builder. Markdown text is a placeholder for now; the writer subagent will supply the reader-facing text once the code has run.
```

### [25] TOOL CALL — Write · 2026-12-22 10:25:48 UTC

```
File: /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/scratch/build_nb.py

import json
import sys
from pathlib import Path

WS = Path("/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F")
MD = json.loads((WS / "scratch" / "md.json").read_text())  # markdown texts, keyed by cell id

CODE = {}

CODE["install"] = '''import subprocess, sys
def _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])

# Every package this notebook imports is pre-installed on Colab, so it is installed
# only outside Colab, at Colab's exact versions.
if 'google.colab' not in sys.modules:
    _pip('numpy==2.0.2', 'pandas==2.2.2', 'scipy==1.16.3', 'matplotlib==3.10.0',
         'tokenizers==0.22.2', 'datasets==4.0.0')
'''

CODE["imports"] = '''import gc
import json
import math
import re
import time
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from tokenizers import Tokenizer, models, pre_tokenizers, trainers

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

CODE["loader"] = '''GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json"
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

CODE["data"] = '''data = load_data()
examples = data["datasets"][0]["examples"]
print(f"{len(examples)} word types loaded; first: {examples[0]['input']!r}, last: {examples[-1]['input']!r}")
'''

CODE["config"] = '''# Tunable parameters. Start small; increase in the scaling step if the run stays fast.
B = 10                       # bootstrap resamples per interval (original script: 2000)
BOOT_SEED = 0                # bootstrap seed (original script: 0)
BIN_MIN_TYPES = 50           # minimum word types in a length bin before its slope is reported
HYPOTHESIS_THRESHOLD = 0.02  # rho-difference threshold named in the artifact plan
RES = Path("results")        # output folder (original script: ROOT / "results")
'''

CODE["stats"] = '''NAMES = ["bpe_8k", "uni_8k", "bpe_16k", "uni_16k"]
PIECE_COL = {n: f"piece_{n}" for n in NAMES}

def pearson_r2(x, y):
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        return float("nan")
    return float(np.corrcoef(x, y)[0, 1] ** 2)


def spearman(x, y):
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        return float("nan")
    return float(stats.spearmanr(x, y)[0])


def partial_spearman(x, y, z):
    """Spearman partial correlation of x and y controlling for z: rank-transform all three,
    regress each rank on rank(z) with an intercept, correlate the residuals."""
    rx, ry, rz = stats.rankdata(x), stats.rankdata(y), stats.rankdata(z)
    X = np.column_stack([np.ones_like(rz), rz])
    ex = rx - X @ np.linalg.lstsq(X, rx, rcond=None)[0]
    ey = ry - X @ np.linalg.lstsq(X, ry, rcond=None)[0]
    # tolerance: when x (or y) is a function of z, its residual is floating-point noise
    if ex.std() < 1e-9 or ey.std() < 1e-9:
        return float("nan")
    return float(np.corrcoef(ex, ey)[0, 1])


def stat_block(piece, logf, clen):
    return {
        "r2": pearson_r2(piece.astype(float), logf),
        "rho": spearman(piece, logf),
        "partial_rho": partial_spearman(piece, logf, clen),
    }


def length_bin(c):
    if c <= 3:
        return "1-3"
    if c >= 11:
        return "11+"
    return str(int(c))


def bin_slopes(piece, logf, clen):
    bins = np.array([length_bin(c) for c in clen])
    out, wsum, wslope = {}, 0, 0.0
    for lab in ["1-3", "4", "5", "6", "7", "8", "9", "10", "11+"]:
        m = bins == lab
        n = int(m.sum())
        if n < BIN_MIN_TYPES or np.ptp(piece[m]) == 0:
            out[lab] = {"n_types": n, "slope": None}
            continue
        slope = float(np.polyfit(piece[m].astype(float), logf[m], 1)[0])
        out[lab] = {"n_types": n, "slope": slope}
        wsum += n
        wslope += n * slope
    out["count_weighted_mean_slope"] = (wslope / wsum) if wsum else None
    return out


def point_estimates(data, logf, clen, mask=None):
    """data: {name: piece array}. Returns per-tokenizer stats plus the length-only baseline."""
    if mask is not None:
        logf, clen = logf[mask], clen[mask]
        data = {k: v[mask] for k, v in data.items()}
    res = {}
    for n in NAMES:
        res[n] = stat_block(data[n], logf, clen)
    res["length_only"] = stat_block(clen, logf, clen)
    res["n_types"] = int(len(logf))
    return res


def median_strata(data, logf, clen, above):
    out = {}
    for label, m in [("above_median", above), ("below_or_equal_median", ~above)]:
        out[label] = {"n_types": int(m.sum())}
        for n in NAMES:
            out[label][n] = {"rho": spearman(data[n][m], logf[m])}
    return out
'''

CODE["bootstrap_defs"] = '''STAT_KEYS = ["r2", "rho", "partial_rho"]
DIFFS = {
    "bpe_minus_uni_8k": ("bpe_8k", "uni_8k"),
    "bpe_minus_uni_16k": ("bpe_16k", "uni_16k"),
    "bpe_16k_minus_8k": ("bpe_16k", "bpe_8k"),
    "uni_16k_minus_8k": ("uni_16k", "uni_8k"),
}


def bootstrap(data, logf, clen, B, seed):
    rng = np.random.default_rng(seed)
    n = len(logf)
    labels = NAMES + ["length_only"]
    arr = np.full((B, len(labels), len(STAT_KEYS)), np.nan)
    for b in range(B):
        idx = rng.integers(0, n, size=n)
        lf, cl = logf[idx], clen[idx]
        for i, lab in enumerate(labels):
            p = cl if lab == "length_only" else data[lab][idx]
            blk = stat_block(p, lf, cl)
            for j, k in enumerate(STAT_KEYS):
                arr[b, i, j] = blk[k]
    out = {"B": B, "seed": seed, "n_types": n, "intervals": {}}
    for i, lab in enumerate(labels):
        out["intervals"][lab] = {}
        for j, k in enumerate(STAT_KEYS):
            out["intervals"][lab][k] = _ci(arr[:, i, j])
    for dname, (a, bb) in DIFFS.items():
        ia, ib = labels.index(a), labels.index(bb)
        out["intervals"][dname] = {}
        for j, k in enumerate(STAT_KEYS):
            out["intervals"][dname][k] = _ci(arr[:, ia, j] - arr[:, ib, j])
    out["length_only_bootstrap_mean_minus_point"] = {
        k: (float(np.nanmean(arr[:, labels.index("length_only"), j]))
            if not np.all(np.isnan(arr[:, labels.index("length_only"), j])) else None)
        for j, k in enumerate(STAT_KEYS)
    }
    return out


def _ci(v):
    v = v[~np.isnan(v)]
    if v.size == 0:
        return {"estimate": None, "ci95_lo": None, "ci95_hi": None, "width": None, "n_resamples_valid": 0}
    lo, hi = np.percentile(v, [2.5, 97.5])
    return {"ci95_lo": float(lo), "ci95_hi": float(hi), "width": float(hi - lo),
            "mean": float(v.mean()), "n_resamples_valid": int(v.size)}


def classify_rho_difference(ci):
    """Relative to the +/-0.02 threshold in the hypothesis."""
    if ci["ci95_lo"] is None:
        return "not computable"
    lo, hi = ci["ci95_lo"], ci["ci95_hi"]
    if lo > HYPOTHESIS_THRESHOLD or hi < -HYPOTHESIS_THRESHOLD:
        return "difference exceeds 0.02 (CI excludes the threshold band)"
    if -HYPOTHESIS_THRESHOLD <= lo and hi <= HYPOTHESIS_THRESHOLD:
        return "no difference beyond 0.02 (CI inside the threshold band)"
    return "inconclusive (CI straddles the 0.02 band)"
'''

CODE["word_table"] = '''# The original script builds these arrays from the WikiText-103 corpus. Here they come from
# the demo file: each example is one word type with its held-out count and the piece count
# each tokenizer assigns to the word alone.
types = [e["input"] for e in examples]
cnt = np.array([int(e["output"]) for e in examples], dtype=np.int64)
pieces = {n: np.array([int(e[f"predict_{n}"]) for e in examples], dtype=np.int64) for n in NAMES}
logf = np.log(cnt.astype(float))
clen = np.array([len(w) for w in types], dtype=np.int64)
above = cnt > np.median(cnt)

for n in NAMES:
    assert pieces[n].min() >= 1 and (pieces[n] <= clen).all(), f"piece count out of range for {n}"

table = pd.DataFrame({
    "word": types,
    "count": cnt,
    "log_freq": logf,
    "char_len": clen,
    **{PIECE_COL[n]: pieces[n] for n in NAMES},
    "freq_median_bin": np.where(above, "above", "below_or_equal"),
})
assert not table.isna().any().any(), "NaN in word table"
RES.mkdir(parents=True, exist_ok=True)
table.to_csv(RES / "word_table.csv", index=False)
print(f"word table: {len(table)} rows")
table.head()
'''

CODE["selftest"] = '''def selftest():
    rng = np.random.default_rng(0)
    checks = {}
    # (a) outcome depends only on length -> partial rho of a length-determined piece count ~ 0
    n = 5000
    clen_s = rng.integers(1, 15, size=n)
    piece = clen_s + rng.normal(0, 0.05, size=n)  # piece tracks length almost exactly
    y = 0.8 * clen_s + rng.normal(0, 1.0, size=n)  # outcome depends only on length
    checks["partial_rho_outcome_depends_only_on_length"] = partial_spearman(piece, y, clen_s)
    # (b) piece = char_len: partial rho must be degenerate (nan), not a spurious number
    checks["partial_rho_piece_equals_length_is_nan"] = partial_spearman(clen_s, y, clen_s)
    # (c) spearman tie handling: many ties (count 1) should still give a valid rho in [-1, 1]
    ties = rng.integers(1, 3, size=n).astype(float)
    checks["spearman_with_heavy_ties"] = spearman(ties, y)
    # (d) a piece that carries an extra signal beyond length should have partial rho clearly > 0
    extra = rng.normal(size=n)
    piece2 = clen_s + extra
    y2 = 0.5 * clen_s + 0.8 * extra + rng.normal(0, 0.5, size=n)
    checks["partial_rho_with_extra_signal_expected_positive"] = partial_spearman(piece2, y2, clen_s)
    ok = (abs(checks["partial_rho_outcome_depends_only_on_length"]) < 0.05
          and math.isnan(checks["partial_rho_piece_equals_length_is_nan"])
          and -1 <= checks["spearman_with_heavy_ties"] <= 1
          and checks["partial_rho_with_extra_signal_expected_positive"] > 0.3)
    checks["all_passed"] = bool(ok)
    RES.mkdir(parents=True, exist_ok=True)
    with open(RES / "selftest.json", "w") as fh:
        json.dump(checks, fh, indent=2)
    print("selftest:", json.dumps(checks, indent=2))
    if not ok:
        raise SystemExit("selftest failed")


selftest()
'''

CODE["point"] = '''point = point_estimates(pieces, logf, clen)
bins = {n: bin_slopes(pieces[n], logf, clen) for n in NAMES}
bins["length_only"] = bin_slopes(clen, logf, clen)
strata = median_strata(pieces, logf, clen, above)
mask2 = cnt >= 2
robust2 = point_estimates(pieces, logf, clen, mask=mask2)
print("primary point estimates:", json.dumps({k: point[k] for k in NAMES + ["length_only"]}, indent=1))
'''

CODE["boot_run"] = '''boot = bootstrap(pieces, logf, clen, B, seed=BOOT_SEED)
diff_verdict = {
    "rho_bpe_minus_uni_8k": classify_rho_difference(boot["intervals"]["bpe_minus_uni_8k"]["rho"]),
    "rho_bpe_minus_uni_16k": classify_rho_difference(boot["intervals"]["bpe_minus_uni_16k"]["rho"]),
}
print(json.dumps(diff_verdict, indent=2))
'''

CODE["viz"] = '''def fmt_ci(c):
    if c["ci95_lo"] is None:
        return "n/a"
    return f"[{c['ci95_lo']:.3f}, {c['ci95_hi']:.3f}]"

# Results table: one row per model, with bootstrap 95% intervals on R-squared and rho.
rows = []
for n in NAMES + ["length_only"]:
    iv = boot["intervals"][n]
    rows.append({"model": n, "R2": point[n]["r2"], "R2 95% CI": fmt_ci(iv["r2"]),
                 "rho": point[n]["rho"], "rho 95% CI": fmt_ci(iv["rho"]),
                 "partial rho": point[n]["partial_rho"]})
results_table = pd.DataFrame(rows)
print(results_table.round(3).to_string(index=False))

labels = NAMES + ["length_only"]
colours = [COLOURS["method"], COLOURS["other_1"], COLOURS["other_2"], COLOURS["other_3"], COLOURS["baseline"]]
fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))

# Left: R-squared of log count on piece count, with bootstrap intervals.
ax = axes[0]
r2 = np.array([point[n]["r2"] for n in labels])
lo = np.array([boot["intervals"][n]["r2"]["ci95_lo"] for n in labels], dtype=float)
hi = np.array([boot["intervals"][n]["r2"]["ci95_hi"] for n in labels], dtype=float)
ax.bar(range(len(labels)), r2, color=colours, yerr=[r2 - lo, hi - r2], capsize=4)
ax.set_xticks(range(len(labels)), labels, rotation=20)
ax.set_ylabel("R-squared (log count on pieces)")
ax.set_title("Frequency signal per model")

# Right: rho difference between tokenizers, with the +/-0.02 threshold band.
ax = axes[1]
dnames = ["bpe_minus_uni_8k", "bpe_minus_uni_16k"]
for i, d in enumerate(dnames):
    iv = boot["intervals"][d]["rho"]
    est = point["bpe_8k" if i == 0 else "bpe_16k"]["rho"] - point["uni_8k" if i == 0 else "uni_16k"]["rho"]
    ax.errorbar(i, est, yerr=[[est - iv["ci95_lo"]], [iv["ci95_hi"] - est]], fmt="o",
                color=COLOURS["method"], capsize=4)
ax.axhspan(-HYPOTHESIS_THRESHOLD, HYPOTHESIS_THRESHOLD, color=COLOURS["baseline"], alpha=0.2)
ax.axhline(0, color=COLOURS["baseline"], lw=1)
ax.set_xticks(range(len(dnames)), ["8k", "16k"])
ax.set_ylabel("rho(BPE) - rho(unigram)")
ax.set_title("Rho difference, shaded: +/-0.02")
plt.show()
'''

CODE["save"] = '''RES.mkdir(parents=True, exist_ok=True)
out = {
    "artifact": "Tokenizer pieces vs word frequency (notebook demo)",
    "demo_subset_types": len(types),
    "word_types_count_ge2": int(mask2.sum()),
    "primary_point": point,
    "primary_bin_slopes": bins,
    "primary_median_strata_rho": strata,
    "primary_bootstrap": boot,
    "primary_rho_difference_vs_0.02_threshold": diff_verdict,
    "robustness_count_ge2": {"n_types": int(mask2.sum()), **robust2},
    "settings": {"bootstrap_B": B, "bootstrap_seed": BOOT_SEED,
                 "bin_min_types": BIN_MIN_TYPES, "rho_threshold": HYPOTHESIS_THRESHOLD},
}

def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating, float)):
        return None if math.isnan(float(o)) else float(o)
    return o

with open(RES / "method_out.json", "w") as fh:
    json.dump(clean(out), fh, indent=2)
print("wrote", RES / "method_out.json")
'''

# Cell plan: (id, type, code-key or None)
PLAN = [
    ("title", "markdown", None),
    ("install_md", "markdown", None),
    ("install", "code", "install"),
    ("imports_md", "markdown", None),
    ("imports", "code", "imports"),
    ("loader_md", "markdown", None),
    ("loader", "code", "loader"),
    ("data_md", "markdown", None),
    ("data", "code", "data"),
    ("config_md", "markdown", None),
    ("config", "code", "config"),
    ("stats_md", "markdown", None),
    ("stats", "code", "stats"),
    ("bootstrap_md", "markdown", None),
    ("bootstrap_defs", "code", "bootstrap_defs"),
    ("word_table_md", "markdown", None),
    ("word_table", "code", "word_table"),
    ("selftest_md", "markdown", None),
    ("selftest", "code", "selftest"),
    ("point_md", "markdown", None),
    ("point", "code", "point"),
    ("boot_md", "markdown", None),
    ("boot_run", "code", "boot_run"),
    ("viz_md", "markdown", None),
    ("viz", "code", "viz"),
    ("save_md", "markdown", None),
    ("save", "code", "save"),
    ("closing", "markdown", None),
]


def to_lines(s):
    lines = s.splitlines(keepends=True)
    return lines


cells = []
for cid, kind, key in PLAN:
    src = MD[cid] if kind == "markdown" else CODE[key]
    cell = {"cell_type": kind, "metadata": {}, "source": to_lines(src)}
    if kind == "code":
        cell["execution_count"] = None
        cell["outputs"] = []
    cells.append(cell)

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
out = WS / "code_demo.ipynb"
out.write_text(json.dumps(nb, indent=1, ensure_ascii=False))
print("wrote", out, len(cells), "cells")
```

### [26] TOOL RESULT — Write · 2026-12-22 10:25:48 UTC

```
{"type": "create", "filePath": "/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/scratch/build_nb.py", "content": "import json\nimport sys\nfrom pathlib import Path\n\nWS = Path(\"/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F\")\nMD = json.loads((WS / \"scratch\" / \"md.json\").read_text())  # markdown texts, keyed by cell id\n\nCODE = {}\n\nCODE[\"install\"] = '''import subprocess, sys\ndef _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])\n\n# Every package this notebook imports is pre-installed on Colab, so it is installed\n# only outside Colab, at Colab's exact versions.\nif 'google.colab' not in sys.modules:\n    _pip('numpy==2.0.2', 'pandas==2.2.2', 'scipy==1.16.3', 'matplotlib==3.10.0',\n         'tokenizers==0.22.2', 'datasets==4.0.0')\n'''\n\nCODE[\"imports\"] = '''import gc\nimport json\nimport math\nimport re\nimport time\nfrom collections import Counter\nfrom pathlib import Path\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nfrom tokenizers import Tokenizer, models, pre_tokenizers, trainers\n\nimport matplotlib.pyplot as plt\n\n# One colour per role, the same in every notebook of this run and in the paper's figures.\nCOLOURS = {\n    \"method\": \"#0173B2\",  # the paper's own method, model or condition\n    \"baseline\": \"#949494\",  # the main baseline, control or reference\n    \"other_1\": \"#DE8F05\",  # the first further comparator\n    \"other_2\": \"#029E73\",  # the second\n    \"other_3\": \"#CC78BC\",  # the third\n    \"other_4\": \"#CA9161\",  # the fourth\n    \"other_5\": \"#56B4E9\",  # the fifth\n}\nplt.rcParams.update({\n    \"font.family\": \"serif\",\n    \"font.serif\": [\"CMU Serif\", \"Computer Modern Roman\", \"DejaVu Serif\"],\n    \"mathtext.fontset\": \"cm\",\n    \"font.size\": 11,\n    \"axes.spines.top\": False,\n    \"axes.spines.right\": False,\n    \"axes.grid\": True,\n    \"axes.grid.axis\": \"y\",\n    \"grid.color\": \"#CCCCCC\",\n    \"grid.alpha\": 0.6,\n    \"axes.axisbelow\": True,\n    \"axes.prop_cycle\": plt.cycler(color=list(COLOURS.values())),\n    \"image.cmap\": \"cividis\",\n    \"legend.frameon\": False,\n    \"figure.constrained_layout.use\": True,\n    \"figure.dpi\": 120,\n})\n'''\n\nCODE[\"loader\"] = '''GITHUB_DATA_URL = \"https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json\"\nimport http.client\nimport json\nimport urllib.request\nfrom pathlib import Path\n\ndef load_data():\n    try:\n        with urllib.request.urlopen(GITHUB_DATA_URL, timeout=15) as response:\n            return json.loads(response.read().decode())\n    # Network errors, timeouts, a placeholder URL, bad JSON, a cut-off response.\n    except (OSError, ValueError, http.client.HTTPException) as e:\n        print(\"GitHub data unavailable, using local mini_demo_data.json:\", e)\n    local = Path(\"mini_demo_data.json\")\n    if local.exists(): return json.loads(local.read_text())\n    raise FileNotFoundError(\"Could not load mini_demo_data.json\")\n'''\n\nCODE[\"data\"] = '''data = load_data()\nexamples = data[\"datasets\"][0][\"examples\"]\nprint(f\"{len(examples)} word types loaded; first: {examples[0]['input']!r}, last: {examples[-1]['input']!r}\")\n'''\n\nCODE[\"config\"] = '''# Tunable parameters. Start small; increase in the scaling step if the run stays fast.\nB = 10                       # bootstrap resamples per interval (original script: 2000)\nBOOT_SEED = 0                # bootstrap seed (original script: 0)\nBIN_MIN_TYPES = 50           # minimum word types in a length bin before its slope is reported\nHYPOTHESIS_THRESHOLD = 0.02  # rho-difference threshold named in the artifact plan\nRES = Path(\"results\")        # output folder (original script: ROOT / \"results\")\n'''\n\nCODE[\"stats\"] = '''NAMES = [\"bpe_8k\", \"uni_8k\", \"bpe_16k\", \"uni_16k\"]\nPIECE_COL = {n: f\"piece_{n}\" for n in NAMES}\n\ndef pearson_r2(x, y):\n    if np.ptp(x) == 0 or np.ptp(y) == 0:\n        return float(\"nan\")\n    return float(np.corrcoef(x, y)[0, 1] ** 2)\n\n\ndef spearman(x, y):\n    if np.ptp(x) == 0 or np.ptp(y) == 0:\n        return float(\"nan\")\n    return float(stats.spearmanr(x, y)[0])\n\n\ndef partial_spearman(x, y, z):\n    \"\"\"Spearman partial correlation of x and y controlling for z: rank-transform all three,\n    regress each rank on rank(z) with an intercept, correlate the residuals.\"\"\"\n    rx, ry, rz = stats.rankdata(x), stats.rankdata(y), stats.rankdata(z)\n    X = np.column_stack([np.ones_like(rz), rz])\n    ex = rx - X @ np.linalg.lstsq(X, rx, rcond=None)[0]\n    ey = ry - X @ np.linalg.lstsq(X, ry, rcond=None)[0]\n    # tolerance: when x (or y) is a function of z, its residual is floating-point noise\n    if ex.std() < 1e-9 or ey.std() < 1e-9:\n        return float(\"nan\")\n    return float(np.corrcoef(ex, ey)[0, 1])\n\n\ndef stat_block(piece, logf, clen):\n    return {\n        \"r2\": pearson_r2(piece.astype(float), logf),\n        \"rho\": spearman(piece, logf),\n        \"partial_rho\": partial_spearman(piece, logf, clen),\n    }\n\n\ndef length_bin(c):\n    if c <= 3:\n        return \"1-3\"\n    if c >= 11:\n        return \"11+\"\n    return str(int(c))\n\n\ndef bin_slopes(piece, logf, clen):\n    bins = np.array([length_bin(c) for c in clen])\n    out, wsum, wslope = {}, 0, 0.0\n    for lab in [\"1-3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11+\"]:\n        m = bins == lab\n        n = int(m.sum())\n        if n < BIN_MIN_TYPES or np.ptp(piece[m]) == 0:\n            out[lab] = {\"n_types\": n, \"slope\": None}\n            continue\n        slope = float(np.polyfit(piece[m].astype(float), logf[m], 1)[0])\n        out[lab] = {\"n_types\": n, \"slope\": slope}\n        wsum += n\n        wslope += n * slope\n    out[\"count_weighted_mean_slope\"] = (wslope / wsum) if wsum else None\n    return out\n\n\ndef point_estimates(data, logf, clen, mask=None):\n    \"\"\"data: {name: piece array}. Returns per-tokenizer stats plus the length-only baseline.\"\"\"\n    if mask is not None:\n        logf, clen = logf[mask], clen[mask]\n        data = {k: v[mask] for k, v in data.items()}\n    res = {}\n    for n in NAMES:\n        res[n] = stat_block(data[n], logf, clen)\n    res[\"length_only\"] = stat_block(clen, logf, clen)\n    res[\"n_types\"] = int(len(logf))\n    return res\n\n\ndef median_strata(data, logf, clen, above):\n    out = {}\n    for label, m in [(\"above_median\", above), (\"below_or_equal_median\", ~above)]:\n        out[label] = {\"n_types\": int(m.sum())}\n        for n in NAMES:\n            out[label][n] = {\"rho\": spearman(data[n][m], logf[m])}\n    return out\n'''\n\nCODE[\"bootstrap_defs\"] = '''STAT_KEYS = [\"r2\", \"rho\", \"partial_rho\"]\nDIFFS = {\n    \"bpe_minus_uni_8k\": (\"bpe_8k\", \"uni_8k\"),\n    \"bpe_minus_uni_16k\": (\"bpe_16k\", \"uni_16k\"),\n    \"bpe_16k_minus_8k\": (\"bpe_16k\", \"bpe_8k\"),\n    \"uni_16k_minus_8k\": (\"uni_16k\", \"uni_8k\"),\n}\n\n\ndef bootstrap(data, logf, clen, B, seed):\n    rng = np.random.default_rng(seed)\n    n = len(logf)\n    labels = NAMES + [\"length_only\"]\n    arr = np.full((B, len(labels), len(STAT_KEYS)), np.nan)\n    for b in range(B):\n        idx = rng.integers(0, n, size=n)\n        lf, cl = logf[idx], clen[idx]\n        for i, lab in enumerate(labels):\n            p = cl if lab == \"length_only\" else data[lab][idx]\n            blk = stat_block(p, lf, cl)\n            for j, k in enumerate(STAT_KEYS):\n                arr[b, i, j] = blk[k]\n    out = {\"B\": B, \"seed\": seed, \"n_types\": n, \"intervals\": {}}\n    for i, lab in enumerate(labels):\n        out[\"intervals\"][lab] = {}\n        for j, k in enumerate(STAT_KEYS):\n            out[\"intervals\"][lab][k] = _ci(arr[:, i, j])\n    for dname, (a, bb) in DIFFS.items():\n        ia, ib = labels.index(a), labels.index(bb)\n        out[\"intervals\"][dname] = {}\n        for j, k in enumerate(STAT_KEYS):\n            out[\"intervals\"][dname][k] = _ci(arr[:, ia, j] - arr[:, ib, j])\n    out[\"length_only_bootstrap_mean_minus_point\"] = {\n        k: (float(np.nanmean(arr[:, labels.index(\"length_only\"), j]))\n            if not np.all(np.isnan(arr[:, labels.index(\"length_only\"), j])) else None)\n        for j, k in enumerate(STAT_KEYS)\n    }\n    return out\n\n\ndef _ci(v):\n    v = v[~np.isnan(v)]\n    if v.size == 0:\n        return {\"estimate\": None, \"ci95_lo\": None, \"ci95_hi\": None, \"width\": None, \"n_resamples_valid\": 0}\n    lo, hi = np.percentile(v, [2.5, 97.5])\n    return {\"ci95_lo\": float(lo), \"ci95_hi\": float(hi), \"width\": float(hi - lo),\n            \"mean\": float(v.mean()), \"n_resamples_valid\": int(v.size)}\n\n\ndef classify_rho_difference(ci):\n    \"\"\"Relative to the +/-0.02 threshold in the hypothesis.\"\"\"\n    if ci[\"ci95_lo\"] is None:\n        return \"not computable\"\n    lo, hi = ci[\"ci95_lo\"], ci[\"ci95_hi\"]\n    if lo > HYPOTHESIS_THRESHOLD or hi < -HYPOTHESIS_THRESHOLD:\n        return \"difference exceeds 0.02 (CI excludes the threshold band)\"\n    if -HYPOTHESIS_THRESHOLD <= lo and hi <= HYPOTHESIS_THRESHOLD:\n        return \"no difference beyond 0.02 (CI inside the threshold band)\"\n    return \"inconclusive (CI straddles the 0.02 band)\"\n'''\n\nCODE[\"word_table\"] = '''# The original script builds these arrays from the WikiText-103 corpus. Here they come from\n# the demo file: each example is one word type with its held-out count and the piece count\n# each tokenizer assigns to the word alone.\ntypes = [e[\"input\"] for e in examples]\ncnt = np.array([int(e[\"output\"]) for e in examples], dtype=np.int64)\npieces = {n: np.array([int(e[f\"predict_{n}\"]) for e in examples], dtype=np.int64) for n in NAMES}\nlogf = np.log(cnt.astype(float))\nclen = np.array([len(w) for w in types], dtype=np.int64)\nabove = cnt > np.median(cnt)\n\nfor n in NAMES:\n    assert pieces[n].min() >= 1 and (pieces[n] <= clen).all(), f\"piece count out of range for {n}\"\n\ntable = pd.DataFrame({\n    \"word\": types,\n    \"count\": cnt,\n    \"log_freq\": logf,\n    \"char_len\": clen,\n    **{PIECE_COL[n]: pieces[n] for n in NAMES},\n    \"freq_median_bin\": np.where(above, \"above\", \"below_or_equal\"),\n})\nassert not table.isna().any().any(), \"NaN in word table\"\nRES.mkdir(parents=True, exist_ok=True)\ntable.to_csv(RES / \"word_table.csv\", index=False)\nprint(f\"word table: {len(table)} rows\")\ntable.head()\n'''\n\nCODE[\"selftest\"] = '''def selftest():\n    rng = np.random.default_rng(0)\n    checks = {}\n    # (a) outcome depends only on length -> partial rho of a length-determined piece count ~ 0\n    n = 5000\n    clen_s = rng.integers(1, 15, size=n)\n    piece = clen_s + rng.normal(0, 0.05, size=n)  # piece tracks length almost exactly\n    y = 0.8 * clen_s + rng.normal(0, 1.0, size=n)  # outcome depends only on length\n    checks[\"partial_rho_outcome_depends_only_on_length\"] = partial_spearman(piece, y, clen_s)\n    # (b) piece = char_len: partial rho must be degenerate (nan), not a spurious number\n    checks[\"partial_rho_piece_equals_length_is_nan\"] = partial_spearman(clen_s, y, clen_s)\n    # (c) spearman tie handling: many ties (count 1) should still give a valid rho in [-1, 1]\n    ties = rng.integers(1, 3, size=n).astype(float)\n    checks[\"spearman_with_heavy_ties\"] = spearman(ties, y)\n    # (d) a piece that carries an extra signal beyond length should have partial rho clearly > 0\n    extra = rng.normal(size=n)\n    piece2 = clen_s + extra\n    y2 = 0.5 * clen_s + 0.8 * extra + rng.normal(0, 0.5, size=n)\n    checks[\"partial_rho_with_extra_signal_expected_positive\"] = partial_spearman(piece2, y2, clen_s)\n    ok = (abs(checks[\"partial_rho_outcome_depends_only_on_length\"]) < 0.05\n          and math.isnan(checks[\"partial_rho_piece_equals_length_is_nan\"])\n          and -1 <= checks[\"spearman_with_heavy_ties\"] <= 1\n          and checks[\"partial_rho_with_extra_signal_expected_positive\"] > 0.3)\n    checks[\"all_passed\"] = bool(ok)\n    RES.mkdir(parents=True, exist_ok=True)\n    with open(RES / \"selftest.json\", \"w\") as fh:\n        json.dump(checks, fh, indent=2)\n    print(\"selftest:\", json.dumps(checks, indent=2))\n    if not ok:\n        raise SystemExit(\"selftest failed\")\n\n\nselftest()\n'''\n\nCODE[\"point\"] = '''point = point_estimates(pieces, logf, clen)\nbins = {n: bin_slopes(pieces[n], logf, clen) for n in NAMES}\nbins[\"length_only\"] = bin_slopes(clen, logf, clen)\nstrata = median_strata(pieces, logf, clen, above)\nmask2 = cnt >= 2\nrobust2 = point_estimates(pieces, logf, clen, mask=mask2)\nprint(\"primary point estimates:\", json.dumps({k: point[k] for k in NAMES + [\"length_only\"]}, indent=1))\n'''\n\nCODE[\"boot_run\"] = '''boot = bootstrap(pieces, logf, clen, B, seed=BOOT_SEED)\ndiff_verdict = {\n    \"rho_bpe_minus_uni_8k\": classify_rho_difference(boot[\"intervals\"][\"bpe_minus_uni_8k\"][\"rho\"]),\n    \"rho_bpe_minus_uni_16k\": classify_rho_difference(boot[\"intervals\"][\"bpe_minus_uni_16k\"][\"rho\"]),\n}\nprint(json.dumps(diff_verdict, indent=2))\n'''\n\nCODE[\"viz\"] = '''def fmt_ci(c):\n    if c[\"ci95_lo\"] is None:\n        return \"n/a\"\n    return f\"[{c['ci95_lo']:.3f}, {c['ci95_hi']:.3f}]\"\n\n# Results table: one row per model, with bootstrap 95% intervals on R-squared and rho.\nrows = []\nfor n in NAMES + [\"length_only\"]:\n    iv = boot[\"intervals\"][n]\n    rows.append({\"model\": n, \"R2\": point[n][\"r2\"], \"R2 95% CI\": fmt_ci(iv[\"r2\"]),\n                 \"rho\": point[n][\"rho\"], \"rho 95% CI\": fmt_ci(iv[\"rho\"]),\n                 \"partial rho\": point[n][\"partial_rho\"]})\nresults_table = pd.DataFrame(rows)\nprint(results_table.round(3).to_string(index=False))\n\nlabels = NAMES + [\"length_only\"]\ncolours = [COLOURS[\"method\"], COLOURS[\"other_1\"], COLOURS[\"other_2\"], COLOURS[\"other_3\"], COLOURS[\"baseline\"]]\nfig, axes = plt.subplots(1, 2, figsize=(10, 3.8))\n\n# Left: R-squared of log count on piece count, with bootstrap intervals.\nax = axes[0]\nr2 = np.array([point[n][\"r2\"] for n in labels])\nlo = np.array([boot[\"intervals\"][n][\"r2\"][\"ci95_lo\"] for n in labels], dtype=float)\nhi = np.array([boot[\"intervals\"][n][\"r2\"][\"ci95_hi\"] for n in labels], dtype=float)\nax.bar(range(len(labels)), r2, color=colours, yerr=[r2 - lo, hi - r2], capsize=4)\nax.set_xticks(range(len(labels)), labels, rotation=20)\nax.set_ylabel(\"R-squared (log count on pieces)\")\nax.set_title(\"Frequency signal per model\")\n\n# Right: rho difference between tokenizers, with the +/-0.02 threshold band.\nax = axes[1]\ndnames = [\"bpe_minus_uni_8k\", \"bpe_minus_uni_16k\"]\nfor i, d in enumerate(dnames):\n    iv = boot[\"intervals\"][d][\"rho\"]\n    est = point[\"bpe_8k\" if i == 0 else \"bpe_16k\"][\"rho\"] - point[\"uni_8k\" if i == 0 else \"uni_16k\"][\"rho\"]\n    ax.errorbar(i, est, yerr=[[est - iv[\"ci95_lo\"]], [iv[\"ci95_hi\"] - est]], fmt=\"o\",\n                color=COLOURS[\"method\"], capsize=4)\nax.axhspan(-HYPOTHESIS_THRESHOLD, HYPOTHESIS_THRESHOLD, color=COLOURS[\"baseline\"], alpha=0.2)\nax.axhline(0, color=COLOURS[\"baseline\"], lw=1)\nax.set_xticks(range(len(dnames)), [\"8k\", \"16k\"])\nax.set_ylabel(\"rho(BPE) - rho(unigram)\")\nax.set_title(\"Rho difference, shaded: +/-0.02\")\nplt.show()\n'''\n\nCODE[\"save\"] = '''RES.mkdir(parents=True, exist_ok=True)\nout = {\n    \"artifact\": \"Tokenizer pieces vs word frequency (notebook demo)\",\n    \"demo_subset_types\": len(types),\n    \"word_types_count_ge2\": int(mask2.sum()),\n    \"primary_point\": point,\n    \"primary_bin_slopes\": bins,\n    \"primary_median_strata_rho\": strata,\n    \"primary_bootstrap\": boot,\n    \"primary_rho_difference_vs_0.02_threshold\": diff_verdict,\n    \"robustness_count_ge2\": {\"n_types\": int(mask2.sum()), **robust2},\n    \"settings\": {\"bootstrap_B\": B, \"bootstrap_seed\": BOOT_SEED,\n                 \"bin_min_types\": BIN_MIN_TYPES, \"rho_threshold\": HYPOTHESIS_THRESHOLD},\n}\n\ndef clean(o):\n    if isinstance(o, dict):\n        return {k: clean(v) for k, v in o.items()}\n    if isinstance(o, (list, tuple)):\n        return [clean(v) for v in o]\n    if isinstance(o, (np.integer,)):\n        return int(o)\n    if isinstance(o, (np.floating, float)):\n        return None if math.isnan(float(o)) else float(o)\n    return o\n\nwith open(RES / \"method_out.json\", \"w\") as fh:\n    json.dump(clean(out), fh, indent=2)\nprint(\"wrote\", RES / \"method_out.json\")\n'''\n\n# Cell plan: (id, type, code-key or None)\nPLAN = [\n    (\"title\", \"markdown\", None),\n    (\"install_md\", \"markdown\", None),\n    (\"install\", \"code\", \"install\"),\n    (\"imports_md\", \"markdown\", None),\n    (\"imports\", \"code\", \"imports\"),\n    (\"loader_md\", \"markdown\", None),\n    (\"loader\", \"code\", \"loader\"),\n    (\"data_md\", \"markdown\", None),\n    (\"data\", \"code\", \"data\"),\n    (\"config_md\", \"markdown\", None),\n    (\"config\", \"code\", \"config\"),\n    (\"stats_md\", \"markdown\", None),\n    (\"stats\", \"code\", \"stats\"),\n    (\"bootstrap_md\", \"markdown\", None),\n    (\"bootstrap_defs\", \"code\", \"bootstrap_defs\"),\n    (\"word_table_md\", \"markdown\", None),\n    (\"word_table\", \"code\", \"word_table\"),\n    (\"selftest_md\", \"markdown\", None),\n    (\"selftest\", \"code\", \"selftest\"),\n    (\"point_md\", \"markdown\", None),\n    (\"point\", \"code\", \"point\"),\n    (\"boot_md\", \"markdown\", None),\n    (\"boot_run\", \"code\", \"boot_run\"),\n    (\"viz_md\", \"markdown\", None),\n    (\"viz\", \"code\", \"viz\"),\n    (\"save_md\", \"markdown\", None),\n    (\"save\", \"code\", \"save\"),\n    (\"closing\", \"markdown\", None),\n]\n\n\ndef to_lines(s):\n    lines = s.splitlines(keepends=True)\n    return lines\n\n\ncells = []\nfor cid, kind, key in PLAN:\n    src = MD[cid] if kind == \"markdown\" else CODE[key]\n    cell = {\"cell_type\": kind, \"metadata\": {}, \"source\": to_lines(src)}\n    if kind == \"code\":\n        cell[\"execution_count\"] = None\n        cell[\"outputs\"] = []\n    cells.append(cell)\n\nnb = {\n    \"cells\": cells,\n    \"metadata\": {\n        \"kernelspec\": {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"},\n        \"language_info\": {\"name\": \"python\", \"version\": \"3.12\"},\n    },\n    \"nbformat\": 4,\n    \"nbformat_minor\": 5,\n}\nout = WS / \"code_demo.ipynb\"\nout.write_text(json.dumps(nb, indent=1, ensure_ascii=False))\nprint(\"wrote\", out, len(cells), \"cells\")\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [27] ASSISTANT · 2026-12-22 10:25:52 UTC

```
Next I'll create placeholder markdown for the first test run, then build the notebook and execute it in a clean venv.
```

### [28] TOOL CALL — Bash · 2026-12-22 10:25:52 UTC

```
Build notebook and create clean test venv:
python3 -I -c "
import json
ids=['title','install_md','imports_md','loader_md','data_md','config_md','stats_md','bootstrap_md','word_table_md','selftest_md','point_md','boot_md','viz_md','save_md','closing']
json.dump({i:'TEMP placeholder '+i+'\n' for i in ids}, open('scratch/md.json','w'))
" && python3 -I scratch/build_nb.py && UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv venv -q --seed --python 3.12 /work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_oRcl-JToH50F-8890bf72aebf 2>&1 | tail -5; echo "venv rc=$?"
```

### [29] TOOL RESULT — Bash · 2026-12-22 10:25:52 UTC

```
{"stdout": "wrote /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/code_demo.ipynb 28 cells\nvenv rc=0", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [30] TOOL CALL — Bash · 2026-12-22 10:25:54 UTC

```
Install jupyter into test venv and execute notebook:
E=/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_oRcl-JToH50F-8890bf72aebf && UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv pip install -q --python $E/bin/python jupyter ipykernel 2>&1 | tail -3 && time (timeout 620 $E/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb 2>&1 | tail -40)
```

### [31] TOOL RESULT — Bash · 2026-12-22 10:26:51 UTC

```
{"stdout": "[NbConvertApp] Converting notebook code_demo.ipynb to notebook\n/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_oRcl-JToH50F-8890bf72aebf/lib/python3.12/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.\n  _validate(nbdict, ref, version, version_minor, relax_add_props)\n[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.\n[NbConvertApp] Writing 100869 bytes to code_demo.ipynb\n\nreal\t0m51.165s\nuser\t0m34.646s\nsys\t0m4.043s", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [32] ASSISTANT · 2026-12-22 10:26:53 UTC

```
The first run completed in about 51 seconds. I'll check the cell outputs to confirm the results are sensible, and that the GitHub fallback path worked.
```

### [33] TOOL CALL — Bash · 2026-12-22 10:26:53 UTC

```
Inspect executed notebook outputs:
python3 -I -c "
import json
nb=json.load(open('code_demo.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('evalue') or ''
        if isinstance(t,list): t=''.join(t)
        if o.get('output_type')=='error': print('ERROR cell',i,t[:2000])
        else: print('--- cell',i, (t[:1200]))
" ; ls results/
```

### [34] TOOL RESULT — Bash · 2026-12-22 10:26:55 UTC

```
{"stdout": "--- cell 8 GitHub data unavailable, using local mini_demo_data.json: HTTP Error 404: Not Found\n100 word types loaded; first: 'aadt', last: 'the'\n\n--- cell 16 word table: 100 rows\n\n--- cell 16            word  count  log_freq  char_len  piece_bpe_8k  piece_uni_8k  \\\n0          aadt      1       0.0         4             3             4   \n1        alcott      1       0.0         6             2             3   \n2           ard      1       0.0         3             1             3   \n3      balasore      1       0.0         8             3             6   \n4  bloemfontein      1       0.0        12             6            11   \n\n   piece_bpe_16k  piece_uni_16k freq_median_bin  \n0              3              4  below_or_equal  \n1              2              3  below_or_equal  \n2              1              3  below_or_equal  \n3              3              5  below_or_equal  \n4              5              7  below_or_equal  \n--- cell 18 selftest: {\n  \"partial_rho_outcome_depends_only_on_length\": 0.006774647427563901,\n  \"partial_rho_piece_equals_length_is_nan\": NaN,\n  \"spearman_with_heavy_ties\": -0.005650709805846416,\n  \"partial_rho_with_extra_signal_expected_positive\": 0.8409886836656051,\n  \"all_passed\": true\n}\n\n--- cell 20 primary point estimates: {\n \"bpe_8k\": {\n  \"r2\": 0.20412195616713294,\n  \"rho\": -0.5154287738538058,\n  \"partial_rho\": -0.5130497202828238\n },\n \"uni_8k\": {\n  \"r2\": 0.16133091074154235,\n  \"rho\": -0.5474201434485215,\n  \"partial_rho\": -0.542443668082004\n },\n \"bpe_16k\": {\n  \"r2\": 0.16209340881269843,\n  \"rho\": -0.545652459441212,\n  \"partial_rho\": -0.5398589820430406\n },\n \"uni_16k\": {\n  \"r2\": 0.11608690839389021,\n  \"rho\": -0.44297498881848946,\n  \"partial_rho\": -0.4427106764245309\n },\n \"length_only\": {\n  \"r2\": 0.033343069411256254,\n  \"rho\": -0.09853115035765278,\n  \"partial_rho\": NaN\n }\n}\n\n--- cell 22 {\n  \"rho_bpe_minus_uni_8k\": \"inconclusive (CI straddles the 0.02 band)\",\n  \"rho_bpe_minus_uni_16k\": \"difference exceeds 0.02 (CI excludes the threshold band)\"\n}\n\n--- cell 24       model    R2      R2 95% CI    rho       rho 95% CI  partial rho\n     bpe_8k 0.204 [0.150, 0.265] -0.515 [-0.634, -0.430]       -0.513\n     uni_8k 0.161 [0.109, 0.248] -0.547 [-0.672, -0.461]       -0.542\n    bpe_16k 0.162 [0.133, 0.219] -0.546 [-0.678, -0.449]       -0.540\n    uni_16k 0.116 [0.044, 0.179] -0.443 [-0.515, -0.274]       -0.443\nlength_only 0.033 [0.005, 0.098] -0.099  [-0.242, 0.029]          NaN\n\n--- cell 24 <Figure size 1200x456 with 2 Axes>\n--- cell 26 wrote results/method_out.json\n\nmethod_out.json\nselftest.json\nword_table.csv", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [35] ASSISTANT · 2026-12-22 10:26:59 UTC

```
The run passes end to end at the minimum setting (B=10), and the GitHub 404 fell back to the local file as designed, since the data is not pushed yet. Each bootstrap resample is cheap at 100 types, so I'll scale straight to the original B=2000 and time it.
```

### [36] TOOL CALL — Bash · 2026-12-22 10:26:59 UTC

```
Scale bootstrap to 2000 and re-run clean test:
sed -i 's/^B = 10 /B = 2000/' scratch/build_nb.py && grep -n '^B = ' scratch/build_nb.py && python3 -I scratch/build_nb.py && E=/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_oRcl-JToH50F-8890bf72aebf && UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv venv -q --seed --python 3.12 $E && UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv pip install -q --python $E/bin/python jupyter ipykernel && time (timeout 620 $E/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb 2>&1 | grep -v Warning | tail -5)
```

### [37] TOOL RESULT — Bash · 2026-12-22 10:27:50 UTC

```
{"stdout": "89:B = 2000                      # bootstrap resamples per interval (original script: 2000)\nwrote /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/code_demo.ipynb 28 cells\n[NbConvertApp] Converting notebook code_demo.ipynb to notebook\n  _validate(nbdict, ref, version, version_minor, relax_add_props)\n[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.\n[NbConvertApp] Writing 97487 bytes to code_demo.ipynb\n\nreal\t0m50.728s\nuser\t0m41.071s\nsys\t0m2.533s", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false, "staleReadFileStateHint": "[This command modified 1 file you've previously read: scratch/build_nb.py. Call Read before editing.]"}
```

### [38] ASSISTANT · 2026-12-22 10:27:54 UTC

```
The full B=2000 run also completed in about 51 seconds, so the notebook now uses the original bootstrap count. The file-changed notice is just my `sed` edit to the builder. I'll pull the final numbers for the writer brief.
```

### [39] TOOL CALL — Bash · 2026-12-22 10:27:54 UTC

```
Read final notebook results:
python3 -I -c "
import json
nb=json.load(open('code_demo.ipynb'))
errs=[i for i,c in enumerate(nb['cells']) if c['cell_type']=='code' for o in c.get('outputs',[]) if o.get('output_type')=='error']
print('errors:',errs)
for i in (22,24):
    c=nb['cells'][i]
    for o in c['outputs']:
        t=o.get('text') or o.get('data',{}).get('text/plain') or ''
        print(''.join(t) if isinstance(t,list) else t)
" ; python3 -I -c "
import json
d=json.load(open('results/method_out.json'))
print({k:(round(v['r2'],3),round(v['rho'],3)) for k,v in d['primary_point'].items() if k!='n_types'})
print(d['robustness_count_ge2']['bpe_8k']['r2'], d['robustness_count_ge2']['n_types'])
"
```

### [40] TOOL RESULT — Bash · 2026-12-22 10:27:54 UTC

```
{"stdout": "errors: []\n{\n  \"rho_bpe_minus_uni_8k\": \"inconclusive (CI straddles the 0.02 band)\",\n  \"rho_bpe_minus_uni_16k\": \"inconclusive (CI straddles the 0.02 band)\"\n}\n\n      model    R2      R2 95% CI    rho       rho 95% CI  partial rho\n     bpe_8k 0.204 [0.112, 0.348] -0.515 [-0.663, -0.347]       -0.513\n     uni_8k 0.161 [0.083, 0.304] -0.547 [-0.696, -0.372]       -0.542\n    bpe_16k 0.162 [0.089, 0.289] -0.546 [-0.680, -0.391]       -0.540\n    uni_16k 0.116 [0.039, 0.232] -0.443 [-0.603, -0.256]       -0.443\nlength_only 0.033 [0.000, 0.122] -0.099  [-0.292, 0.116]          NaN\n\n<Figure size 1200x456 with 2 Axes>\n{'bpe_8k': (0.204, -0.515), 'uni_8k': (0.161, -0.547), 'bpe_16k': (0.162, -0.546), 'uni_16k': (0.116, -0.443), 'length_only': (0.033, -0.099)}\n0.16418974645377707 56", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [41] ASSISTANT · 2026-12-22 10:28:12 UTC

```
The notebook runs with no errors at the original settings. Now the reader-facing text: the writing rule requires the `writer` subagent, so I'll brief it with the facts, the numbers and the cell list.
```

### [42] TOOL CALL — Agent · 2026-12-22 10:28:12 UTC

```
{'subagent_type': 'writer', 'description': 'Write notebook markdown cells and README', 'prompt': 'You write reader-facing prose for a demo Jupyter notebook and its README. Return the text only: do NOT write any files. Return one JSON object (no code fence needed, but valid JSON) with exactly these keys, each value a Markdown string.\n\nAUDIENCE: a researcher reviewing this study who will run the notebook in Colab or locally. Plain, precise English. No hype. Short sentences where possible.\n\nWHAT THE STUDY IS: Does the choice of subword tokenizer (byte-pair encoding, BPE, vs unigram) change how much word-frequency information the segmentation carries? BPE and unigram tokenizers were trained at vocabulary sizes 8,000 and 16,000 on a 20-million-word prefix of English WikiText-103 training text. For each of 16,432 held-out lowercase alphabetic word types (length 1 to 30) in the WikiText-103 validation split, the study records the held-out count, the character length, and the number of pieces each tokenizer uses for the word alone. Statistics: R-squared of log count on piece count, Spearman rho, and rho with word length partialled out (rank-based partial correlation). Bootstrap 95% intervals (2,000 resamples over word types) on each statistic and on the BPE-minus-unigram differences. A threshold of 0.02 on the rho difference is named in the plan.\n\nFULL-RUN RESULTS (the original script, not in this notebook): R-squared BPE 8k 0.250, unigram 8k 0.133, BPE 16k 0.181, unigram 16k 0.088; length-only baseline 0.042. The rho-difference interval at 8k excludes the 0.02 band. Limits: the training text is a 20M-word prefix; types are lowercase alphabetic words only; only three tokenizer-training windows were used for repeats.\n\nWHAT THE NOTEBOOK DOES (differs from the full run, and the text must say so plainly):\n- It does NOT retrain tokenizers and does NOT download the WikiText-103 corpus (about 180 MB of text plus minutes of tokenizer training). The piece counts per word come from the full run and are stored in a demo file.\n- The demo file holds 100 word types chosen evenly across the frequency range of the full 16,432-type table (56 of them have count of at least 2). Every statistic is recomputed from these 100 types with the same functions as the original script.\n- Bootstrap resamples: 2,000, the original value. The whole notebook runs in about one minute.\n- The data is loaded from a GitHub raw URL with a local fallback file: the URL is not live yet, so the local file is used until the repository is published.\n- The notebook\'s numbers are NOT the paper\'s numbers: 100 types give much wider intervals. They show the pipeline working end to end, not the result.\n\nDEMO RESULTS (B=2000, 100 types; interval = 95% bootstrap): R-squared bpe_8k 0.204 [0.112, 0.348]; uni_8k 0.161 [0.083, 0.304]; bpe_16k 0.162 [0.089, 0.289]; uni_16k 0.116 [0.039, 0.232]; length_only 0.033 [0.000, 0.122]. Spearman rho: bpe_8k -0.515 [-0.663, -0.347]; uni_8k -0.547 [-0.696, -0.372]; bpe_16k -0.546 [-0.680, -0.391]; uni_16k -0.443 [-0.603, -0.256]; length_only -0.099 [-0.292, 0.116]. Verdicts from the 0.02 rule: the BPE-minus-unigram rho difference is inconclusive at both 8k and 16k (the interval straddles the 0.02 band). Self-test checks passed.\n\nKEYS AND WHAT EACH COVERS:\n- "title": a level-1 title "Tokenizer pieces vs word frequency" plus 2-3 sentences: what the study asks, what this notebook does (the demo scope above), how long it runs.\n- "install_md": one or two sentences: the install cell installs the Colab-pinned versions only outside Colab; on Colab nothing is reinstalled.\n- "imports_md": one or two sentences: the original imports are kept; the figure style is shared across this run\'s notebooks.\n- "loader_md": explains the data-loading helper: tries the GitHub raw URL, falls back to the local mini_demo_data.json; the URL is not live until the repository is published.\n- "data_md": what the demo file contains (100 word types, the fields: word, held-out count, piece counts per tokenizer, length-only baseline), and why it is a subset.\n- "config_md": explains the configuration cell: B is the bootstrap resample count (original 2000), BIN_MIN_TYPES, the 0.02 threshold; and that the notebook keeps the original values.\n- "stats_md": the statistics functions are the original code; what R-squared, Spearman rho and partial rho measure, one sentence each.\n- "bootstrap_md": what the bootstrap does and what the intervals are; the BPE-minus-unigram differences are paired on the same resample.\n- "word_table_md": explains that this cell replaces the corpus-building step of the original script: the arrays are read from the demo file; tokenizer training and corpus download are not in the notebook; the full run\'s word table is kept on the run\'s storage volume, not in the repository.\n- "selftest_md": what the self-test checks (partial rho behaves on three constructed cases) and that it writes results/selftest.json.\n- "point_md": point estimates, bin slopes (bins with fewer than 50 types report no slope, so the demo mostly reports none), median-split rho, count-of-at-least-2 robustness.\n- "boot_md": the bootstrap run and the verdict rule for the 0.02 threshold, in one short paragraph.\n- "viz_md": what the table and the two plots show (left: R-squared with intervals; right: BPE-minus-unigram rho difference with shaded plus/minus 0.02 band).\n- "save_md": the output file results/method_out.json and what it holds.\n- "closing": a short interpretation of the demo results for the claim under test: at this 100-type scale the direction matches the full run (BPE pieces carry more frequency signal than unigram pieces at both sizes, and the length-only baseline is lower), but the intervals overlap, the rho difference is inconclusive, and the demo does not test the claim. Say where the full-run evidence lives (the full run\'s results are kept on the run\'s volume, not in the repository) and that the demo does not reproduce its numbers.\n- "README": a README.md for a GitHub repository whose root is this notebook folder. Sections: "What this is" (one paragraph); "What the notebook does" (the demo scope above, honestly); "Layout" (one line each for code_demo.ipynb, mini_demo_data.json, results/ (created on run: method_out.json, word_table.csv, selftest.json), scratch-free, .aii/ manifest); "How to run" (open code_demo.ipynb in Colab or run it locally with Jupyter after the install cell; no input data needed beyond the mini file, which the loader fetches or reads locally); "Full run" (the full statistics, word table and audit are kept on the run\'s storage volume and are not in this repository; name the files by their RELATIVE names results/method_out.json and results/word_table.csv); "Restoring removed files" (say that no files were removed from this folder, so no restore step is needed). Never write an absolute server path. Do not include any personal names, email addresses or project ids beyond the repository name given here.\n\nConstraints: no tables in the notebook markdown cells; short paragraphs; keep each cell under about 120 words except "closing" and "README" (under about 300 words each). Use the exact numbers above, no rounding changes. Do not claim the demo reproduces the paper.\n\nReturn only the JSON object.'}
```

### [43] SYSTEM-USER prompt · 2026-12-22 10:28:16 UTC

```
You write reader-facing prose for a demo Jupyter notebook and its README. Return the text only: do NOT write any files. Return one JSON object (no code fence needed, but valid JSON) with exactly these keys, each value a Markdown string.

AUDIENCE: a researcher reviewing this study who will run the notebook in Colab or locally. Plain, precise English. No hype. Short sentences where possible.

WHAT THE STUDY IS: Does the choice of subword tokenizer (byte-pair encoding, BPE, vs unigram) change how much word-frequency information the segmentation carries? BPE and unigram tokenizers were trained at vocabulary sizes 8,000 and 16,000 on a 20-million-word prefix of English WikiText-103 training text. For each of 16,432 held-out lowercase alphabetic word types (length 1 to 30) in the WikiText-103 validation split, the study records the held-out count, the character length, and the number of pieces each tokenizer uses for the word alone. Statistics: R-squared of log count on piece count, Spearman rho, and rho with word length partialled out (rank-based partial correlation). Bootstrap 95% intervals (2,000 resamples over word types) on each statistic and on the BPE-minus-unigram differences. A threshold of 0.02 on the rho difference is named in the plan.

FULL-RUN RESULTS (the original script, not in this notebook): R-squared BPE 8k 0.250, unigram 8k 0.133, BPE 16k 0.181, unigram 16k 0.088; length-only baseline 0.042. The rho-difference interval at 8k excludes the 0.02 band. Limits: the training text is a 20M-word prefix; types are lowercase alphabetic words only; only three tokenizer-training windows were used for repeats.

WHAT THE NOTEBOOK DOES (differs from the full run, and the text must say so plainly):
- It does NOT retrain tokenizers and does NOT download the WikiText-103 corpus (about 180 MB of text plus minutes of tokenizer training). The piece counts per word come from the full run and are stored in a demo file.
- The demo file holds 100 word types chosen evenly across the frequency range of the full 16,432-type table (56 of them have count of at least 2). Every statistic is recomputed from these 100 types with the same functions as the original script.
- Bootstrap resamples: 2,000, the original value. The whole notebook runs in about one minute.
- The data is loaded from a GitHub raw URL with a local fallback file: the URL is not live yet, so the local file is used until the repository is published.
- The notebook's numbers are NOT the paper's numbers: 100 types give much wider intervals. They show the pipeline working end to end, not the result.

DEMO RESULTS (B=2000, 100 types; interval = 95% bootstrap): R-squared bpe_8k 0.204 [0.112, 0.348]; uni_8k 0.161 [0.083, 0.304]; bpe_16k 0.162 [0.089, 0.289]; uni_16k 0.116 [0.039, 0.232]; length_only 0.033 [0.000, 0.122]. Spearman rho: bpe_8k -0.515 [-0.663, -0.347]; uni_8k -0.547 [-0.696, -0.372]; bpe_16k -0.546 [-0.680, -0.391]; uni_16k -0.443 [-0.603, -0.256]; length_only -0.099 [-0.292, 0.116]. Verdicts from the 0.02 rule: the BPE-minus-unigram rho difference is inconclusive at both 8k and 16k (the interval straddles the 0.02 band). Self-test checks passed.

KEYS AND WHAT EACH COVERS:
- "title": a level-1 title "Tokenizer pieces vs word frequency" plus 2-3 sentences: what the study asks, what this notebook does (the demo scope above), how long it runs.
- "install_md": one or two sentences: the install cell installs the Colab-pinned versions only outside Colab; on Colab nothing is reinstalled.
- "imports_md": one or two sentences: the original imports are kept; the figure style is shared across this run's notebooks.
- "loader_md": explains the data-loading helper: tries the GitHub raw URL, falls back to the local mini_demo_data.json; the URL is not live until the repository is published.
- "data_md": what the demo file contains (100 word types, the fields: word, held-out count, piece counts per tokenizer, length-only baseline), and why it is a subset.
- "config_md": explains the configuration cell: B is the bootstrap resample count (original 2000), BIN_MIN_TYPES, the 0.02 threshold; and that the notebook keeps the original values.
- "stats_md": the statistics functions are the original code; what R-squared, Spearman rho and partial rho measure, one sentence each.
- "bootstrap_md": what the bootstrap does and what the intervals are; the BPE-minus-unigram differences are paired on the same resample.
- "word_table_md": explains that this cell replaces the corpus-building step of the original script: the arrays are read from the demo file; tokenizer training and corpus download are not in the notebook; the full run's word table is kept on the run's storage volume, not in the repository.
- "selftest_md": what the self-test checks (partial rho behaves on three constructed cases) and that it writes results/selftest.json.
- "point_md": point estimates, bin slopes (bins with fewer than 50 types report no slope, so the demo mostly reports none), median-split rho, count-of-at-least-2 robustness.
- "boot_md": the bootstrap run and the verdict rule for the 0.02 threshold, in one short paragraph.
- "viz_md": what the table and the two plots show (left: R-squared with intervals; right: BPE-minus-unigram rho difference with shaded plus/minus 0.02 band).
- "save_md": the output file results/method_out.json and what it holds.
- "closing": a short interpretation of the demo results for the claim under test: at this 100-type scale the direction matches the full run (BPE pieces carry more frequency signal than unigram pieces at both sizes, and the length-only baseline is lower), but the intervals overlap, the rho difference is inconclusive, and the demo does not test the claim. Say where the full-run evidence lives (the full run's results are kept on the run's volume, not in the repository) and that the demo does not reproduce its numbers.
- "README": a README.md for a GitHub repository whose root is this notebook folder. Sections: "What this is" (one paragraph); "What the notebook does" (the demo scope above, honestly); "Layout" (one line each for code_demo.ipynb, mini_demo_data.json, results/ (created on run: method_out.json, word_table.csv, selftest.json), scratch-free, .aii/ manifest); "How to run" (open code_demo.ipynb in Colab or run it locally with Jupyter after the install cell; no input data needed beyond the mini file, which the loader fetches or reads locally); "Full run" (the full statistics, word table and audit are kept on the run's storage volume and are not in this repository; name the files by their RELATIVE names results/method_out.json and results/word_table.csv); "Restoring removed files" (say that no files were removed from this folder, so no restore step is needed). Never write an absolute server path. Do not include any personal names, email addresses or project ids beyond the repository name given here.

Constraints: no tables in the notebook markdown cells; short paragraphs; keep each cell under about 120 words except "closing" and "README" (under about 300 words each). Use the exact numbers above, no rounding changes. Do not claim the demo reproduces the paper.

Return only the JSON object.
```

### [44] TOOL CALL — Read · 2026-12-22 10:28:16 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md
```

### [45] TOOL RESULT — Read · 2026-12-22 10:28:16 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md", "content": "# Writing rules for every text this skill writes\n\nRead this file first, before writing or revising anything. These rules win over every other\ninstruction in this skill and in any brief: where one of them differs from the page budget, a\nword count, an example or a habit of the field, the rule here is followed. A rule marked\n\"abstract only\" applies to an abstract alone, and \"body text\" to introductions and sections.\nA \"Not this / This\" line under a rule is that rule's example. Most are the owner's own\ncorrections to a draft; the rest were written to illustrate the rule.\n\nWhere a rule in the first part differs from one in the second, the first part wins.\n\n## Part 1: how to write\n\n- Abstract only: an abstract states only the key result numbers. No confidence intervals,\n  p-values, kappas, artifact ids or secondary statistics; they belong in the body. Where the\n  spread matters, say it in a few words of text, not in interval brackets.\n- Use the field's own vocabulary. Check how papers of the same field write, build a word list\n  from them and keep to it; a word not on the list is looked up in those papers first (\"what do\n  similar papers use\"). Never use these words, whatever the field: delve, foster, testament,\n  tapestry, profound, paramount, pivotal, synergy, seamless, holistic, overarching, moreover,\n  inherently. Claude's other habitual words (intricate, showcase and the like) are out unless\n  papers of the field use them.\n- Plain and concise; no jargon. Avoid phrases such as \"marginalise out\". Write \"about\", not the\n  approximately-equal sign. Name the specific noun the first time, not a vague one. Avoid pompous\n  words, fluff and exaggeration. Present scientific and technical claims factually and logically.\n  - Not this: \"design choices\" with no explanation / This: say which design choices\n- No invented shorthand. Use the field's or the course's own words, not labels coined to save\n  space (\"stop test\", \"round\", \"end state\").\n- An abbreviation's letters follow its words, in that order, and the words are spelled out where\n  the abbreviation is introduced.\n  - Not this: \"models\" / This: \"Large Language Models (LLMs)\" at first use\n- No em dashes. Avoid LLM-specific characters such as \"—\". No \"X settles it\". No sentence that\n  sets a point up and gives it after a colon. Write two plain sentences, or join them with \"as\"\n  or \"so\".\n  - Not this: \"The probe has one weakness: it ignores word order.\" / This: \"The probe ignores word order, so it cannot separate these two inputs.\"\n- Avoid LLM-style prose: no colon reveals, no \"we call this ...\" to stage a reveal or relabel a\n  named thing, no runs of short punchy sentences, no tidy triads; no semicolons; split a long\n  sentence into two, with a connector, but do not break it into fragments; old information\n  before new, so each sentence links to the end of the one before.\n- One term per concept, defined in the sentence that first needs it, a term the paper coins\n  marked as such, no new term the paper does not need, and one language for one thing\n  everywhere.\n- Numbers are few, rounded and motivated; every claim keeps the scope of its source and carries\n  its qualifier (the condition a result holds under, stated beside the claim); no vague praise,\n  no comparative without its reference point, no \"this\" without a noun.\n- Writing goes one sentence at a time, each considered before the next, with the sentence's job,\n  the numbers it may state and what the reader already knows in front of the writer. Little\n  thinking per sentence means the brief gave too little to think about.\n- After a problem, say why it matters. A problem sentence is followed by the \"so what\".\n- To shorten, delete what the brief does not need; do not compress what stays. Delete a sentence\n  with no consequence, and maths the reader does not need.\n- Headings are short; a research-question heading is the question itself; the lowest level is\n  the paragraph's point.\n- Abstract only: open with the subject of the story and what it does, in the wide opening that\n  the rule below on the opening sentence describes; never with technical background or a\n  definition of the method.\n- Abstract only: order it as mechanism, stakes, open problem, approach, payoff, and say in one\n  sentence how the project will solve the problem. Keep capability claims and examples (a\n  theorem-proving example, how LLMs became more capable) out of the abstract; they go in the\n  introduction.\n- State a gap with \"However, none of these works ...\" only when the works were named in the\n  sentences just before it; \"these works\" must point at cited or named studies. Without them,\n  tie the gap to the prior-work sentence with \"therefore\" (\"It therefore remains unclear how\n  ...\"). Use \"However\" once, in the last sentence only. Ask \"how\" questions, never \"which\" or\n  \"whether\", also for the sub-questions.\n  - Not this: \"which\" for a research question / This: \"how\", for all of them\n- The opening sentence starts wide. It sets the context: the broad area and the problem a reader\n  from another field already recognises. It carries no technique, method name or mechanism. It\n  is short and plain: one idea, no \"by ...ing\" chain, no term that needs explaining. The\n  specific technique arrives in the second or third sentence, in plain words when it first\n  appears; a mechanism such as \"orthogonalising weights against a refusal direction\" does not\n  belong in an opening at all.\n- Write in a natural, human-driven academic and professional tone. It must be highly readable and\n  scannable for exhausted expert reviewers.\n- Strictly use sentence case for all titles, headings, and subheadings (e.g., \"Methodology for\n  agentic behavior modeling\" NOT \"Methodology For Agentic Behavior Modeling\"). Capitalize only the\n  first word and proper nouns.\n- Use 'we' sparingly. It is fine where the authors act ('We propose', 'We aim to test', 'We\n  release') and where the paper defines a term it coins ('We call this X'), never as filler\n  ('we can see', 'we note that').\n\n## Part 2: what an abstract and a section hold\n\n- [P1, abstract only] Length band: 90 to 180 words, 4 to 9 sentences, one paragraph. The band\n  covers a paper abstract too.\n- [P3, abstract only] State the state of the evidence with its limit built in, and the gap as\n  what stays open: \"leaving open how ...\", \"remains unclear how ...\". Never \"little attention\n  has been paid\".\n- [P7, abstract only] A results abstract has two to five numbers: the headline effect and the\n  one that limits it. This puts a count on the stated rule that an abstract gives only key\n  numbers.\n- [P8, all writing] Each number carries its comparator and unit; never a bare change. Every claim\n  of being \"better\", \"faster\" or \"next-generation\" is immediately followed by a targeted,\n  measurable baseline or a specific methodological approach.\n  - Not this: \"accuracy improves by 12%\" / This: \"accuracy rises from 61% to 73% on the same test set\"\n- [P9, abstract only] A term the paper coined stays out of the abstract unless the same sentence\n  defines it; describe the measure instead.\n- [P10, abstract only] At most one parenthesis, and only to define a term.\n- [P11, all writing] Hedge by scope in the noun phrase, not by modals: no may, might, could,\n  potentially, seems. At most one hedge verb (\"aim to\").\n  - Not this: \"the method may improve robustness\" / This: \"the method improves robustness in two of the four settings\"\n- [P12, all writing] Say a null in one clause with its consequence.\n- [P13, all writing] Tense follows status: present for what is known and what the project does,\n  past for pilots and results, future for deliverables.\n- [P14, all writing] Sentences: mean 18 to 24 words, none over 30. A longer sentence is split into\n  two linked sentences, not fragments, and not a run of short ones.\n- [P15, all writing] Plain verbs: run, keep, show, carry out, fill, release, study; not\n  leverage, facilitate, underscore, showcase.\n  - Not this: \"leverage the results\", \"showcase the gains\" / This: \"use the results\", \"show the gains\"\n- [P16, all writing] Lists of three are parallel in form (all -ing phrases, or all noun\n  phrases), and a colon only introduces a list.\n- [P17, abstract only] Connectors name the move and are rare: therefore for entailment, so for\n  consequence, but for contrast. No Moreover, Furthermore, Notably.\n  - Not this: \"Moreover, the effect holds across seeds.\" / This: \"The effect holds across seeds.\"\n- [P18, abstract only] Name benchmarks, tools and models by name and do not explain them in the\n  abstract.\n- [P20, body text] The introduction opens with the field in numbers: two to four cited findings,\n  each with its comparator, ending on what is left unsettled.\n- [P23, all writing] Rewrite what cannot be read in one pass. Odd collocations (\"carries over\n  across\", \"happen to AI scientists\", \"add less on\") are replaced by the plain verb a reader\n  expects.\n- [P24, all writing] Replace vague strength words (\"crucial\", \"stronger\", \"interpretable\",\n  \"improves lives\") with what changes for the reader.\n- [P26, all writing] A proposal's text is plain; a report may use the field's technical terms.\n", "numLines": 125, "startLine": 1, "totalLines": 125}}
```

### [46] TOOL CALL — Glob · 2026-12-22 10:28:24 UTC

```
Pattern: "**/*"
```

### [47] TOOL RESULT — Glob · 2026-12-22 10:28:24 UTC

```
{"filenames": ["mini_demo_data.json", "scratch/md.json", "scratch/build_nb.py", "results/word_table.csv", "results/selftest.json", "results/method_out.json", "code_demo.ipynb", ".repl_agent.ptylog"], "durationMs": 24, "numFiles": 8, "truncated": false, "totalMatches": 8, "countIsComplete": true}
```

### [48] TOOL CALL — Glob · 2026-12-22 10:28:28 UTC

```
Pattern: ".aii/*"
```

### [49] TOOL RESULT — Glob · 2026-12-22 10:28:28 UTC

```
{"filenames": [], "durationMs": 33, "numFiles": 0, "truncated": false, "totalMatches": 0, "countIsComplete": true}
```

### [50] TOOL CALL — Glob · 2026-12-22 10:28:30 UTC

```
Pattern: "**/.aii*"
```

### [51] TOOL RESULT — Glob · 2026-12-22 10:28:30 UTC

```
{"filenames": [], "durationMs": 36, "numFiles": 0, "truncated": false, "totalMatches": 0, "countIsComplete": true}
```

### [52] TOOL CALL — Read · 2026-12-22 10:28:32 UTC

```
/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/code_demo.ipynb
```

### [53] TOOL RESULT — Read · 2026-12-22 10:28:32 UTC

```
{"type": "notebook", "file": {"filePath": "/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/code_demo.ipynb", "cells": [{"cellType": "markdown", "source": "TEMP placeholder title\n", "cell_id": "99ce6b3e"}, {"cellType": "markdown", "source": "TEMP placeholder install_md\n", "cell_id": "c4ad26da"}, {"cellType": "code", "source": "import subprocess, sys\ndef _pip(*a): subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', *a])\n\n# Every package this notebook imports is pre-installed on Colab, so it is installed\n# only outside Colab, at Colab's exact versions.\nif 'google.colab' not in sys.modules:\n    _pip('numpy==2.0.2', 'pandas==2.2.2', 'scipy==1.16.3', 'matplotlib==3.10.0',\n         'tokenizers==0.22.2', 'datasets==4.0.0')\n", "execution_count": 1, "cell_id": "422db459", "language": "python"}, {"cellType": "markdown", "source": "TEMP placeholder imports_md\n", "cell_id": "2bf86412"}, {"cellType": "code", "source": "import gc\nimport json\nimport math\nimport re\nimport time\nfrom collections import Counter\nfrom pathlib import Path\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nfrom tokenizers import Tokenizer, models, pre_tokenizers, trainers\n\nimport matplotlib.pyplot as plt\n\n# One colour per role, the same in every notebook of this run and in the paper's figures.\nCOLOURS = {\n    \"method\": \"#0173B2\",  # the paper's own method, model or condition\n    \"baseline\": \"#949494\",  # the main baseline, control or reference\n    \"other_1\": \"#DE8F05\",  # the first further comparator\n    \"other_2\": \"#029E73\",  # the second\n    \"other_3\": \"#CC78BC\",  # the third\n    \"other_4\": \"#CA9161\",  # the fourth\n    \"other_5\": \"#56B4E9\",  # the fifth\n}\nplt.rcParams.update({\n    \"font.family\": \"serif\",\n    \"font.serif\": [\"CMU Serif\", \"Computer Modern Roman\", \"DejaVu Serif\"],\n    \"mathtext.fontset\": \"cm\",\n    \"font.size\": 11,\n    \"axes.spines.top\": False,\n    \"axes.spines.right\": False,\n    \"axes.grid\": True,\n    \"axes.grid.axis\": \"y\",\n    \"grid.color\": \"#CCCCCC\",\n    \"grid.alpha\": 0.6,\n    \"axes.axisbelow\": True,\n    \"axes.prop_cycle\": plt.cycler(color=list(COLOURS.values())),\n    \"image.cmap\": \"cividis\",\n    \"legend.frameon\": False,\n    \"figure.constrained_layout.use\": True,\n    \"figure.dpi\": 120,\n})\n", "execution_count": 2, "cell_id": "63a3d9cd", "language": "python"}, {"cellType": "markdown", "source": "TEMP placeholder loader_md\n", "cell_id": "09ff4447"}, {"cellType": "code", "source": "GITHUB_DATA_URL = \"https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json\"\nimport http.client\nimport json\nimport urllib.request\nfrom pathlib import Path\n\ndef load_data():\n    try:\n        with urllib.request.urlopen(GITHUB_DATA_URL, timeout=15) as response:\n            return json.loads(response.read().decode())\n    # Network errors, timeouts, a placeholder URL, bad JSON, a cut-off response.\n    except (OSError, ValueError, http.client.HTTPException) as e:\n        print(\"GitHub data unavailable, using local mini_demo_data.json:\", e)\n    local = Path(\"mini_demo_data.json\")\n    if local.exists(): return json.loads(local.read_text())\n    raise FileNotFoundError(\"Could not load mini_demo_data.json\")\n", "execution_count": 3, "cell_id": "91b26f7e", "language": "python"}, {"cellType": "markdown", "source": "TEMP placeholder data_md\n", "cell_id": "35b2c346"}, {"cellType": "code", "source": "data = load_data()\nexamples = data[\"datasets\"][0][\"examples\"]\nprint(f\"{len(examples)} word types loaded; first: {examples[0]['input']!r}, last: {examples[-1]['input']!r}\")\n", "execution_count": 4, "cell_id": "48cc0e5d", "language": "python", "outputs": [{"output_type": "stream", "text": "GitHub data unavailable, using local mini_demo_data.json: HTTP Error 404: Not Found\n100 word types loaded; first: 'aadt', last: 'the'\n"}]}, {"cellType": "markdown", "source": "TEMP placeholder config_md\n", "cell_id": "0be928f8"}, {"cellType": "code", "source": "# Tunable parameters. Start small; increase in the scaling step if the run stays fast.\nB = 2000                      # bootstrap resamples per interval (original script: 2000)\nBOOT_SEED = 0                # bootstrap seed (original script: 0)\nBIN_MIN_TYPES = 50           # minimum word types in a length bin before its slope is reported\nHYPOTHESIS_THRESHOLD = 0.02  # rho-difference threshold named in the artifact plan\nRES = Path(\"results\")        # output folder (original script: ROOT / \"results\")\n", "execution_count": 5, "cell_id": "49865083", "language": "python"}, {"cellType": "markdown", "source": "TEMP placeholder stats_md\n", "cell_id": "27d5b42a"}, {"cellType": "code", "source": "NAMES = [\"bpe_8k\", \"uni_8k\", \"bpe_16k\", \"uni_16k\"]\nPIECE_COL = {n: f\"piece_{n}\" for n in NAMES}\n\ndef pearson_r2(x, y):\n    if np.ptp(x) == 0 or np.ptp(y) == 0:\n        return float(\"nan\")\n    return float(np.corrcoef(x, y)[0, 1] ** 2)\n\n\ndef spearman(x, y):\n    if np.ptp(x) == 0 or np.ptp(y) == 0:\n        return float(\"nan\")\n    return float(stats.spearmanr(x, y)[0])\n\n\ndef partial_spearman(x, y, z):\n    \"\"\"Spearman partial correlation of x and y controlling for z: rank-transform all three,\n    regress each rank on rank(z) with an intercept, correlate the residuals.\"\"\"\n    rx, ry, rz = stats.rankdata(x), stats.rankdata(y), stats.rankdata(z)\n    X = np.column_stack([np.ones_like(rz), rz])\n    ex = rx - X @ np.linalg.lstsq(X, rx, rcond=None)[0]\n    ey = ry - X @ np.linalg.lstsq(X, ry, rcond=None)[0]\n    # tolerance: when x (or y) is a function of z, its residual is floating-point noise\n    if ex.std() < 1e-9 or ey.std() < 1e-9:\n        return float(\"nan\")\n    return float(np.corrcoef(ex, ey)[0, 1])\n\n\ndef stat_block(piece, logf, clen):\n    return {\n        \"r2\": pearson_r2(piece.astype(float), logf),\n        \"rho\": spearman(piece, logf),\n        \"partial_rho\": partial_spearman(piece, logf, clen),\n    }\n\n\ndef length_bin(c):\n    if c <= 3:\n        return \"1-3\"\n    if c >= 11:\n        return \"11+\"\n    return str(int(c))\n\n\ndef bin_slopes(piece, logf, clen):\n    bins = np.array([length_bin(c) for c in clen])\n    out, wsum, wslope = {}, 0, 0.0\n    for lab in [\"1-3\", \"4\", \"5\", \"6\", \"7\", \"8\", \"9\", \"10\", \"11+\"]:\n        m = bins == lab\n        n = int(m.sum())\n        if n < BIN_MIN_TYPES or np.ptp(piece[m]) == 0:\n            out[lab] = {\"n_types\": n, \"slope\": None}\n            continue\n        slope = float(np.polyfit(piece[m].astype(float), logf[m], 1)[0])\n        out[lab] = {\"n_types\": n, \"slope\": slope}\n        wsum += n\n        wslope += n * slope\n    out[\"count_weighted_mean_slope\"] = (wslope / wsum) if wsum else None\n    return out\n\n\ndef point_estimates(data, logf, clen, mask=None):\n    \"\"\"data: {name: piece array}. Returns per-tokenizer stats plus the length-only baseline.\"\"\"\n    if mask is not None:\n        logf, clen = logf[mask], clen[mask]\n        data = {k: v[mask] for k, v in data.items()}\n    res = {}\n    for n in NAMES:\n        res[n] = stat_block(data[n], logf, clen)\n    res[\"length_only\"] = stat_block(clen, logf, clen)\n    res[\"n_types\"] = int(len(logf))\n    return res\n\n\ndef median_strata(data, logf, clen, above):\n    out = {}\n    for label, m in [(\"above_median\", above), (\"below_or_equal_median\", ~above)]:\n        out[label] = {\"n_types\": int(m.sum())}\n        for n in NAMES:\n            out[label][n] = {\"rho\": spearman(data[n][m], logf[m])}\n    return out\n", "execution_count": 6, "cell_id": "d18fc965", "language": "python"}, {"cellType": "markdown", "source": "TEMP placeholder bootstrap_md\n", "cell_id": "7b3daea2"}, {"cellType": "code", "source": "STAT_KEYS = [\"r2\", \"rho\", \"partial_rho\"]\nDIFFS = {\n    \"bpe_minus_uni_8k\": (\"bpe_8k\", \"uni_8k\"),\n    \"bpe_minus_uni_16k\": (\"bpe_16k\", \"uni_16k\"),\n    \"bpe_16k_minus_8k\": (\"bpe_16k\", \"bpe_8k\"),\n    \"uni_16k_minus_8k\": (\"uni_16k\", \"uni_8k\"),\n}\n\n\ndef bootstrap(data, logf, clen, B, seed):\n    rng = np.random.default_rng(seed)\n    n = len(logf)\n    labels = NAMES + [\"length_only\"]\n    arr = np.full((B, len(labels), len(STAT_KEYS)), np.nan)\n    for b in range(B):\n        idx = rng.integers(0, n, size=n)\n        lf, cl = logf[idx], clen[idx]\n        for i, lab in enumerate(labels):\n            p = cl if lab == \"length_only\" else data[lab][idx]\n            blk = stat_block(p, lf, cl)\n            for j, k in enumerate(STAT_KEYS):\n                arr[b, i, j] = blk[k]\n    out = {\"B\": B, \"seed\": seed, \"n_types\": n, \"intervals\": {}}\n    for i, lab in enumerate(labels):\n        out[\"intervals\"][lab] = {}\n        for j, k in enumerate(STAT_KEYS):\n            out[\"intervals\"][lab][k] = _ci(arr[:, i, j])\n    for dname, (a, bb) in DIFFS.items():\n        ia, ib = labels.index(a), labels.index(bb)\n        out[\"intervals\"][dname] = {}\n        for j, k in enumerate(STAT_KEYS):\n            out[\"intervals\"][dname][k] = _ci(arr[:, ia, j] - arr[:, ib, j])\n    out[\"length_only_bootstrap_mean_minus_point\"] = {\n        k: (float(np.nanmean(arr[:, labels.index(\"length_only\"), j]))\n            if not np.all(np.isnan(arr[:, labels.index(\"length_only\"), j])) else None)\n        for j, k in enumerate(STAT_KEYS)\n    }\n    return out\n\n\ndef _ci(v):\n    v = v[~np.isnan(v)]\n    if v.size == 0:\n        return {\"estimate\": None, \"ci95_lo\": None, \"ci95_hi\": None, \"width\": None, \"n_resamples_valid\": 0}\n    lo, hi = np.percentile(v, [2.5, 97.5])\n    return {\"ci95_lo\": float(lo), \"ci95_hi\": float(hi), \"width\": float(hi - lo),\n            \"mean\": float(v.mean()), \"n_resamples_valid\": int(v.size)}\n\n\ndef classify_rho_difference(ci):\n    \"\"\"Relative to the +/-0.02 threshold in the hypothesis.\"\"\"\n    if ci[\"ci95_lo\"] is None:\n        return \"not computable\"\n    lo, hi = ci[\"ci95_lo\"], ci[\"ci95_hi\"]\n    if lo > HYPOTHESIS_THRESHOLD or hi < -HYPOTHESIS_THRESHOLD:\n        return \"difference exceeds 0.02 (CI excludes the threshold band)\"\n    if -HYPOTHESIS_THRESHOLD <= lo and hi <= HYPOTHESIS_THRESHOLD:\n        return \"no difference beyond 0.02 (CI inside the threshold band)\"\n    return \"inconclusive (CI straddles the 0.02 band)\"\n", "execution_count": 7, "cell_id": "ef5432a8", "language": "python"}, {"cellType": "markdown", "source": "TEMP placeholder word_table_md\n", "cell_id": "cc5bba68"}, {"cellType": "code", "source": "# The original script builds these arrays from the WikiText-103 corpus. Here they come from\n# the demo file: each example is one word type with its held-out count and the piece count\n# each tokenizer assigns to the word alone.\ntypes = [e[\"input\"] for e in examples]\ncnt = np.array([int(e[\"output\"]) for e in examples], dtype=np.int64)\npieces = {n: np.array([int(e[f\"predict_{n}\"]) for e in examples], dtype=np.int64) for n in NAMES}\nlogf = np.log(cnt.astype(float))\nclen = np.array([len(w) for w in types], dtype=np.int64)\nabove = cnt > np.median(cnt)\n\nfor n in NAMES:\n    assert pieces[n].min() >= 1 and (pieces[n] <= clen).all(), f\"piece count out of range for {n}\"\n\ntable = pd.DataFrame({\n    \"word\": types,\n    \"count\": cnt,\n    \"log_freq\": logf,\n    \"char_len\": clen,\n    **{PIECE_COL[n]: pieces[n] for n in NAMES},\n    \"freq_median_bin\": np.where(above, \"above\", \"below_or_equal\"),\n})\nassert not table.isna().any().any(), \"NaN in word table\"\nRES.mkdir(parents=True, exist_ok=True)\ntable.to_csv(RES / \"word_table.csv\", index=False)\nprint(f\"word table: {len(table)} rows\")\ntable.head()\n", "execution_count": 8, "cell_id": "2b520a38", "language": "python", "outputs": [{"output_type": "stream", "text": "word table: 100 rows\n"}, {"output_type": "execute_result", "text": "           word  count  log_freq  char_len  piece_bpe_8k  piece_uni_8k  \\\n0          aadt      1       0.0         4             3             4   \n1        alcott      1       0.0         6             2             3   \n2           ard      1       0.0         3             1             3   \n3      balasore      1       0.0         8             3             6   \n4  bloemfontein      1       0.0        12             6            11   \n\n   piece_bpe_16k  piece_uni_16k freq_median_bin  \n0              3              4  below_or_equal  \n1              2              3  below_or_equal  \n2              1              3  below_or_equal  \n3              3              5  below_or_equal  \n4              5              7  below_or_equal  "}]}, {"cellType": "markdown", "source": "TEMP placeholder selftest_md\n", "cell_id": "f5c3cb97"}, {"cellType": "code", "source": "def selftest():\n    rng = np.random.default_rng(0)\n    checks = {}\n    # (a) outcome depends only on length -> partial rho of a length-determined piece count ~ 0\n    n = 5000\n    clen_s = rng.integers(1, 15, size=n)\n    piece = clen_s + rng.normal(0, 0.05, size=n)  # piece tracks length almost exactly\n    y = 0.8 * clen_s + rng.normal(0, 1.0, size=n)  # outcome depends only on length\n    checks[\"partial_rho_outcome_depends_only_on_length\"] = partial_spearman(piece, y, clen_s)\n    # (b) piece = char_len: partial rho must be degenerate (nan), not a spurious number\n    checks[\"partial_rho_piece_equals_length_is_nan\"] = partial_spearman(clen_s, y, clen_s)\n    # (c) spearman tie handling: many ties (count 1) should still give a valid rho in [-1, 1]\n    ties = rng.integers(1, 3, size=n).astype(float)\n    checks[\"spearman_with_heavy_ties\"] = spearman(ties, y)\n    # (d) a piece that carries an extra signal beyond length should have partial rho clearly > 0\n    extra = rng.normal(size=n)\n    piece2 = clen_s + extra\n    y2 = 0.5 * clen_s + 0.8 * extra + rng.normal(0, 0.5, size=n)\n    checks[\"partial_rho_with_extra_signal_expected_positive\"] = partial_spearman(piece2, y2, clen_s)\n    ok = (abs(checks[\"partial_rho_outcome_depends_only_on_length\"]) < 0.05\n          and math.isnan(checks[\"partial_rho_piece_equals_length_is_nan\"])\n          and -1 <= checks[\"spearman_with_heavy_ties\"] <= 1\n          and checks[\"partial_rho_with_extra_signal_expected_positive\"] > 0.3)\n    checks[\"all_passed\"] = bool(ok)\n    RES.mkdir(parents=True, exist_ok=True)\n    with open(RES / \"selftest.json\", \"w\") as fh:\n        json.dump(checks, fh, indent=2)\n    print(\"selftest:\", json.dumps(checks, indent=2))\n    if not ok:\n        raise SystemExit(\"selftest failed\")\n\n\nselftest()\n", "execution_count": 9, "cell_id": "def3c727", "language": "python", "outputs": [{"output_type": "stream", "text": "selftest: {\n  \"partial_rho_outcome_depends_only_on_length\": 0.006774647427563901,\n  \"partial_rho_piece_equals_length_is_nan\": NaN,\n  \"spearman_with_heavy_ties\": -0.005650709805846416,\n  \"partial_rho_with_extra_signal_expected_positive\": 0.8409886836656051,\n  \"all_passed\": true\n}\n"}]}, {"cellType": "markdown", "source": "TEMP placeholder point_md\n", "cell_id": "14d89eef"}, {"cellType": "code", "source": "point = point_estimates(pieces, logf, clen)\nbins = {n: bin_slopes(pieces[n], logf, clen) for n in NAMES}\nbins[\"length_only\"] = bin_slopes(clen, logf, clen)\nstrata = median_strata(pieces, logf, clen, above)\nmask2 = cnt >= 2\nrobust2 = point_estimates(pieces, logf, clen, mask=mask2)\nprint(\"primary point estimates:\", json.dumps({k: point[k] for k in NAMES + [\"length_only\"]}, indent=1))\n", "execution_count": 10, "cell_id": "451ea229", "language": "python", "outputs": [{"output_type": "stream", "text": "primary point estimates: {\n \"bpe_8k\": {\n  \"r2\": 0.20412195616713294,\n  \"rho\": -0.5154287738538058,\n  \"partial_rho\": -0.5130497202828238\n },\n \"uni_8k\": {\n  \"r2\": 0.16133091074154235,\n  \"rho\": -0.5474201434485215,\n  \"partial_rho\": -0.542443668082004\n },\n \"bpe_16k\": {\n  \"r2\": 0.16209340881269843,\n  \"rho\": -0.545652459441212,\n  \"partial_rho\": -0.5398589820430406\n },\n \"uni_16k\": {\n  \"r2\": 0.11608690839389021,\n  \"rho\": -0.44297498881848946,\n  \"partial_rho\": -0.4427106764245309\n },\n \"length_only\": {\n  \"r2\": 0.033343069411256254,\n  \"rho\": -0.09853115035765278,\n  \"partial_rho\": NaN\n }\n}\n"}]}, {"cellType": "markdown", "source": "TEMP placeholder boot_md\n", "cell_id": "bb138466"}, {"cellType": "code", "source": "boot = bootstrap(pieces, logf, clen, B, seed=BOOT_SEED)\ndiff_verdict = {\n    \"rho_bpe_minus_uni_8k\": classify_rho_difference(boot[\"intervals\"][\"bpe_minus_uni_8k\"][\"rho\"]),\n    \"rho_bpe_minus_uni_16k\": classify_rho_difference(boot[\"intervals\"][\"bpe_minus_uni_16k\"][\"rho\"]),\n}\nprint(json.dumps(diff_verdict, indent=2))\n", "execution_count": 11, "cell_id": "3cfe1055", "language": "python", "outputs": [{"output_type": "stream", "text": "{\n  \"rho_bpe_minus_uni_8k\": \"inconclusive (CI straddles the 0.02 band)\",\n  \"rho_bpe_minus_uni_16k\": \"inconclusive (CI straddles the 0.02 band)\"\n}\n"}]}, {"cellType": "markdown", "source": "TEMP placeholder viz_md\n", "cell_id": "45d31310"}, {"cellType": "code", "source": "def fmt_ci(c):\n    if c[\"ci95_lo\"] is None:\n        return \"n/a\"\n    return f\"[{c['ci95_lo']:.3f}, {c['ci95_hi']:.3f}]\"\n\n# Results table: one row per model, with bootstrap 95% intervals on R-squared and rho.\nrows = []\nfor n in NAMES + [\"length_only\"]:\n    iv = boot[\"intervals\"][n]\n    rows.append({\"model\": n, \"R2\": point[n][\"r2\"], \"R2 95% CI\": fmt_ci(iv[\"r2\"]),\n                 \"rho\": point[n][\"rho\"], \"rho 95% CI\": fmt_ci(iv[\"rho\"]),\n                 \"partial rho\": point[n][\"partial_rho\"]})\nresults_table = pd.DataFrame(rows)\nprint(results_table.round(3).to_string(index=False))\n\nlabels = NAMES + [\"length_only\"]\ncolours = [COLOURS[\"method\"], COLOURS[\"other_1\"], COLOURS[\"other_2\"], COLOURS[\"other_3\"], COLOURS[\"baseline\"]]\nfig, axes = plt.subplots(1, 2, figsize=(10, 3.8))\n\n# Left: R-squared of log count on piece count, with bootstrap intervals.\nax = axes[0]\nr2 = np.array([point[n][\"r2\"] for n in labels])\nlo = np.array([boot[\"intervals\"][n][\"r2\"][\"ci95_lo\"] for n in labels], dtype=float)\nhi = np.array([boot[\"intervals\"][n][\"r2\"][\"ci95_hi\"] for n in labels], dtype=float)\nax.bar(range(len(labels)), r2, color=colours, yerr=[r2 - lo, hi - r2], capsize=4)\nax.set_xticks(range(len(labels)), labels, rotation=20)\nax.set_ylabel(\"R-squared (log count on pieces)\")\nax.set_title(\"Frequency signal per model\")\n\n# Right: rho difference between tokenizers, with the +/-0.02 threshold band.\nax = axes[1]\ndnames = [\"bpe_minus_uni_8k\", \"bpe_minus_uni_16k\"]\nfor i, d in enumerate(dnames):\n    iv = boot[\"intervals\"][d][\"rho\"]\n    est = point[\"bpe_8k\" if i == 0 else \"bpe_16k\"][\"rho\"] - point[\"uni_8k\" if i == 0 else \"uni_16k\"][\"rho\"]\n    ax.errorbar(i, est, yerr=[[est - iv[\"ci95_lo\"]], [iv[\"ci95_hi\"] - est]], fmt=\"o\",\n                color=COLOURS[\"method\"], capsize=4)\nax.axhspan(-HYPOTHESIS_THRESHOLD, HYPOTHESIS_THRESHOLD, color=COLOURS[\"baseline\"], alpha=0.2)\nax.axhline(0, color=COLOURS[\"baseline\"], lw=1)\nax.set_xticks(range(len(dnames)), [\"8k\", \"16k\"])\nax.set_ylabel(\"rho(BPE) - rho(unigram)\")\nax.set_title(\"Rho difference, shaded: +/-0.02\")\nplt.show()\n", "execution_count": 12, "cell_id": "7de9007f", "language": "python", "outputs": [{"output_type": "stream", "text": "Outputs are too large to include. Use Bash with: cat <notebook_path> | jq '.cells[24].outputs'"}]}, {"cellType": "markdown", "source": "TEMP placeholder save_md\n", "cell_id": "5e40d7fd"}, {"cellType": "code", "source": "RES.mkdir(parents=True, exist_ok=True)\nout = {\n    \"artifact\": \"Tokenizer pieces vs word frequency (notebook demo)\",\n    \"demo_subset_types\": len(types),\n    \"word_types_count_ge2\": int(mask2.sum()),\n    \"primary_point\": point,\n    \"primary_bin_slopes\": bins,\n    \"primary_median_strata_rho\": strata,\n    \"primary_bootstrap\": boot,\n    \"primary_rho_difference_vs_0.02_threshold\": diff_verdict,\n    \"robustness_count_ge2\": {\"n_types\": int(mask2.sum()), **robust2},\n    \"settings\": {\"bootstrap_B\": B, \"bootstrap_seed\": BOOT_SEED,\n                 \"bin_min_types\": BIN_MIN_TYPES, \"rho_threshold\": HYPOTHESIS_THRESHOLD},\n}\n\ndef clean(o):\n    if isinstance(o, dict):\n        return {k: clean(v) for k, v in o.items()}\n    if isinstance(o, (list, tuple)):\n        return [clean(v) for v in o]\n    if isinstance(o, (np.integer,)):\n        return int(o)\n    if isinstance(o, (np.floating, float)):\n        return None if math.isnan(float(o)) else float(o)\n    return o\n\nwith open(RES / \"method_out.json\", \"w\") as fh:\n    json.dump(clean(out), fh, indent=2)\nprint(\"wrote\", RES / \"method_out.json\")\n", "execution_count": 13, "cell_id": "2a936f93", "language": "python", "outputs": [{"output_type": "stream", "text": "wrote results/method_out.json\n"}]}, {"cellType": "markdown", "source": "TEMP placeholder closing\n", "cell_id": "e249f990"}]}}
```

### [54] ASSISTANT · 2026-12-22 10:31:40 UTC

```
{"title":"# Tokenizer pieces vs word frequency\n\nThis study asks how the choice of subword tokenizer, byte-pair encoding (BPE) or unigram, affects how much word-frequency information the segmentation carries. The notebook reruns the full analysis pipeline on a 100-type demo subset of the 16,432-type word table from the full run, so its numbers are not the paper's numbers. The whole notebook runs in about one minute.","install_md":"The install cell installs Colab-pinned package versions only when running outside Colab. On Colab the packages are already present, so nothing is reinstalled.","imports_md":"The imports are the same as in the original script. The figure color palette and style are shared across all notebooks of this run.","loader_md":"The loader tries a GitHub raw URL first. The URL is not live until the repository is published, so the loader falls back to the local file mini_demo_data.json.","data_md":"The demo file holds 100 word types chosen evenly across the frequency range of the full 16,432-type table. Each record stores the word, its held-out count, the number of pieces each of the four tokenizers produces, and the character length. Of these 100 types, 56 have a held-out count of at least 2. This is a small subset, so the statistics here are noisier than the full run's.","config_md":"B sets the bootstrap resample count at 2,000, the same value as the original script. BIN_MIN_TYPES is 50, the minimum number of word types in a length bin before its slope is reported. HYPOTHESIS_THRESHOLD is 0.02, the rho-difference band named in the study plan. All values match the original run.","stats_md":"These functions are the original analysis code. R-squared measures how much variance in log word frequency a linear fit to piece count explains. Spearman rho measures rank correlation between piece count and log frequency. Partial rho removes the effect of character length from that rank correlation.","bootstrap_md":"The bootstrap draws 2,000 resamples with replacement from the word-type table. Each resample computes R-squared, Spearman rho, and partial rho for every tokenizer. The BPE-minus-unigram differences are paired on the same resample, so the intervals reflect the correlation between the two estimates. The 95% interval is the 2.5th to 97.5th percentile of the resample distribution.","word_table_md":"This cell replaces the corpus-building step of the original script. The original downloads WikiText-103 (about 180 MB of text), trains four tokenizers, and builds the full word table from scratch. Here the arrays come directly from the demo file. Tokenizer training and corpus download are not in the notebook. The full run's word table is kept on the run's storage volume, not in this repository.","selftest_md":"The self-test checks properties of the partial-rho function on constructed data. When the outcome depends only on length, partial rho is near zero. When piece count equals character length exactly, the residual is degenerate and partial rho returns NaN. When piece count carries extra signal beyond length, partial rho is positive. A fourth check confirms that Spearman rho handles heavy ties. The test writes results/selftest.json.","point_md":"This cell computes point estimates of R-squared, Spearman rho, and partial rho for all four tokenizers and the length-only baseline. Bin slopes group words by character length, but bins with fewer than 50 types report no slope, so the demo mostly reports none. The median-split rho and the count-of-at-least-2 robustness check (56 types) are also computed here.","boot_md":"The bootstrap runs 2,000 resamples and applies the verdict rule. If the 95% interval for the BPE-minus-unigram rho difference lies entirely outside the plus-or-minus 0.02 band, the difference is declared real. If it lies entirely inside, there is no difference beyond 0.02. If the interval straddles the band, the result is inconclusive.","viz_md":"The table shows R-squared, Spearman rho, partial rho, and 95% bootstrap intervals for each tokenizer and the length-only baseline. The left plot shows R-squared with bootstrap intervals for all five conditions. The right plot shows the BPE-minus-unigram rho difference at each vocabulary size, with a shaded band at plus-or-minus 0.02.","save_md":"This cell writes results/method_out.json. It holds point estimates, bin slopes, median-split rho, bootstrap intervals, the rho-difference verdicts, and the robustness check for types with count of at least 2.","closing":"On this 100-type demo subset, the direction of the effect matches the full run. BPE pieces explain more log-frequency variance than unigram pieces at both vocabulary sizes, with R-squared 0.204 against 0.161 at 8k and 0.162 against 0.116 at 16k. The length-only baseline sits lower at 0.033. The bootstrap intervals are wide, as expected for 100 types. The BPE-minus-unigram rho difference is inconclusive at both 8k and 16k because the intervals straddle the plus-or-minus 0.02 band. The demo runs the full pipeline but does not reproduce the paper's numbers or test the claim.\n\nThe full run used all 16,432 word types. Its rho-difference interval at 8k excluded the 0.02 band, supporting the finding that BPE segmentations carry more word-frequency information than unigram segmentations at that vocabulary size. The full run's results, word table, and audit are kept on the run's storage volume, not in this repository. The relevant files are results/method_out.json and results/word_table.csv.","README":"# Tokenizer pieces vs word frequency\n\n## What this is\n\nThis repository holds a demo notebook for the study \"Tokenizer pieces vs word frequency.\" The study asks whether byte-pair encoding (BPE) produces subword segmentations that carry more word-frequency information than unigram segmentations, at vocabulary sizes 8,000 and 16,000, on English WikiText-103 text.\n\n## What the notebook does\n\nThe notebook does not retrain tokenizers and does not download the WikiText-103 corpus. It loads a 100-type demo subset of the full 16,432-type word table and reruns the analysis pipeline end to end. Statistics include R-squared, Spearman rho, partial rho controlling for word length, and 2,000-resample bootstrap 95% intervals. The notebook's numbers are not the paper's numbers. 100 types give much wider intervals, and the rho-difference verdict is inconclusive at both vocabulary sizes.\n\n## Layout\n\n- `code_demo.ipynb` -- the demo notebook\n- `mini_demo_data.json` -- 100 word types with held-out counts and piece counts\n- `results/` -- created on run: `method_out.json`, `word_table.csv`, `selftest.json`\n- No scratch files are included\n- `.aii/` -- manifest\n\n## How to run\n\nOpen `code_demo.ipynb` in Colab or run it locally with Jupyter after the install cell. No input data is needed beyond `mini_demo_data.json`, which the loader fetches from GitHub or reads locally.\n\n## Full run\n\nThe full statistics, word table, and audit are kept on the run's storage volume and are not in this repository. The relevant output files are `results/method_out.json` and `results/word_table.csv`.\n\n## Restoring removed files\n\nNo files were removed from this folder, so no restore step is needed."}
```

### [55] TOOL RESULT — Agent · 2026-12-22 10:31:40 UTC

```
{"status": "completed", "prompt": "You write reader-facing prose for a demo Jupyter notebook and its README. Return the text only: do NOT write any files. Return one JSON object (no code fence needed, but valid JSON) with exactly these keys, each value a Markdown string.\n\nAUDIENCE: a researcher reviewing this study who will run the notebook in Colab or locally. Plain, precise English. No hype. Short sentences where possible.\n\nWHAT THE STUDY IS: Does the choice of subword tokenizer (byte-pair encoding, BPE, vs unigram) change how much word-frequency information the segmentation carries? BPE and unigram tokenizers were trained at vocabulary sizes 8,000 and 16,000 on a 20-million-word prefix of English WikiText-103 training text. For each of 16,432 held-out lowercase alphabetic word types (length 1 to 30) in the WikiText-103 validation split, the study records the held-out count, the character length, and the number of pieces each tokenizer uses for the word alone. Statistics: R-squared of log count on piece count, Spearman rho, and rho with word length partialled out (rank-based partial correlation). Bootstrap 95% intervals (2,000 resamples over word types) on each statistic and on the BPE-minus-unigram differences. A threshold of 0.02 on the rho difference is named in the plan.\n\nFULL-RUN RESULTS (the original script, not in this notebook): R-squared BPE 8k 0.250, unigram 8k 0.133, BPE 16k 0.181, unigram 16k 0.088; length-only baseline 0.042. The rho-difference interval at 8k excludes the 0.02 band. Limits: the training text is a 20M-word prefix; types are lowercase alphabetic words only; only three tokenizer-training windows were used for repeats.\n\nWHAT THE NOTEBOOK DOES (differs from the full run, and the text must say so plainly):\n- It does NOT retrain tokenizers and does NOT download the WikiText-103 corpus (about 180 MB of text plus minutes of tokenizer training). The piece counts per word come from the full run and are stored in a demo file.\n- The demo file holds 100 word types chosen evenly across the frequency range of the full 16,432-type table (56 of them have count of at least 2). Every statistic is recomputed from these 100 types with the same functions as the original script.\n- Bootstrap resamples: 2,000, the original value. The whole notebook runs in about one minute.\n- The data is loaded from a GitHub raw URL with a local fallback file: the URL is not live yet, so the local file is used until the repository is published.\n- The notebook's numbers are NOT the paper's numbers: 100 types give much wider intervals. They show the pipeline working end to end, not the result.\n\nDEMO RESULTS (B=2000, 100 types; interval = 95% bootstrap): R-squared bpe_8k 0.204 [0.112, 0.348]; uni_8k 0.161 [0.083, 0.304]; bpe_16k 0.162 [0.089, 0.289]; uni_16k 0.116 [0.039, 0.232]; length_only 0.033 [0.000, 0.122]. Spearman rho: bpe_8k -0.515 [-0.663, -0.347]; uni_8k -0.547 [-0.696, -0.372]; bpe_16k -0.546 [-0.680, -0.391]; uni_16k -0.443 [-0.603, -0.256]; length_only -0.099 [-0.292, 0.116]. Verdicts from the 0.02 rule: the BPE-minus-unigram rho difference is inconclusive at both 8k and 16k (the interval straddles the 0.02 band). Self-test checks passed.\n\nKEYS AND WHAT EACH COVERS:\n- \"title\": a level-1 title \"Tokenizer pieces vs word frequency\" plus 2-3 sentences: what the study asks, what this notebook does (the demo scope above), how long it runs.\n- \"install_md\": one or two sentences: the install cell installs the Colab-pinned versions only outside Colab; on Colab nothing is reinstalled.\n- \"imports_md\": one or two sentences: the original imports are kept; the figure style is shared across this run's notebooks.\n- \"loader_md\": explains the data-loading helper: tries the GitHub raw URL, falls back to the local mini_demo_data.json; the URL is not live until the repository is published.\n- \"data_md\": what the demo file contains (100 word types, the fields: word, held-out count, piece counts per tokenizer, length-only baseline), and why it is a subset.\n- \"config_md\": explains the configuration cell: B is the bootstrap resample count (original 2000), BIN_MIN_TYPES, the 0.02 threshold; and that the notebook keeps the original values.\n- \"stats_md\": the statistics functions are the original code; what R-squared, Spearman rho and partial rho measure, one sentence each.\n- \"bootstrap_md\": what the bootstrap does and what the intervals are; the BPE-minus-unigram differences are paired on the same resample.\n- \"word_table_md\": explains that this cell replaces the corpus-building step of the original script: the arrays are read from the demo file; tokenizer training and corpus download are not in the notebook; the full run's word table is kept on the run's storage volume, not in the repository.\n- \"selftest_md\": what the self-test checks (partial rho behaves on three constructed cases) and that it writes results/selftest.json.\n- \"point_md\": point estimates, bin slopes (bins with fewer than 50 types report no slope, so the demo mostly reports none), median-split rho, count-of-at-least-2 robustness.\n- \"boot_md\": the bootstrap run and the verdict rule for the 0.02 threshold, in one short paragraph.\n- \"viz_md\": what the table and the two plots show (left: R-squared with intervals; right: BPE-minus-unigram rho difference with shaded plus/minus 0.02 band).\n- \"save_md\": the output file results/method_out.json and what it holds.\n- \"closing\": a short interpretation of the demo results for the claim under test: at this 100-type scale the direction matches the full run (BPE pieces carry more frequency signal than unigram pieces at both sizes, and the length-only baseline is lower), but the intervals overlap, the rho difference is inconclusive, and the demo does not test the claim. Say where the full-run evidence lives (the full run's results are kept on the run's volume, not in the repository) and that the demo does not reproduce its numbers.\n- \"README\": a README.md for a GitHub repository whose root is this notebook folder. Sections: \"What this is\" (one paragraph); \"What the notebook does\" (the demo scope above, honestly); \"Layout\" (one line each for code_demo.ipynb, mini_demo_data.json, results/ (created on run: method_out.json, word_table.csv, selftest.json), scratch-free, .aii/ manifest); \"How to run\" (open code_demo.ipynb in Colab or run it locally with Jupyter after the install cell; no input data needed beyond the mini file, which the loader fetches or reads locally); \"Full run\" (the full statistics, word table and audit are kept on the run's storage volume and are not in this repository; name the files by their RELATIVE names results/method_out.json and results/word_table.csv); \"Restoring removed files\" (say that no files were removed from this folder, so no restore step is needed). Never write an absolute server path. Do not include any personal names, email addresses or project ids beyond the repository name given here.\n\nConstraints: no tables in the notebook markdown cells; short paragraphs; keep each cell under about 120 words except \"closing\" and \"README\" (under about 300 words each). Use the exact numbers above, no rounding changes. Do not claim the demo reproduces the paper.\n\nReturn only the JSON object.", "agentId": "a87993426f430c296", "agentType": "writer", "toolsUsed": ["Glob", "Read"], "harnessNoteCount": 0, "harnessTailCount": 0, "adviceNotes": [], "harnessSectionHash": "b265fc63ecf87ee6", "content": [{"type": "text", "text": "{\"title\":\"# Tokenizer pieces vs word frequency\\n\\nThis study asks how the choice of subword tokenizer, byte-pair encoding (BPE) or unigram, affects how much word-frequency information the segmentation carries. The notebook reruns the full analysis pipeline on a 100-type demo subset of the 16,432-type word table from the full run, so its numbers are not the paper's numbers. The whole notebook runs in about one minute.\",\"install_md\":\"The install cell installs Colab-pinned package versions only when running outside Colab. On Colab the packages are already present, so nothing is reinstalled.\",\"imports_md\":\"The imports are the same as in the original script. The figure color palette and style are shared across all notebooks of this run.\",\"loader_md\":\"The loader tries a GitHub raw URL first. The URL is not live until the repository is published, so the loader falls back to the local file mini_demo_data.json.\",\"data_md\":\"The demo file holds 100 word types chosen evenly across the frequency range of the full 16,432-type table. Each record stores the word, its held-out count, the number of pieces each of the four tokenizers produces, and the character length. Of these 100 types, 56 have a held-out count of at least 2. This is a small subset, so the statistics here are noisier than the full run's.\",\"config_md\":\"B sets the bootstrap resample count at 2,000, the same value as the original script. BIN_MIN_TYPES is 50, the minimum number of word types in a length bin before its slope is reported. HYPOTHESIS_THRESHOLD is 0.02, the rho-difference band named in the study plan. All values match the original run.\",\"stats_md\":\"These functions are the original analysis code. R-squared measures how much variance in log word frequency a linear fit to piece count explains. Spearman rho measures rank correlation between piece count and log frequency. Partial rho removes the effect of character length from that rank correlation.\",\"bootstrap_md\":\"The bootstrap draws 2,000 resamples with replacement from the word-type table. Each resample computes R-squared, Spearman rho, and partial rho for every tokenizer. The BPE-minus-unigram differences are paired on the same resample, so the intervals reflect the correlation between the two estimates. The 95% interval is the 2.5th to 97.5th percentile of the resample distribution.\",\"word_table_md\":\"This cell replaces the corpus-building step of the original script. The original downloads WikiText-103 (about 180 MB of text), trains four tokenizers, and builds the full word table from scratch. Here the arrays come directly from the demo file. Tokenizer training and corpus download are not in the notebook. The full run's word table is kept on the run's storage volume, not in this repository.\",\"selftest_md\":\"The self-test checks properties of the partial-rho function on constructed data. When the outcome depends only on length, partial rho is near zero. When piece count equals character length exactly, the residual is degenerate and partial rho returns NaN. When piece count carries extra signal beyond length, partial rho is positive. A fourth check confirms that Spearman rho handles heavy ties. The test writes results/selftest.json.\",\"point_md\":\"This cell computes point estimates of R-squared, Spearman rho, and partial rho for all four tokenizers and the length-only baseline. Bin slopes group words by character length, but bins with fewer than 50 types report no slope, so the demo mostly reports none. The median-split rho and the count-of-at-least-2 robustness check (56 types) are also computed here.\",\"boot_md\":\"The bootstrap runs 2,000 resamples and applies the verdict rule. If the 95% interval for the BPE-minus-unigram rho difference lies entirely outside the plus-or-minus 0.02 band, the difference is declared real. If it lies entirely inside, there is no difference beyond 0.02. If the interval straddles the band, the result is inconclusive.\",\"viz_md\":\"The table shows R-squared, Spearman rho, partial rho, and 95% bootstrap intervals for each tokenizer and the length-only baseline. The left plot shows R-squared with bootstrap intervals for all five conditions. The right plot shows the BPE-minus-unigram rho difference at each vocabulary size, with a shaded band at plus-or-minus 0.02.\",\"save_md\":\"This cell writes results/method_out.json. It holds point estimates, bin slopes, median-split rho, bootstrap intervals, the rho-difference verdicts, and the robustness check for types with count of at least 2.\",\"closing\":\"On this 100-type demo subset, the direction of the effect matches the full run. BPE pieces explain more log-frequency variance than unigram pieces at both vocabulary sizes, with R-squared 0.204 against 0.161 at 8k and 0.162 against 0.116 at 16k. The length-only baseline sits lower at 0.033. The bootstrap intervals are wide, as expected for 100 types. The BPE-minus-unigram rho difference is inconclusive at both 8k and 16k because the intervals straddle the plus-or-minus 0.02 band. The demo runs the full pipeline but does not reproduce the paper's numbers or test the claim.\\n\\nThe full run used all 16,432 word types. Its rho-difference interval at 8k excluded the 0.02 band, supporting the finding that BPE segmentations carry more word-frequency information than unigram segmentations at that vocabulary size. The full run's results, word table, and audit are kept on the run's storage volume, not in this repository. The relevant files are results/method_out.json and results/word_table.csv.\",\"README\":\"# Tokenizer pieces vs word frequency\\n\\n## What this is\\n\\nThis repository holds a demo notebook for the study \\\"Tokenizer pieces vs word frequency.\\\" The study asks whether byte-pair encoding (BPE) produces subword segmentations that carry more word-frequency information than unigram segmentations, at vocabulary sizes 8,000 and 16,000, on English WikiText-103 text.\\n\\n## What the notebook does\\n\\nThe notebook does not retrain tokenizers and does not download the WikiText-103 corpus. It loads a 100-type demo subset of the full 16,432-type word table and reruns the analysis pipeline end to end. Statistics include R-squared, Spearman rho, partial rho controlling for word length, and 2,000-resample bootstrap 95% intervals. The notebook's numbers are not the paper's numbers. 100 types give much wider intervals, and the rho-difference verdict is inconclusive at both vocabulary sizes.\\n\\n## Layout\\n\\n- `code_demo.ipynb` -- the demo notebook\\n- `mini_demo_data.json` -- 100 word types with held-out counts and piece counts\\n- `results/` -- created on run: `method_out.json`, `word_table.csv`, `selftest.json`\\n- No scratch files are included\\n- `.aii/` -- manifest\\n\\n## How to run\\n\\nOpen `code_demo.ipynb` in Colab or run it locally with Jupyter after the install cell. No input data is needed beyond `mini_demo_data.json`, which the loader fetches from GitHub or reads locally.\\n\\n## Full run\\n\\nThe full statistics, word table, and audit are kept on the run's storage volume and are not in this repository. The relevant output files are `results/method_out.json` and `results/word_table.csv`.\\n\\n## Restoring removed files\\n\\nNo files were removed from this folder, so no restore step is needed.\"}"}], "resolvedModel": "claude-opus-4-6[1m]", "totalDurationMs": 208154, "totalTokens": 29910, "totalToolUseCount": 5, "usage": {"output_tokens_details": {"thinking_tokens": 9159}, "input_tokens": 1, "cache_creation_input_tokens": 7361, "cache_read_input_tokens": 11510, "output_tokens": 11038, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 0, "ephemeral_5m_input_tokens": 7361}, "inference_geo": "global", "iterations": [{"input_tokens": 1, "output_tokens": 11038, "cache_read_input_tokens": 11510, "cache_creation_input_tokens": 7361, "cache_creation": {"ephemeral_5m_input_tokens": 7361, "ephemeral_1h_input_tokens": 0}, "type": "message"}], "speed": "standard", "fallback_credit": null}, "toolStats": {"readCount": 2, "searchCount": 3, "bashCount": 0, "editFileCount": 0, "linesAdded": 0, "linesRemoved": 0, "otherToolCount": 0}, "toolsUsedLine": "<tools-used-before-summary>Glob</tools-used-before-summary>", "canContinueAgent": true}
```

### [56] ASSISTANT · 2026-12-22 10:31:50 UTC

```
The writer returned all the text. I'll store it as the markdown source for the builder, and write the README from the same brief.
```

### [57] TOOL CALL — Write · 2026-12-22 10:31:50 UTC

```
File: /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/scratch/md.json

{"title":"# Tokenizer pieces vs word frequency\n\nThis study asks how the choice of subword tokenizer, byte-pair encoding (BPE) or unigram, affects how much word-frequency information the segmentation carries. The notebook reruns the full analysis pipeline on a 100-type demo subset of the 16,432-type word table from the full run, so its numbers are not the paper's numbers. The whole notebook runs in about one minute.",
"install_md":"The install cell installs Colab-pinned package versions only when running outside Colab. On Colab the packages are already present, so nothing is reinstalled.",
"imports_md":"The imports are the same as in the original script. The figure color palette and style are shared across all notebooks of this run.",
"loader_md":"The loader tries a GitHub raw URL first. The URL is not live until the repository is published, so the loader falls back to the local file mini_demo_data.json.",
"data_md":"The demo file holds 100 word types chosen evenly across the frequency range of the full 16,432-type table. Each record stores the word, its held-out count, the number of pieces each of the four tokenizers produces, and the character length. Of these 100 types, 56 have a held-out count of at least 2. This is a small subset, so the statistics here are noisier than the full run's.",
"config_md":"B sets the bootstrap resample count at 2,000, the same value as the original script. BIN_MIN_TYPES is 50, the minimum number of word types in a length bin before its slope is reported. HYPOTHESIS_THRESHOLD is 0.02, the rho-difference band named in the study plan. All values match the original run.",
"stats_md":"These functions are the original analysis code. R-squared measures how much variance in log word frequency a linear fit to piece count explains. Spearman rho measures rank correlation between piece count and log frequency. Partial rho removes the effect of character length from that rank correlation.",
"bootstrap_md":"The bootstrap draws 2,000 resamples with replacement from the word-type table. Each resample computes R-squared, Spearman rho, and partial rho for every tokenizer. The BPE-minus-unigram differences are paired on the same resample, so the intervals reflect the correlation between the two estimates. The 95% interval is the 2.5th to 97.5th percentile of the resample distribution.",
"word_table_md":"This cell replaces the corpus-building step of the original script. The original downloads WikiText-103 (about 180 MB of text), trains four tokenizers, and builds the full word table from scratch. Here the arrays come directly from the demo file. Tokenizer training and corpus download are not in the notebook. The full run's word table is kept on the run's storage volume, not in this repository.",
"selftest_md":"The self-test checks properties of the partial-rho function on constructed data. When the outcome depends only on length, partial rho is near zero. When piece count equals character length exactly, the residual is degenerate and partial rho returns NaN. When piece count carries extra signal beyond length, partial rho is positive. A fourth check confirms that Spearman rho handles heavy ties. The test writes results/selftest.json.",
"point_md":"This cell computes point estimates of R-squared, Spearman rho, and partial rho for all four tokenizers and the length-only baseline. Bin slopes group words by character length, but bins with fewer than 50 types report no slope, so the demo mostly reports none. The median-split rho and the count-of-at-least-2 robustness check (56 types) are also computed here.",
"boot_md":"The bootstrap runs 2,000 resamples and applies the verdict rule. If the 95% interval for the BPE-minus-unigram rho difference lies entirely outside the plus-or-minus 0.02 band, the difference is declared real. If it lies entirely inside, there is no difference beyond 0.02. If the interval straddles the band, the result is inconclusive.",
"viz_md":"The table shows R-squared, Spearman rho, partial rho, and 95% bootstrap intervals for each tokenizer and the length-only baseline. The left plot shows R-squared with bootstrap intervals for all five conditions. The right plot shows the BPE-minus-unigram rho difference at each vocabulary size, with a shaded band at plus-or-minus 0.02.",
"save_md":"This cell writes results/method_out.json. It holds point estimates, bin slopes, median-split rho, bootstrap intervals, the rho-difference verdicts, and the robustness check for types with count of at least 2.",
"closing":"On this 100-type demo subset, the direction of the effect matches the full run. BPE pieces explain more log-frequency variance than unigram pieces at both vocabulary sizes, with R-squared 0.204 against 0.161 at 8k and 0.162 against 0.116 at 16k. The length-only baseline sits lower at 0.033. The bootstrap intervals are wide, as expected for 100 types. The BPE-minus-unigram rho difference is inconclusive at both 8k and 16k because the intervals straddle the plus-or-minus 0.02 band. The demo runs the full pipeline but does not reproduce the paper's numbers or test the claim.\n\nThe full run used all 16,432 word types. Its rho-difference interval at 8k excluded the 0.02 band, supporting the finding that BPE segmentations carry more word-frequency information than unigram segmentations at that vocabulary size. The full run's results, word table, and audit are kept on the run's storage volume, not in this repository. The relevant files are results/method_out.json and results/word_table.csv."}
```

### [58] TOOL RESULT — Write · 2026-12-22 10:31:50 UTC

```
{"type": "update", "filePath": "/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/scratch/md.json", "content": "{\"title\":\"# Tokenizer pieces vs word frequency\\n\\nThis study asks how the choice of subword tokenizer, byte-pair encoding (BPE) or unigram, affects how much word-frequency information the segmentation carries. The notebook reruns the full analysis pipeline on a 100-type demo subset of the 16,432-type word table from the full run, so its numbers are not the paper's numbers. The whole notebook runs in about one minute.\",\n\"install_md\":\"The install cell installs Colab-pinned package versions only when running outside Colab. On Colab the packages are already present, so nothing is reinstalled.\",\n\"imports_md\":\"The imports are the same as in the original script. The figure color palette and style are shared across all notebooks of this run.\",\n\"loader_md\":\"The loader tries a GitHub raw URL first. The URL is not live until the repository is published, so the loader falls back to the local file mini_demo_data.json.\",\n\"data_md\":\"The demo file holds 100 word types chosen evenly across the frequency range of the full 16,432-type table. Each record stores the word, its held-out count, the number of pieces each of the four tokenizers produces, and the character length. Of these 100 types, 56 have a held-out count of at least 2. This is a small subset, so the statistics here are noisier than the full run's.\",\n\"config_md\":\"B sets the bootstrap resample count at 2,000, the same value as the original script. BIN_MIN_TYPES is 50, the minimum number of word types in a length bin before its slope is reported. HYPOTHESIS_THRESHOLD is 0.02, the rho-difference band named in the study plan. All values match the original run.\",\n\"stats_md\":\"These functions are the original analysis code. R-squared measures how much variance in log word frequency a linear fit to piece count explains. Spearman rho measures rank correlation between piece count and log frequency. Partial rho removes the effect of character length from that rank correlation.\",\n\"bootstrap_md\":\"The bootstrap draws 2,000 resamples with replacement from the word-type table. Each resample computes R-squared, Spearman rho, and partial rho for every tokenizer. The BPE-minus-unigram differences are paired on the same resample, so the intervals reflect the correlation between the two estimates. The 95% interval is the 2.5th to 97.5th percentile of the resample distribution.\",\n\"word_table_md\":\"This cell replaces the corpus-building step of the original script. The original downloads WikiText-103 (about 180 MB of text), trains four tokenizers, and builds the full word table from scratch. Here the arrays come directly from the demo file. Tokenizer training and corpus download are not in the notebook. The full run's word table is kept on the run's storage volume, not in this repository.\",\n\"selftest_md\":\"The self-test checks properties of the partial-rho function on constructed data. When the outcome depends only on length, partial rho is near zero. When piece count equals character length exactly, the residual is degenerate and partial rho returns NaN. When piece count carries extra signal beyond length, partial rho is positive. A fourth check confirms that Spearman rho handles heavy ties. The test writes results/selftest.json.\",\n\"point_md\":\"This cell computes point estimates of R-squared, Spearman rho, and partial rho for all four tokenizers and the length-only baseline. Bin slopes group words by character length, but bins with fewer than 50 types report no slope, so the demo mostly reports none. The median-split rho and the count-of-at-least-2 robustness check (56 types) are also computed here.\",\n\"boot_md\":\"The bootstrap runs 2,000 resamples and applies the verdict rule. If the 95% interval for the BPE-minus-unigram rho difference lies entirely outside the plus-or-minus 0.02 band, the difference is declared real. If it lies entirely inside, there is no difference beyond 0.02. If the interval straddles the band, the result is inconclusive.\",\n\"viz_md\":\"The table shows R-squared, Spearman rho, partial rho, and 95% bootstrap intervals for each tokenizer and the length-only baseline. The left plot shows R-squared with bootstrap intervals for all five conditions. The right plot shows the BPE-minus-unigram rho difference at each vocabulary size, with a shaded band at plus-or-minus 0.02.\",\n\"save_md\":\"This cell writes results/method_out.json. It holds point estimates, bin slopes, median-split rho, bootstrap intervals, the rho-difference verdicts, and the robustness check for types with count of at least 2.\",\n\"closing\":\"On this 100-type demo subset, the direction of the effect matches the full run. BPE pieces explain more log-frequency variance than unigram pieces at both vocabulary sizes, with R-squared 0.204 against 0.161 at 8k and 0.162 against 0.116 at 16k. The length-only baseline sits lower at 0.033. The bootstrap intervals are wide, as expected for 100 types. The BPE-minus-unigram rho difference is inconclusive at both 8k and 16k because the intervals straddle the plus-or-minus 0.02 band. The demo runs the full pipeline but does not reproduce the paper's numbers or test the claim.\\n\\nThe full run used all 16,432 word types. Its rho-difference interval at 8k excluded the 0.02 band, supporting the finding that BPE segmentations carry more word-frequency information than unigram segmentations at that vocabulary size. The full run's results, word table, and audit are kept on the run's storage volume, not in this repository. The relevant files are results/method_out.json and results/word_table.csv.\"}\n", "structuredPatch": [{"oldStart": 1, "oldLines": 1, "newStart": 1, "newLines": 15, "lines": ["-{\"title\": \"TEMP placeholder title\\n\", \"install_md\": \"TEMP placeholder install_md\\n\", \"imports_md\": \"TEMP placeholder imports_md\\n\", \"loader_md\": \"TEMP placeholder loader_md\\n\", \"data_md\": \"TEMP placeholder data_md\\n\", \"config_md\": \"TEMP placeholder config_md\\n\", \"stats_md\": \"TEMP placeholder stats_md\\n\", \"bootstrap_md\": \"TEMP placeholder bootstrap_md\\n\", \"word_table_md\": \"TEMP placeholder word_table_md\\n\", \"selftest_md\": \"TEMP placeholder selftest_md\\n\", \"point_md\": \"TEMP placeholder point_md\\n\", \"boot_md\": \"TEMP placeholder boot_md\\n\", \"viz_md\": \"TEMP placeholder viz_md\\n\", \"save_md\": \"TEMP placeholder save_md\\n\", \"closing\": \"TEMP placeholder closing\\n\"}", "\\ No newline at end of file", "+{\"title\":\"# Tokenizer pieces vs word frequency\\n\\nThis study asks how the choice of subword tokenizer, byte-pair encoding (BPE) or unigram, affects how much word-frequency information the segmentation carries. The notebook reruns the full analysis pipeline on a 100-type demo subset of the 16,432-type word table from the full run, so its numbers are not the paper's numbers. The whole notebook runs in about one minute.\",", "+\"install_md\":\"The install cell installs Colab-pinned package versions only when running outside Colab. On Colab the packages are already present, so nothing is reinstalled.\",", "+\"imports_md\":\"The imports are the same as in the original script. The figure color palette and style are shared across all notebooks of this run.\",", "+\"loader_md\":\"The loader tries a GitHub raw URL first. The URL is not live until the repository is published, so the loader falls back to the local file mini_demo_data.json.\",", "+\"data_md\":\"The demo file holds 100 word types chosen evenly across the frequency range of the full 16,432-type table. Each record stores the word, its held-out count, the number of pieces each of the four tokenizers produces, and the character length. Of these 100 types, 56 have a held-out count of at least 2. This is a small subset, so the statistics here are noisier than the full run's.\",", "+\"config_md\":\"B sets the bootstrap resample count at 2,000, the same value as the original script. BIN_MIN_TYPES is 50, the minimum number of word types in a length bin before its slope is reported. HYPOTHESIS_THRESHOLD is 0.02, the rho-difference band named in the study plan. All values match the original run.\",", "+\"stats_md\":\"These functions are the original analysis code. R-squared measures how much variance in log word frequency a linear fit to piece count explains. Spearman rho measures rank correlation between piece count and log frequency. Partial rho removes the effect of character length from that rank correlation.\",", "+\"bootstrap_md\":\"The bootstrap draws 2,000 resamples with replacement from the word-type table. Each resample computes R-squared, Spearman rho, and partial rho for every tokenizer. The BPE-minus-unigram differences are paired on the same resample, so the intervals reflect the correlation between the two estimates. The 95% interval is the 2.5th to 97.5th percentile of the resample distribution.\",", "+\"word_table_md\":\"This cell replaces the corpus-building step of the original script. The original downloads WikiText-103 (about 180 MB of text), trains four tokenizers, and builds the full word table from scratch. Here the arrays come directly from the demo file. Tokenizer training and corpus download are not in the notebook. The full run's word table is kept on the run's storage volume, not in this repository.\",", "+\"selftest_md\":\"The self-test checks properties of the partial-rho function on constructed data. When the outcome depends only on length, partial rho is near zero. When piece count equals character length exactly, the residual is degenerate and partial rho returns NaN. When piece count carries extra signal beyond length, partial rho is positive. A fourth check confirms that Spearman rho handles heavy ties. The test writes results/selftest.json.\",", "+\"point_md\":\"This cell computes point estimates of R-squared, Spearman rho, and partial rho for all four tokenizers and the length-only baseline. Bin slopes group words by character length, but bins with fewer than 50 types report no slope, so the demo mostly reports none. The median-split rho and the count-of-at-least-2 robustness check (56 types) are also computed here.\",", "+\"boot_md\":\"The bootstrap runs 2,000 resamples and applies the verdict rule. If the 95% interval for the BPE-minus-unigram rho difference lies entirely outside the plus-or-minus 0.02 band, the difference is declared real. If it lies entirely inside, there is no difference beyond 0.02. If the interval straddles the band, the result is inconclusive.\",", "+\"viz_md\":\"The table shows R-squared, Spearman rho, partial rho, and 95% bootstrap intervals for each tokenizer and the length-only baseline. The left plot shows R-squared with bootstrap intervals for all five conditions. The right plot shows the BPE-minus-unigram rho difference at each vocabulary size, with a shaded band at plus-or-minus 0.02.\",", "+\"save_md\":\"This cell writes results/method_out.json. It holds point estimates, bin slopes, median-split rho, bootstrap intervals, the rho-difference verdicts, and the robustness check for types with count of at least 2.\",", "+\"closing\":\"On this 100-type demo subset, the direction of the effect matches the full run. BPE pieces explain more log-frequency variance than unigram pieces at both vocabulary sizes, with R-squared 0.204 against 0.161 at 8k and 0.162 against 0.116 at 16k. The length-only baseline sits lower at 0.033. The bootstrap intervals are wide, as expected for 100 types. The BPE-minus-unigram rho difference is inconclusive at both 8k and 16k because the intervals straddle the plus-or-minus 0.02 band. The demo runs the full pipeline but does not reproduce the paper's numbers or test the claim.\\n\\nThe full run used all 16,432 word types. Its rho-difference interval at 8k excluded the 0.02 band, supporting the finding that BPE segmentations carry more word-frequency information than unigram segmentations at that vocabulary size. The full run's results, word table, and audit are kept on the run's storage volume, not in this repository. The relevant files are results/method_out.json and results/word_table.csv.\"}"]}], "originalFile": "{\"title\": \"TEMP placeholder title\\n\", \"install_md\": \"TEMP placeholder install_md\\n\", \"imports_md\": \"TEMP placeholder imports_md\\n\", \"loader_md\": \"TEMP placeholder loader_md\\n\", \"data_md\": \"TEMP placeholder data_md\\n\", \"config_md\": \"TEMP placeholder config_md\\n\", \"stats_md\": \"TEMP placeholder stats_md\\n\", \"bootstrap_md\": \"TEMP placeholder bootstrap_md\\n\", \"word_table_md\": \"TEMP placeholder word_table_md\\n\", \"selftest_md\": \"TEMP placeholder selftest_md\\n\", \"point_md\": \"TEMP placeholder point_md\\n\", \"boot_md\": \"TEMP placeholder boot_md\\n\", \"viz_md\": \"TEMP placeholder viz_md\\n\", \"save_md\": \"TEMP placeholder save_md\\n\", \"closing\": \"TEMP placeholder closing\\n\"}", "userModified": false}
```

### [59] ASSISTANT · 2026-12-22 10:31:56 UTC

```
Next I'll write the README from the writer's text, and the manifest. The workspace has no heavy files (the notebook's output is a few kilobytes), so the manifest will have no entries.
```

### [60] TOOL CALL — Write · 2026-12-22 10:31:56 UTC

```
File: /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/README.md

# Tokenizer pieces vs word frequency

## What this is

This repository holds a demo notebook for the study "Tokenizer pieces vs word frequency." The study asks whether byte-pair encoding (BPE) produces subword segmentations that carry more word-frequency information than unigram segmentations, at vocabulary sizes 8,000 and 16,000, on English WikiText-103 text.

## What the notebook does

The notebook does not retrain tokenizers and does not download the WikiText-103 corpus. It loads a 100-type demo subset of the full 16,432-type word table and reruns the analysis pipeline end to end. Statistics include R-squared, Spearman rho, partial rho controlling for word length, and 2,000-resample bootstrap 95% intervals. The notebook's numbers are not the paper's numbers. 100 types give much wider intervals, and the rho-difference verdict is inconclusive at both vocabulary sizes.

## Layout

- `code_demo.ipynb` -- the demo notebook
- `mini_demo_data.json` -- 100 word types with held-out counts and piece counts
- `results/` -- created on run: `method_out.json`, `word_table.csv`, `selftest.json`
- No scratch files are included
- `.aii/` -- manifest

## How to run

Open `code_demo.ipynb` in Colab or run it locally with Jupyter after the install cell. No input data is needed beyond `mini_demo_data.json`, which the loader fetches from GitHub or reads locally.

## Full run

The full statistics, word table, and audit are kept on the run's storage volume and are not in this repository. The relevant output files are `results/method_out.json` and `results/word_table.csv`.

## Restoring removed files

No files were removed from this folder, so no restore step is needed.
```

### [61] TOOL RESULT — Write · 2026-12-22 10:31:56 UTC

```
{"type": "create", "filePath": "/work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/README.md", "content": "# Tokenizer pieces vs word frequency\n\n## What this is\n\nThis repository holds a demo notebook for the study \"Tokenizer pieces vs word frequency.\" The study asks whether byte-pair encoding (BPE) produces subword segmentations that carry more word-frequency information than unigram segmentations, at vocabulary sizes 8,000 and 16,000, on English WikiText-103 text.\n\n## What the notebook does\n\nThe notebook does not retrain tokenizers and does not download the WikiText-103 corpus. It loads a 100-type demo subset of the full 16,432-type word table and reruns the analysis pipeline end to end. Statistics include R-squared, Spearman rho, partial rho controlling for word length, and 2,000-resample bootstrap 95% intervals. The notebook's numbers are not the paper's numbers. 100 types give much wider intervals, and the rho-difference verdict is inconclusive at both vocabulary sizes.\n\n## Layout\n\n- `code_demo.ipynb` -- the demo notebook\n- `mini_demo_data.json` -- 100 word types with held-out counts and piece counts\n- `results/` -- created on run: `method_out.json`, `word_table.csv`, `selftest.json`\n- No scratch files are included\n- `.aii/` -- manifest\n\n## How to run\n\nOpen `code_demo.ipynb` in Colab or run it locally with Jupyter after the install cell. No input data is needed beyond `mini_demo_data.json`, which the loader fetches from GitHub or reads locally.\n\n## Full run\n\nThe full statistics, word table, and audit are kept on the run's storage volume and are not in this repository. The relevant output files are `results/method_out.json` and `results/word_table.csv`.\n\n## Restoring removed files\n\nNo files were removed from this folder, so no restore step is needed.\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [62] TOOL CALL — Bash · 2026-12-22 10:31:56 UTC

```
Rebuild notebook with final text and re-run clean test:
python3 -I -c "
import json
ids=['title','install_md','imports_md','loader_md','data_md','config_md','stats_md','bootstrap_md','word_table_md','selftest_md','point_md','boot_md','viz_md','save_md','closing']
md=json.load(open('scratch/md.json'))
assert all(i in md for i in ids), [i for i in ids if i not in md]
print('md ok')
" && python3 -I scratch/build_nb.py && E=/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_oRcl-JToH50F-8890bf72aebf && UV_VENV_CLEAR=1 UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv venv -q --seed --python 3.12 $E && UV_CACHE_DIR=/work/work/run_FILo7TdY4m0F/.shared_cache/uv uv pip install -q --python $E/bin/python jupyter ipykernel && time (timeout 620 $E/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 code_demo.ipynb --output code_demo.ipynb 2>&1 | grep -iE 'error|Writing|Traceback' | head -5); python3 -I -c "
import json
nb=json.load(open('code_demo.ipynb'))
print('error cells:',[i for i,c in enumerate(nb['cells']) if c['cell_type']=='code' for o in c.get('outputs',[]) if o.get('output_type')=='error'])
print('GITHUB_DATA_URL' in ''.join(''.join(c['source']) for c in nb['cells']))
"
```

### [63] TOOL RESULT — Bash · 2026-12-22 10:32:50 UTC

```
{"stdout": "md ok\nwrote /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_gen_demo_art/notebook_workspaces/iter_1/art_oRcl-JToH50F/code_demo.ipynb 28 cells\n/work/work/run_FILo7TdY4m0F/.shared_cache/nb_test_envs/art_oRcl-JToH50F-8890bf72aebf/lib/python3.12/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.\n[NbConvertApp] Writing 102390 bytes to code_demo.ipynb\n\nreal\t0m51.176s\nuser\t0m43.615s\nsys\t0m2.831s\nerror cells: []\nTrue", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [64] ASSISTANT · 2026-12-22 10:32:54 UTC

```
The clean-venv test passes with no error cells. Last steps: verify the exact GitHub URL string in the notebook, write the manifest, remove the builder scratch folder, and write the required output JSON.
```

### [65] TOOL CALL — Bash · 2026-12-22 10:32:54 UTC

```
Verify URL, write manifest, clean scratch, write output JSON:
grep -c 'GITHUB_DATA_URL = "https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json"' code_demo.ipynb && grep -c "open('mini_demo_data.json')" code_demo.ipynb; printf 'entries: []\n' > .aii/manifest.yaml && rm -rf scratch && python3 -I -c "
import json
json.dump({'out_expected_files': {'notebook': 'code_demo.ipynb', 'mini_data_file': 'mini_demo_data.json'}}, open('.terminal_claude_agent_struct_out.json','w'), indent=2)
" && ls -la . results .aii && cat .terminal_claude_agent_struct_out.json
```

### [66] TOOL RESULT — Bash · 2026-12-22 10:32:54 UTC

```
{"stdout": "0\n.:\ntotal 652\ndrwx------ 4 s28026 s28026   4096 Dec 22 10:32 .\ndrwx------ 3 s28026 s28026   4096 Dec 22 10:24 ..\ndrwxrwx--- 2 s28026 s28026   4096 Dec 22 10:32 .aii\n-rw-r----- 1 root   s28026 496419 Dec 22 10:32 .repl_agent.ptylog\n-rw------- 1 s28026 s28026    112 Dec 22 10:32 .terminal_claude_agent_struct_out.json\n-rw------- 1 s28026 s28026   1677 Dec 22 10:31 README.md\n-rw------- 1 s28026 s28026 102390 Dec 22 10:32 code_demo.ipynb\n-rw------- 1 s28026 s28026  33414 Dec 22 10:25 mini_demo_data.json\ndrwx------ 2 s28026 s28026   4096 Dec 22 10:26 results\n\n.aii:\ntotal 12\ndrwxrwx--- 2 s28026 s28026 4096 Dec 22 10:32 .\ndrwx------ 4 s28026 s28026 4096 Dec 22 10:32 ..\n-rw------- 1 s28026 s28026   12 Dec 22 10:32 manifest.yaml\n\nresults:\ntotal 36\ndrwx------ 2 s28026 s28026  4096 Dec 22 10:26 .\ndrwx------ 4 s28026 s28026  4096 Dec 22 10:32 ..\n-rw------- 1 s28026 s28026 12551 Dec 22 10:32 method_out.json\n-rw------- 1 s28026 s28026   269 Dec 22 10:32 selftest.json\n-rw------- 1 s28026 s28026  4513 Dec 22 10:32 word_table.csv\n{\n  \"out_expected_files\": {\n    \"notebook\": \"code_demo.ipynb\",\n    \"mini_data_file\": \"mini_demo_data.json\"\n  }\n}", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [67] ASSISTANT · 2026-12-22 10:32:56 UTC

```
The URL grep returned 0, but the notebook stores its source as JSON-escaped strings, so a raw grep can't match quoted text. I'll check the URL on the parsed cell source instead.
```

### [68] TOOL CALL — Bash · 2026-12-22 10:32:56 UTC

```
Verify exact data URL in parsed notebook:
python3 -I -c "
import json
nb=json.load(open('code_demo.ipynb'))
src=''.join(''.join(c['source']) for c in nb['cells'])
want='GITHUB_DATA_URL = \"https://raw.githubusercontent.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/main/round-1/experiment-2/demo/mini_demo_data.json\"'
print('exact URL line present:', want in src)
print('cells:', len(nb['cells']))
"
```

### [69] TOOL RESULT — Bash · 2026-12-22 10:32:56 UTC

```
{"stdout": "exact URL line present: True\ncells: 28", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [70] ASSISTANT · 2026-12-22 10:32:58 UTC

```
I made a demo notebook and a 100-type data file, and the notebook runs cleanly in a fresh Colab-style venv in about 51 seconds at the original settings. It does not rerun the tokenizer training or the corpus download, so it reproduces the statistics on a subset rather than the full study.

**What I did, and the main deviation:** The original script trains eight tokenizers on a 180 MB corpus and then bootstraps. That cannot fit in the 10-minute budget. Instead, `mini_demo_data.json` holds 100 word types, spread evenly across the frequency range of the full 16,432-type table, with the piece counts the full run already produced. The notebook recomputes every statistic with the original functions, using the full 2,000-resample bootstrap. The corpus step is documented in a markdown cell rather than run.

**Results on the demo (2,000 resamples, 100 types):**
- R² for BPE at 8k is 0.204, against 0.161 for unigram. The length-only baseline is 0.033.
- The BPE-minus-unigram rho difference is inconclusive at both 8k and 16k, because the intervals straddle the ±0.02 band.
- These numbers are not the paper's. The full run reported R² 0.250 vs 0.133 at 8k, with a rho-difference interval that excluded the band.

**Choices I made:**
- The GitHub URL returns 404 until the repository is pushed, so the loader uses the local fallback file. That is expected.
- The install cell installs nothing on Colab. Outside Colab it installs Colab's pinned versions of numpy, pandas, scipy, matplotlib, tokenizers and datasets.
- The `results/` folder holds a few kilobytes of notebook output (`method_out.json`, `word_table.csv`, `selftest.json`).
- The manifest has no heavy entries, since nothing large was left in the workspace. The full run's outputs stay on the run's volume, not in the published repo.

**Files in the workspace:**
- `code_demo.ipynb`
- `mini_demo_data.json`
- `README.md`
- `.aii/manifest.yaml`
- `results/` (notebook output)
- `.terminal_claude_agent_struct_out.json`

All reader-facing text (markdown cells and README) was written by the writer subagent, as the run's rules require.
```
