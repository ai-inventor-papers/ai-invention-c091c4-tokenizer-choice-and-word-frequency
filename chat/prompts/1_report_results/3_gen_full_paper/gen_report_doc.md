# gen_report_doc — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `gen_paper_repo_9e6d283d6882` — Subword tokenizer choice changes character n-gram frequency prediction
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_report_doc` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-22 10:47:22 UTC

```
<research_methodology>
Write like a researcher keeping a lab notebook, not a chatbot summarizing bullet points and not
an author selling a paper. The publishable paper is written later, by a different step, out of
what you record here; anything you leave out is lost to it.

- Chronological, one section per iteration, in the order they ran. The shape of the document is the shape of the run.
- Ground every claim in specific artifacts and specific numbers. "Results show improvement" is empty — stat... [truncated, 131185 chars total]
```

### [2] SKILL-INPUT — aii-paper-to-latex · 2026-12-22 10:47:59 UTC

The agent loaded the **aii-paper-to-latex** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-to-latex
description: "Assembles and compiles a LaTeX paper into paper.pdf: preamble (generic; bundled sn-jnl for Springer, BMC, Nature; else the journal's own template fetched at run time), figure floats that includegraphics pre-generated .pdf and .jpg, float-placement and width rules, and the required pdflatex, bibtex, pdflatex, pdflatex sequence. Use whenever pre-written text and figures must become a compiled PDF, and when a build misbehaves — citations printing as ??, figures drifting to the end or above the title, shrunken axis labels, undefined references. Triggers: latex, pdflatex, bibtex, natbib, sn-jnl, journal template, includegraphics, figure float, htbp, compile the paper, paper.tex, paper.pdf. NOT for: writing the text (aii-paper-writing), figure images (aii-data-fig-gen, aii-concept-fig-gen), bibliography entries (aii-semscholar-bib); NOT for reshaping a PDF — merging, splitting, forms, tables (amg-meta-computer-use); NOT for compiling a user's own .tex in Downloads or Documents; that is amg-meta-computer-use."
metadata:
  is_adrian_approved: true
  category: writing-and-figures
---

## LaTeX Paper Assembly

Assembles a research paper from paper text, pre-generated figures (vector `.pdf` for data figures, `.jpg` for concept figures) and a bibliography into a compiled PDF.

### Document Setup

Which preamble depends on the research request:

- **No target journal named**: the generic preamble below.
- **A Springer, SpringerOpen, BMC or Nature Portfolio journal named**: that journal's
  official template, see "Target journal: Springer Nature template".
- **Any other publisher's journal named** (Elsevier, IEEE, ACM, Wiley, MDPI, ...): its
  template is not bundled, so download the official one at run time:
  1. Take the class from CTAN when it is there (elsarticle, IEEEtran, acmart, llncs,
     revtex, ...): `https://mirrors.ctan.org/macros/latex/contrib/<name>.zip`, which holds
     the `.cls` (or the `.ins`/`.dtx` to build it with `latex <name>.ins`) and its `.bst`.
     Otherwise use the template download on the journal's author-guidelines page.
  2. Put the `.cls` and `.bst` at the root of the paper directory, next to `paper.tex`, and
     any `.sty` the class loads that `kpsewhich <file>.sty` does not find. Subfolders other
     than `figures/` are dropped when the paper ships.
  3. Use the class options and reference style the journal's guidelines give (e.g.
     `\documentclass[preprint,12pt]{elsarticle}` with `elsarticle-num`), plus the generic
     preamble's packages the class does not already load, and its sections.
  4. Compile with the usual sequence below.

  Only when no official template can be found, or it will not compile, use the generic
  preamble and say in the paper-writing summary that the paper is not in the journal's own
  template.

