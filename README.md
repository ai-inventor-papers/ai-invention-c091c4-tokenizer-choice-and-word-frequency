# Subword tokenizer choice changes character n-gram frequency prediction

<div align="center">

<a href="https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency@main/workflow.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="workflow-dark.svg">
  <img alt="Artifact workflow — how every artifact in this repo was built" src="workflow.svg">
</picture>
</a>

<sub>🖱️ <b><a href="https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency@main/workflow.svg">Open the interactive diagram</a></b> — every card links to its artifact folder.</sub>

</div>

> **TL;DR** — At 16,000 pieces the unigram tokenizer yields a higher Spearman correlation than BPE by d = 0.022, confirmed in seven runs across three experiments. At 8,000 pieces the difference is 0.009, below the pre-registered 0.02 threshold. Partial control for piece count and word length shrinks the 16k gap to 0.019, below the threshold but still significant, and per-symbol normalization does not confirm the effect. The official test split reverses sign in two experiments, unexplained. The pre-registered verdict is a piece-count or symbol-count artifact.

<details>
<summary>Full hypothesis</summary>

At matched vocabulary size 16,000, a character 5-gram with interpolated Kneser-Ney smoothing, trained on a unigram-segmented stream, gives a higher Spearman correlation with log word-type frequency than the same model trained on a BPE-segmented stream, by at least 0.02 (current estimate: unigram ahead by 0.028). The gap must (a) survive partial correlation control for piece count and word length, using both the total score and a length-normalized per-symbol score, and (b) replicate on a second language-model sample and a second frequency tail. At 8,000 the gap is predicted to stay below 0.02 (current estimate: 0.014). Falsified if the 16,000 gap falls below 0.02 on the second draw, or if it disappears once piece count is controlled. The earlier claim that the gap concentrates in below-median-frequency words was tested and not supported, and is dropped. The mechanism that BPE piece counts track frequency is not supported on the same word types and remains untested as a cause.

</details>

[![Read the presentation](https://img.shields.io/badge/Read-Presentation-8A2BE2?style=for-the-badge)](https://ai-inventor-papers.github.io/ai-invention-c091c4-tokenizer-choice-and-word-frequency/) [![Explore the interactive demo](https://img.shields.io/badge/Explore-Interactive_Demo-D9480F?style=for-the-badge)](https://ai-inventor-papers.github.io/ai-invention-c091c4-tokenizer-choice-and-word-frequency/interactive.html)

[![Download PDF](https://img.shields.io/badge/Download-PDF-red)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency@main/paper.pdf) [![Read the full report](https://img.shields.io/badge/Read-Full_Report-blue)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency@main/report.pdf) [![Read the executive summary](https://img.shields.io/badge/Read-Executive_Summary-blue)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency@main/exec_summary.pdf) [![Read the internal report](https://img.shields.io/badge/Read-Internal_Report-green)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency@main/round-2/report.pdf) [![LaTeX Source](https://img.shields.io/badge/LaTeX-Source-orange)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/paper_latex)

**Round reports:** [Round 1](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency@main/round-1/report.pdf) · [Round 2](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency@main/round-2/report.pdf)

This repository contains all **6 artifacts** produced across **2 rounds** of an autonomous AI research run — round by round, exactly in the order they were invented.

## Round 1

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Tokenizer choice and word frequency from characters](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/blob/main/round-1/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1/src) | — |
| **[BPE and unigram tokenizers vs word frequency](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/blob/main/round-1/experiment-2/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2/src) | — |
| **[Tokenizer choice and word frequency prediction](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-1/research-1)** | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-1/research-1) | [![View Research](https://img.shields.io/badge/View-Research-green)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/blob/main/round-1/research-1/demo/research_demo.md) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-1/research-1/src) | — |

## Round 2

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Tokenizer choice and word frequency prediction in a characte…](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-3)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-3) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/blob/main/round-2/experiment-3/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-3/src) | — |
| **[Tokenizer choice and word-frequency ranking with tuned smoot…](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/blob/main/round-2/experiment-4/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4/src) | — |
| **[Tokenizer choice and word-frequency prediction](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/blob/main/round-2/experiment-5/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5/src) | — |

## Repository Structure

Artifacts are grouped by the round of invention that produced them. Each
artifact has its own folder with source code and a self-contained demo:

```
.
├── round-1/                         # One folder per round of invention
│   ├── experiment-1/
│   │   ├── README.md                # What this artifact is + dependencies
│   │   ├── src/                     # Full workspace from execution
│   │   │   ├── method.py            # Main implementation
│   │   │   ├── method_out.json      # Full output data
│   │   │   └── ...                  # All execution artifacts
│   │   └── demo/                    # Self-contained demo
│   │       └── method_code_demo.ipynb # Colab-ready notebook (code + data inlined)
│   ├── dataset-1/
│   │   ├── src/
│   │   └── demo/
│   └── evaluation-1/
│       ├── src/
│       └── demo/
├── round-2/                         # Later rounds build on earlier artifacts
├── paper.pdf                        # Research paper
├── paper_latex/                     # LaTeX source files
├── report.pdf                       # Full internal report — every experiment, table and dead end
├── report_latex/                    # LaTeX source of the report
├── exec_summary.pdf                 # Executive summary of the report, at most four pages
├── chat/                            # Every prompt, response and tool call, per module
├── workflow.svg                     # Artifact dependency diagram (this page's header)
└── README.md
```

## Running Notebooks

### Option 1: Google Colab (Recommended)

Click the "Open in Colab" badges above to run notebooks directly in your browser.
No installation required!

### Option 2: Local Jupyter

```bash
# Clone the repo
git clone https://github.com/ai-inventor-papers/ai-invention-c091c4-tokenizer-choice-and-word-frequency
cd ai-invention-c091c4-tokenizer-choice-and-word-frequency

# Install dependencies
pip install jupyter

# Run any artifact's demo notebook
jupyter notebook <artifact_folder>/demo/
```

## Source Code

The original source files are in each artifact's `src/` folder.
These files may have external dependencies - use the demo notebooks for a self-contained experience.

---
*Generated by AI Inventor Pipeline - Automated Research Generation*