Generic preamble:

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage{graphicx, geometry, amsmath, hyperref, url, natbib, booktabs, longtable, xcolor, listings}
\geometry{margin=1in}
\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}
\renewcommand{\topfraction}{0.9}
\renewcommand{\bottomfraction}{0.8}
\renewcommand{\textfraction}{0.07}
\renewcommand{\floatpagefraction}{0.75}
```

- **One typeface.** Add no font package to this preamble: no mathptmx, times, helvet, courier,
  newtx, newpx, lmodern, palatino or fontspec. Text, maths and captions stay Computer Modern.
  The figures are one family too, the paper's figure style, chosen from its field's top papers:
  CMU Serif like the text, or DejaVu Sans where that field draws sans-serif figures. A paper
  that loaded Times, Helvetica and Courier beside its Computer Modern figures showed three
  typefaces on one page. A journal's own class sets its own fonts.
- **Float fractions.** `\floatpagefraction` is the line that matters for figures: a page of
  floats alone is made only when they fill 75% of it, where LaTeX's default (0.5) left three
  float pages of one paper 35-50% blank. The `!` in every figure's `[!htbp]` already lifts the
  top, bottom and text limits, so the other three lines act only on floats placed without `!`.

### Target journal: Springer Nature template

This skill's own directory holds Springer Nature's official template (December 2024
package) in `templates/springer-nature/`: the class `sn-jnl.cls` and one BibTeX style per
reference style in `bst/`. Its `README.md` records the source and licence.

1. Pick the reference-style option from the journal's submission guidelines ("Preparing your
   manuscript", section References), which name the style and show example references:

   | the guidelines say                        | option           |
   |-------------------------------------------|------------------|
   | Basic Springer (Nature) reference style   | sn-basic         |
   | Math and Physical Sciences, numbered      | sn-mathphys-num  |
   | Math and Physical Sciences, author-year   | sn-mathphys-ay   |
   | American Physical Society (APS)           | sn-aps           |
   | Vancouver / BMC, numbered [1]             | sn-vancouver-num |
   | Vancouver, author-year                    | sn-vancouver-ay  |
   | Nature Portfolio journal                  | sn-nature        |
   | APA or Chicago style                      | not bundled      |

   `sn-basic` cites author-year, as Springer's example references do ("Smith J, Jones M
   (1999) Title. J Abbrev 965:325-329"); add the option `Numbered` only when the journal's
   published articles cite by number. When the guidelines name no style, use `sn-basic`.
   An APA or Chicago journal takes the generic preamble.
   Known journals:

   | journal                 | option   | checked                  |
   |-------------------------|----------|--------------------------|
   | Applied Network Science | sn-basic | guidelines, 2025 article |

   Applied Network Science's guidelines give "Examples of the Basic Springer reference
   style", and its articles cite "(Newman 2010)", so no `Numbered`.
2. Copy `sn-jnl.cls` and the option's `.bst` into the paper directory, next to `paper.tex`.
   The file is `bst/<option>.bst`, except `sn-aps` uses `bst/sn-APS.bst`. Both files are
   part of the paper's sources and ship with it, so the published repo rebuilds.
3. Preamble, with the journal's option:

   ```latex
   \documentclass[pdflatex,sn-basic]{sn-jnl}
   \usepackage{graphicx, amsmath, hyperref, url, booktabs, longtable, xcolor, listings}
   ```

   The class sets the page (A4, its own text block) and loads natbib and hyperref itself,
   and runs `\bibliographystyle` for the option. So no `geometry`, `\geometry`,
   `\hypersetup` or `natbib` options, and NO `\bibliographystyle` line: a second one is a
   BibTeX error ("Illegal, another \bibstyle command", exit status 2) that BibTeX then
   ignores, so it only ever adds an error to the build.
   `sn-nature` and `sn-aps` store no author names for natbib, so `\citet` prints
   "(author?) [2]" there: write the name in the sentence and cite with `\citep`.
4. Front matter, in this order after `\begin{document}`: `\title[<short running
   title>]{<full title>}`; `\author` and `\affil` only for authors the draft names (never
   placeholders); `\abstract{...}` (a command taking the abstract, not the `abstract`
   environment); `\keywords{...}`; then `\maketitle`, which prints all of them.
5. Back matter: `\backmatter`, then the journal's Declarations with each item under
   `\bmhead{<heading>}`, then `\bibliography{references}`.

Everything else in this skill (figures, code links, tables, length, compile sequence) is the
same for both setups.

### Figure Inclusion

CRITICAL: Include ALL figures. Every figure MUST appear in the paper.

```latex
\begin{figure}[!htbp]
  \centering
  \includegraphics[width=\linewidth,height=0.45\textheight,keepaspectratio]{figures/filename.pdf}
  \caption{Descriptive caption.}
  \label{fig:label}
\end{figure}
```

Rules:
- ALWAYS `[!htbp]` — all four options, so a float can never be deferred to the end of the
  document, which `[t]` or `[h]` alone risks. Do not ask for a page TOP: `[!t]` and
  `[!tbp]` both floated a figure ABOVE the paper's own title on page 1, where `[!htbp]`
  on the same document did not. Where a figure lands is decided by where it is declared
  in the text
- Use `figure`, never `figure*`. Both document setups are ONE column, so `figure*` is exactly
  as wide as `figure` (469.76pt generic, 372pt sn-jnl) and gains nothing, while restricting
  the float to a page top
- ALWAYS constrain with `width`, `height=0.45\textheight` and `keepaspectratio`.
  The height cap keeps a single plot under half a page, so it shares its page
  with text instead of standing alone on a half-empty float page. Figures are
  drawn at the 6.5 in text width, so a 16:9 or wider figure (3.7 in tall) is
  limited by its width and prints at 100%, and a 4:3 plot at 83%. A cap that
  binds harder shrinks the TEXT with the image: at `0.4\textheight` a square
  figure printed at 50.9%, putting 11 pt axis labels on the page at 5.6 pt,
  under the 7 pt minimum. So a 1:1 or taller plot is re-plotted at 16:9 or 4:3,
  never left for LaTeX to shrink. The figure generator measures legibility at
  the figure's OWN size, so it cannot see this happen
- Every figure needs `\caption`, `\label`, and a `\ref` in the text
- Do NOT convert figures to tables or describe them without inserting the image
- Do NOT skip any figures
- Never crop or trim with LaTeX options (`trim`, `clip`, `viewport`). Blank margins are cropped in
  code, in the file itself (PIL bounding box of non-white pixels), by the step that makes the figure,
  so the PDF, the repo and the website all show the same file

### Code links and footnotes

- No code link after each claim. The code is linked ONCE in the body, by a code-availability
  statement (`... are in the paper's code repository~\href{<repo URL>}{[code]}, and
  Appendix~\ref{app:code} links each result to the folder that produced it.`), and result by
  result in the last appendix section, `\section{Code for each result}\label{app:code}`: a
  `longtable` of Section | Result | Code folder, the Section cell `\S\ref{<label>}`, the Result
  cell naming the result and its figure or table, the Code folder cell
  `\href{<URL>}{\texttt{round-2/experiment-11}}`. Every Results subsection has a `\label` and a
  row. The finish check holds the table to the draft's code links and the run's code folders
- Never a footnote carrying a code URL: one paper's 33 code footnotes, each a 150-character URL
  broken mid-word, filled the foot of 12 pages
- Every URL is copied verbatim into its `\href`
- Any other URL (a model card, a dataset, another group's repository) goes in a footnote,
  `\footnote{\url{...}}`, or in its bibliography entry, never inline in a sentence, where it runs
  into the margin. A code link, or any URL over 70 characters, in a footnote sends the paper back
- A footnote mark goes after the sentence's closing punctuation, never directly after a digit or
  another mark: "IRR 1.19)123" reads as one number

### Tables

- At most 7 columns. Split a wider table in two, or transpose it so the many items are rows; an
  11-column table of narrow wrapping cells with 3-line headers is unreadable
- A table whose cells are sentences goes in the appendix
- Never shrink a table with `\resizebox`

### Length

The body, everything before the References heading, is at most 12 pages and about 7,000 words,
figures and tables included. Per-round detail, secondary analyses, full per-condition results and
text tables go in an appendix: `\clearpage` and `\appendix` after `\bibliography{references}`,
so the appendix starts on its own page, then `\section` headings, which is not counted. Measure the compiled PDF, not the source: `pdfinfo paper.pdf` for
the pages and `pdftotext paper.pdf - | wc -w` for the words. That count includes the text inside
vector figures (axis labels, ticks, legends) and tables, so the prose alone runs somewhat under
7,000.

### Compilation Process

Run each command separately (do NOT chain with `&&` — pdflatex often exits non-zero on warnings, which would skip bibtex and leave citations as `??`):

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

On a Mac whose shell did not run `path_helper`, `pdflatex: command not found` means MacTeX is
off PATH, not missing: `export PATH="$PATH:/Library/TeX/texbin"` first.

All four commands are required. Skipping bibtex causes `??` in all citations.
Fix any errors between runs. Verify `./paper.pdf` was created.

After ANY change to `references.bib`, delete `paper.bbl` and `paper.aux` first and rerun all four:
a stale `.bbl` keeps printing the old entries. Then read the PRINTED reference list in the PDF, not
the `.bib`: no journal article printed as "In <Journal>, volume ...", no `??`, every name, year and
venue as its Crossref record has it.

### Output Files

- `./paper.tex` — LaTeX source
- `./references.bib` — bibliography file
- `./sn-jnl.cls` and `./<option>.bst` — only with a Springer Nature target journal; they ship
  with the paper's sources
- `./paper.pdf` — compiled PDF
- `./figures/` — all figure images (pre-generated, copied into workspace). Data
  figures are `.pdf` (vector — LaTeX renders their text at page resolution, which
  is what keeps axis labels sharp in print); concept figures are `.jpg`. Use each
  file's OWN extension in `\includegraphics`; there is no conversion step.
````

### [3] SYSTEM-USER prompt · 2026-12-22 10:49:21 UTC

```
You are writing reader-facing prose for an internal research report of an AI-run study. Work directory (write files only here): /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_assemble_paper/report_workspace/build/

Never write absolute server paths, run/artifact ids, commit SHAs or clock times into any text. Name artifacts only as: gen_art_experiment_1, gen_art_experiment_2, gen_art_research_1 (iteration 1); gen_art_experiment_3, gen_art_experiment_4, gen_art_experiment_5 (iteration 2). Copy numbers exactly as given below (never round). Use plain sentences, no hype, no "confirmed" or "replicated" language beyond what the grade below allows.

THE FACTS.
Study question: does the choice between BPE and unigram subword tokenization change how well a character 5-gram (interpolated Kneser-Ney) predicts held-out English word frequency (WikiText-103)? Statistic d = rho(BPE) minus rho(unigram), Spearman rho per word type against log held-out count; negative d means unigram correlates better. Threshold 0.02 (pre-registered).
Iteration 1 (reviewer score 5, hypothesis move "deepen", evidence grade "lead"): experiments gen_art_experiment_1 (order-5 total d at 8k -0.0139, at 16k -0.0281; repeats SD 0.0010 and 0.0004; permuted-label placebo near zero; rare-word concentration test passed only as worded, its sign came from the above-median stratum, substantive prediction not supported) and gen_art_experiment_2 (segmentation-only: piece-count R squared 0.250 BPE vs 0.133 unigram at 8k, 0.181 vs 0.088 at 16k; length-only 0.042). Literature survey gen_art_research_1 found no published test of the comparison (moderate confidence, not systematic). Reviewer critiques: d is mechanically tied to piece count (total log-probability correlates about -0.78 with BPE piece count at 8k); mechanism verdict overstated since on experiment 1's own population unigram piece counts track frequency slightly better (Spearman -0.381 vs -0.356 at 8k, -0.441 vs -0.420 at 16k); a Table 11 sentence was false at 16k; the concentration test was relabelled after results were seen.
Iteration 2 (reviewer score 4, move "declare", evidence grade "lead", confidence decreased, coverage partial): question put as "does the 16k tokenizer gap survive controls?". Experiments: gen_art_experiment_3 (16k order-5 total d -0.0271 on primary draw; partial control for piece count and word length -0.0188; per-symbol d +0.0052 at 16k, +0.0211 at 8k; the other two LM/tail configurations at 16k gave -0.0275 and -0.0255; 8k total values -0.0120, -0.0127, -0.0115; placebo intervals contain zero); gen_art_experiment_4 (validation-only discount grid to 0.995; 16k order-5 d -0.0226, 8k -0.0073; test split +0.0223 at 16k; calibration against experiment 1 FAILED at tolerance 0.002, absolute differences 0.0066 at 8k and 0.0056 at 16k); gen_art_experiment_5 (three disjoint article draws: 16k order-5 total d -0.0214, -0.0225, -0.0226, mean -0.0222, all 95% intervals exclude zero; 8k -0.0091, -0.0084, -0.0083; partial 16k mean -0.0197; per-symbol 8k mean +0.0184, 16k mean +0.0028). Reviewer critiques: partial control reduces the 16k gap by about 31% (exp 3) and 11% (exp 5), leaving it at or just below 0.02 on average; per-symbol normalization reverses the sign; calibration failed; the factor-by-factor mechanism test was NOT run; the 1 MB and 5 MB pilot d values of experiment 1 are not recoverable; the word "confirmed" for the 16k total gap overstates the record.
Headline for the paper (fixed): finding "Unigram tokenization yields a higher Spearman correlation with held-out word frequency than BPE at 16,000 vocabulary pieces"; effect -0.0222 (mean of the three draws of gen_art_experiment_5, iteration 2); scope: experiments 1, 3, 4 and 5 on WikiText-103, eight runs; comparator: BPE at the same vocabulary size, same character 5-gram, same held-out split. The paper draft says outcome "passed"; the round record grades it "lead" with reviewer score 4. The summary must state the paper's headline first, then give the record's grade and flag the conflict in one sentence.
Open questions: which score (total, partial, per-symbol) answers the question and why; the factor-by-factor mechanism test; discount edge and alphabet size (4,409 symbols in experiment 3 vs 946 to 990 in experiments 4 and 5); tokenizers library versions (0.21.1, 0.21.4, 0.23.1); the test-split sign at 16k (negative in experiment 1, positive in experiments 3 and 4); the sample-size question (no run beyond the 20-million-character stream).
Dead ends: rare-word concentration prediction (not supported); piece-count mechanism on experiment 1's population; the 8k total gap reaching 0.02 (no run did).
Bookkeeping: ledger spend (excludes compute rental) iteration 1 $0.0065 cumulative, iteration 2 $0.0181 cumulative.

WRITE THESE FOUR FILES in build/:

1. exec_summary_body.md — the executive summary body, NO title line (I add it). Sections in this order, each as a markdown heading "## ...": "Headline"; "Goal" (one paragraph: what the run set out to find); "What was tried" (one or two sentences per round, both rounds, in order, naming the artifacts); "Key results" (one short lead sentence, then a pipe table with header | Result | Value | Source | Grade |, rows covering the 16k total gap per run, 8k total gap, partial 16k, per-symbol 8k and 16k, piece-count R squared, test-split 16k, with each source naming artifact and round and each grade as the record gives it); "What failed" (dead ends with reasons); "Open questions". Target 900 to 1,200 words. No figures. No page count.

2. README.md — for a GitHub-style repository of this study's report. Sections: what was done (two short paragraphs); layout (one line per file: report.tex, report.pdf, exec_summary.tex, exec_summary.pdf, figures/ with the four data figures, build/ with sources, .aii/manifest.yaml); how to rebuild (pdflatex report.tex twice, pdflatex exec_summary.tex twice; no bibliography needed); a note that the underlying artifact output files (results/ of each artifact by name) stay on the run's storage volume and are not in this repository, and that the report reproduces their numbers; and a section titled "Restoring removed files" stating that no file in this directory is marked for deletion, so there is nothing to restore.

3. report_fixes.md — rewritten replacement paragraphs for three passages of the report. For each, give the OLD first sentence exactly as I quote it, then your NEW paragraph, using the same facts, but graded as the record grades them ("lead", not "confirmed"; "replicated in eight runs" is allowed as a count of runs only). Passages:
 (a) starts "The hypothesis status is as follows. The total-score 16,000 claim is confirmed"
 (b) starts "**Hypothesis status.** The total-score 16,000 claim is replicated"
 (c) starts "The answer to the user's question: yes, at 16,000 pieces on total score"
Keep every number and every caveat from the original passages; change only the grading words.

4. extra_text.md — three short items under headings: "CAPTION_TRAJECTORY" (one-sentence caption for a table of the run's iterations: move, reviewer score, whether results executed, ledger spend cumulative excluding compute rental; say this is not the run's total cost); "INTRO_TRAJECTORY" (one or two sentences introducing that table); "INTRO_ARTIFACTS" (two sentences introducing a table that lists every artifact by name, its iteration and its type: experiment or literature survey; say the literature survey produced no numeric results, its output is a text report); "CAPTION_ARTIFACTS" (one-sentence caption).

Return a single short line listing the four file paths when done.
```

### [4] SYSTEM-USER prompt · 2026-12-22 10:53:35 UTC

```
The coordinator sent a message while you were working:
Corrections needed (work in the build/ directory). Please rewrite and re-save the files named below, then reply with the list of changes made.

1. exec_summary_body.md, "Key results" table: the numbers must be copied at the full digits given by the artifact files, never rounded. Use exactly these values: 16k total d primary draw -0.02712 (gen_art_experiment_3); 8k total d primary draw -0.01201 (exp 3); 16k partial d primary draw -0.01878 (exp 3); per-symbol d primary draw 8k +0.02112, 16k +0.00524 (exp 3); 16k total d three draws -0.02143, -0.02246, -0.02262, mean -0.022167 (exp 5); 8k total d three draws -0.00910, -0.00839, -0.00834, mean -0.008609 (exp 5); 16k partial d three-draw mean -0.019657 (exp 5); per-symbol three-draw means 8k +0.018409, 16k +0.002789 (exp 5); 16k total d iteration 1 -0.028085 (exp 1); 8k total d iteration 1 -0.013901 (exp 1); 16k total d experiment 4 -0.0226 and 8k -0.0073 (exp 4, as printed); test-split 16k +0.02227 (exp 4); calibration absolute differences 0.0066 (8k) and 0.0056 (16k); piece-count R squared 0.250, 0.133, 0.181, 0.088 and length-only 0.042 (exp 2). Keep the rest of the table's rows and sources.
2. exec_summary_body.md, "What was tried" and "Headline": the Headline sentence's "-0.0222" is correct as the paper's stated effect; keep it. In "Key results" prose, the three-draw mean sentence must read mean -0.022167.
3. exec_summary_body.md, "What failed", third paragraph: the 8,000-piece range is -0.0073 to -0.0139 (not -0.0083). Correct it.
4. exec_summary_body.md, "Open questions", sixth item: the 1 MB and 5 MB PILOT values are in gen_art_experiment_5 (its pilot output), not gen_art_experiment_1. Those values are: 8k, 1 MB -0.000408, 5 MB -0.011034; 16k, 1 MB +0.007515 (unmatched: the unigram tokenizer built only 10,993 pieces), 5 MB -0.017620. The gen_art_experiment_1 pilots recorded time and memory only; their d values are not recoverable. Rewrite the sixth item to say this.
5. extra_text.md: remove the placeholder names "Table X" and "Table Y" from the two INTRO items; say "The table below" instead. Keep the rest.
6. Give me, as a reply (not a file), one replacement sentence for this report sentence: "The sample-size question is open: the gap grew from the 1 MB to the 5 MB pilot, the full stream is four times the 5 MB pilot, and no run has tested a stream beyond 20 million characters." It must state that the pilot values are gen_art_experiment_5's (8k gap -0.000408 at 1 MB and -0.011034 at 5 MB; 16k +0.007515 unmatched at 1 MB and -0.017620 at 5 MB), keep the open question, and avoid the phrase "the gap grew" unless the numbers say so.
Do not change any other wording.

Address this before completing your current task.
```

### [5] SYSTEM-USER prompt · 2026-12-22 10:56:40 UTC

```
PIPELINE-INTERNALS CHECK FAILED: 1 leak(s) in report.tex.

A commit SHA, a full timestamp or a run/artifact id means nothing to a reader who was not on this run; it is bookkeeping that leaked into prose meant for someone else:
- Raw commit SHA(s) in the prose (3): 05abdaef, b08601e, f0231fb0. A SHA identifies nothing to a reader; remove it, or if the point is reproducibility, cite the repo's published release TAG in a single line instead.

For each one:
1. A commit SHA — remove it, or if the point is reproducibility, keep a single line citing the repo's published release TAG instead (never a SHA)
2. A full ISO timestamp — replace it with a plain date, a duration, or drop it
3. A run/artifact/task id — name the artifact, iteration or checkpoint the way a reader would refer to it, not by its internal id

Change nothing else: numbers, claims, citations and figures stay as they are. Then recompile the PDF.
```
