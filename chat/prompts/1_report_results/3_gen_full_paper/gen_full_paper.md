# gen_full_paper — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `gen_paper_repo_9e6d283d6882` — Subword tokenizer choice changes character n-gram frequency prediction
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_full_paper` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-22 11:00:59 UTC

```
<research_methodology>
Write like an experienced academic. Reviewers judge both the science and the writing.

- Claims must be proportional to evidence. Choose verbs carefully — "demonstrate," "observe," and "hypothesize" mean different things.
- Every result needs: what was measured, on what data, the numbers, and what they mean.
- Methodology must be specific enough to reproduce. Section placement follows <paper_structure> below.
- State limitations honestly. Avoid both overclaiming and excess... [truncated, 87710 chars total]
```

### [2] SKILL-INPUT — aii-paper-to-latex · 2026-12-22 11:01:39 UTC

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

### [3] SKILL-INPUT — aii-paper-writing · 2026-12-22 11:01:39 UTC

The agent loaded the **aii-paper-writing** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-writing
description: "Writes the PROSE of an AI research paper: abstract, introduction, related work, methods, experiments, discussion and conclusion, with a page budget, the 5-paragraph intro pattern, writing-quality rules, inline [FIGURE:fig_id] markers plus a structured figures array, and a MANDATORY REVISION_CHECKLIST.md pass over every finished draft. Use whenever a paper, abstract, section, or full write-up is being drafted or rewritten for a venue such as NeurIPS, ICML, ICLR or ACL. Triggers: write a paper, paper structure, abstract, introduction, related work, methods, experiments, contributions, figure caption and placement, revision pass, academic prose. NOT for: assembling or compiling .tex (use aii-paper-to-latex), rendering the figure image files (aii-data-fig-gen, aii-concept-fig-gen), fetching BibTeX (use aii-semscholar-bib), or critiquing a finished draft's logic (use amg-paper-verification)."
metadata:
  is_adrian_approved: true
  category: writing-and-figures
---

## FIRST: the writing rules

**`references/writing-rules.md`, in this skill's own directory, MUST be read before anything
is written or revised.** Its rules are the project owner's own and they win over everything
else in this skill, the page budget and any brief: where an instruction here or in a brief
differs from one of them, the rule is followed. A draft is checked against them again in the
final revision pass.

## MANDATORY: the final revision pass

**`REVISION_CHECKLIST.md`, in this skill's own directory, MUST be read and
applied to every finished draft, always, as a separate pass after the writing
is done.** It is not optional, not conditional on how the draft looks, and not
something to fold into the writing itself.

Writing and revising are different jobs and cannot be done in one pass. The
defects that checklist targets — dense prose, a number-dumped abstract, sections
that leak into each other, a Figure 1 that shows a side result, prior work the
final vocabulary would have found, results mentioned but never plotted,
inconsistencies between abstract and tables — are all invisible while drafting,
because the author is holding the intent rather than the text. Every one of them
is obvious to the first outside reader. Reading the checklist before writing
does not substitute: the pass has to run against a finished draft.

So the order is always: write the complete draft → read `REVISION_CHECKLIST.md`
→ work its items against the full text, fixing as you go → only then emit the
output.

## Technical Papers

Guidance for the standard "technical paper" format: propose a method/system/framework, evaluate it experimentally, report results. This is the main track at most CS venues (NeurIPS, ICML, ICLR, ACL, AAAI, etc.). Does NOT cover: pure theory/formal proofs, survey papers, position papers, or dataset/benchmark papers — those have different structures.

### Paper Structure

Target 6-8 pages, and never more than a body of 12 pages and about 7,000 words: the body runs
from the abstract to the end of the Conclusion, figures and tables included. Per-round detail,
secondary analyses, full per-condition results and text tables go in an Appendix after the
references, which does not count. The pipeline measures the compiled PDF and sends a longer body
back; one run with no limit printed 26 pages and 14.2k words. The Appendix describes every task
and dataset the results rest on: what the model is given, what output counts as correct, how
correctness is scored, and one example prompt verbatim. Use plain academic language, third
person. Support claims with evidence from artifacts.

#### Rough Page Budget (8-page paper)

| Section | Pages | Notes |
|---|---|---|
| Abstract | 0.3 | 90 to 180 words (rule P1 in the rules) |
| Introduction | 1.0-1.5 | The most important section |
| Related Work | 0.5-1.0 | Beginning or end (see below) |
| Methods | 1.5-2.0 | Architecture fig on page 1 |
| Experiments | 1.5-2.0 | Setup + results + ablations |
| Discussion | 0.5-1.0 | Limitations go here |
| Conclusion | 0.3-0.5 | Do not repeat the abstract |
| References | 0.5-1.0 | Not counted in page limit |
| Appendix | any | After the references; not counted |

**Critical rule**: A clear new technical contribution must be articulated by page 3 (quarter of the paper). If the reader doesn't know what you did by then, you've lost them.

#### Section Details

**Abstract** (90 to 180 words, 4 to 9 sentences, one paragraph, rule P1 of the rules file; it sets the length, the opening, the order and the numbers): State the problem, the approach and the main result, key numbers only. Do not repeat the abstract word-for-word later in the paper.

**Introduction** — Follow this 5-paragraph structure:

1. **What is the problem?** Define the task concretely.
2. **Why is it interesting and important?** Real-world impact, scale.
3. **Why is it hard?** Why do naive approaches fail?
4. **Why hasn't it been solved before?** What's wrong with prior solutions? How does yours differ?
5. **What are the key components of your approach and results?** Include specific limitations.

End with a "Summary of Contributions" subsection — bullet list of contributions with section references. This doubles as an outline, saving space.

**Related Work** — Placement decision:
- **Beginning** (Section 2): If it can be short yet detailed, or if you need a strong defensive stance against prior work early.
- **End** (before Conclusions): If comparisons require your technical content, or if it can be summarized briefly in the Introduction. Can be titled "Discussion and Related Work."

**Methods/Approach**: Every section tells a story — the story of the results, NOT the story of how you arrived at them. Use top-down description: readers should see where the material is going and be able to skip ahead. Move gory details to the Appendix.

**Experiments**: Setup (datasets, metrics, baselines) → main results → ablations → analysis. Every claim needs quantitative evidence.

**Discussion**: Interpret results, compare to prior work, state limitations honestly. Limitations should be specific and actionable, not vague disclaimers.

**Conclusion**: Short summarizing paragraph. Do NOT repeat material from the Abstract or Introduction. Make original claims more concrete (e.g., reference quantitative results). Include future work as bullet list — if actively pursuing follow-up, say so to mark territory.

#### Writing Quality Rules

- Define all notation/terminology before use, only once. Group global definitions in Preliminaries.
- Do NOT use nonreferential "this", "that", "these", "it". Always specify the referent. BAD: "This is important because..." GOOD: "This accuracy gap is important because..."
- Do NOT use "etc." unless remaining items are completely obvious. BAD: "We measure volatility, scalability, etc." GOOD: "We measure volatility and scalability."
- Do NOT write "for various reasons" — state the actual reasons.
- "That" is defining, "which" is nondefining. "The algorithms that are easy to implement" vs "The algorithms, which are easy to implement."
- Use italics for definitions and quotes, not for emphasis. Context alone should provide emphasis.
- Write in the field's words, not your own habitual ones. When the workspace holds
  `domain_vocabulary.json`, check every draft with the aii-domain-vocabulary skill and replace or
  source each word it flags.

### Figure Format

Figures use a hybrid marker + structured array approach. ALL figures are generated by a separate pipeline step using an AI image model — your `image_gen_detailed_description` is the ONLY input that model sees. It cannot read files or access data. Do NOT generate actual image files yourself (no matplotlib, no PIL, no image generation scripts).

**In paper_text**: Place `[FIGURE:fig_id]` markers where figures should appear.

**In figures array**: Provide full specs as structured objects with these fields:
- `id` — matches the `[FIGURE:id]` marker in paper_text
- `title` — short descriptive title
- `caption` — LaTeX caption that appears below the figure in the paper: at most about 60 words, the takeaway in one sentence plus only the encodings the axes do not show; other detail goes in the text. The image carries no title of its own
- `image_gen_detailed_description` — what the renderer draws: for a data figure the axes, ALL values and colours; for a concept figure the layout, each panel's and object's place, colour and title, and the exact text, tokens and numbers it shows. Never a typeface: the renderers set the paper's one family
- `summary` — brief summary of what the figure communicates

Example in paper_text:
```
...our method achieves state-of-the-art results as shown below.

[FIGURE:fig_1]

The results in Figure 1 demonstrate...
```

Example figure spec in figures array:
```json
{"id": "fig_1", "title": "Performance Comparison", "caption": "Comparison of geometric mean query latency across optimizers on JOB benchmark. RLQOpt achieves 2.3x speedup over PostgreSQL.", "image_gen_detailed_description": "Grouped bar chart. X-axis: model names. Y-axis: accuracy (0.0-1.0). Values: ModelA=0.847, ModelB=0.762, Baseline=0.531. Error bars with std: 0.02, 0.03, 0.05.", "summary": "Compares accuracy of proposed methods vs baseline."}
```

Every marker in text MUST have a matching figure in the array, and vice versa.

#### Data Precision Requirement

`image_gen_detailed_description` MUST include exact numbers from artifact output files. Read the actual output files before writing figure specs.

- BAD: "Compare accuracy metrics across configurations"
- GOOD: "Grouped bar chart. X-axis: model names. Y-axis: accuracy (0.0-1.0). Values: K=3: 0.765, K=5: 0.729, Baseline: 0.121."

#### Figure vs Table Decision

Do NOT create figures for tabular data (rows/columns of text or numbers). Use `\begin{table}` in LaTeX instead. Figures are for actual visualizations only (charts, plots, diagrams).

A table has at most 7 columns: split a wider one, or transpose it so the many items are rows. A table whose cells are sentences goes in the Appendix.

#### Concept figures look like the field's Figure 1s and read at print size

Every concept figure (drawn, no dataset behind it) is 16:9, never wider than 2:1, in 2 to 4
lettered panels read left to right, each titled with what it shows. It looks like the Figure 1 of
a top recent paper in the field, which the draft finds and looks at first
(`.claude/skills/aii-concept-fig-gen/scripts/fig1_exemplars.py` fetches their Figure 1 pages) and names
at the end of the Figure 1 spec as "Style references: arXiv <id>, <id>.". That means the field's
own objects on one real worked example (a real prompt, the decisive tokens, a one-line code
snippet, a layer stack, a small result thumbnail), about 80 to 120 words inside the image, the
headline number among a few real numbers, labels of at most about 8 words, colours that each mean
one thing, and no slogan panels (a title over a generic icon or a lone word). Short plain notation
(pass@k, T = 0.8) is fine; a display equation stays in the text. The draft prompt's worked example
shows the scale. A paragraph, a formula or 13 element groups in one image still prints as an
unreadable strip, and four slogan titles over a thermometer and a question mark print legibly
and say nothing.

#### One colour map per paper

A method, condition or model has the same colour in every figure that shows it. Choose the
colours once and name the same one in every spec.

#### Figure Placement Strategy

Be intentional with figure ordering. Figure 1 is the method/idea overview: a concept figure explaining the proposed approach, marked at the end of the Introduction, with the headline data figure right after it as Figure 2, so readers can immediately orient themselves. Only a paper with no method or idea to draw opens with its data figure. Readers skim papers top-down; if the first figure they see is a results bar chart, they have no mental model for interpreting it.

Recommended ordering:
1. **Method/idea overview (Figure 1)** — end of the Introduction, then the headline data figure (so readers understand the approach before diving into details)
2. **Conceptual/analogy figures** — Introduction or Methods (to build intuition)
3. **Results figures** (bar charts, line plots, scatter plots) — Results section
4. **Analysis/ablation figures** — Discussion or later Results

#### Guidelines

- Plan 3-6 figures total across the paper
- Place [FIGURE:fig_id] markers INLINE where referenced in text
- Include axes, labels, ALL numeric values in figure descriptions
- Both data-driven figures (bar charts, line plots) and conceptual diagrams (architecture, flowcharts)
- Data figures: be as detailed as possible: all data values, axis labels, ranges, legend entries and colours. The renderer cannot read files
- Concept figures: detailed about layout, exact about text: where each panel and object sits, its colour, its title, and the exact text, tokens and numbers it shows, never a sentence the image would have to spell out

### Bibliography with Semantic Scholar

Build `./references.bib` using the aii-semscholar-bib skill (real BibTeX from Semantic Scholar):

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Run the `aii_semscholar_bib__fetch` script with the full list in one batch and
   `--out ./references.bib`: it writes `./references.bib` and the fetch record `./references.json`
3. Cite each paper by the key the script printed

Rules:
- Papers enter `./references.bib` ONLY through the fetch script — never write a paper's BibTeX by hand
- A source that is not a paper and has no record to fetch (a model card, a software repository, a
  dataset) may be a hand-written `@misc` entry with its URL and access date, as the
  aii-semscholar-bib skill shows
- Cite each paper's published version, and check each entry against its Crossref record as the
  aii-semscholar-bib skill describes
- If a paper still isn't found after the skill's fallback procedure, do not cite it
- Use `\bibliography{references}` and `\bibliographystyle{plainnat}`
- Do NOT use inline `thebibliography` environment

### Citation Format (for Research Artifacts)

When writing research with numbered citations:

1. Every factual claim MUST have a numbered citation: `[1]`, `[2]`, `[1, 3]`, etc.
2. Each source in the "sources" array MUST have an "index" field
3. The index MUST EXACTLY MATCH citation numbers in the text
4. NEVER cite a number without a matching source index
5. Example: "Multi-agent collaboration raises accuracy from 52% to 73% over a single agent [1]."
````

### [4] SKILL-INPUT — aii-semscholar-bib · 2026-12-22 11:01:39 UTC

The agent loaded the **aii-semscholar-bib** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-semscholar-bib
description: "Fetches real BibTeX entries in one batch from Semantic Scholar by DOI, ArXiv ID or title via aii_semscholar_bib__fetch, normalises citation keys to AuthorYYYY, injects DOIs, and merges the result into references.bib while recording each entry in references.json beside it; a paper it cannot fetch is not cited; a book, software, dataset or web page goes through its non-paper script. ALWAYS use whenever a bibliography, reference list or .bib file is being built or extended, and whenever a citation needs a verified entry instead of an invented one — never hand-write BibTeX. Triggers: bibliography, references.bib, bibtex, citation key, DOI, arXiv id, Semantic Scholar, reference list, cite these papers, natbib entries. NOT for: writing the text around the citations (use aii-paper-writing), running bibtex and compiling (use aii-paper-to-latex), judging whether cited work supports the claims (use amg-paper-verification), or open-ended literature search and PDF mining (use aii-web-tools)."
metadata:
  is_adrian_approved: true
  category: writing-and-figures
---

## Tool: `aii_semscholar_bib__fetch`

Batch-fetch BibTeX entries from Semantic Scholar (OpenAlex, then Crossref, when S2 is rate-limited or down). Pass all references in a single call — the tool handles batching internally.

### How it works

1. **DOI/ArXiv refs** → batched into POST /paper/batch calls (up to 500 per API call, auto-chunked)
2. **Title-only refs** → individual GET /paper/search/match (1s delay between)
3. **Fallback when S2 is down** → if S2 still answers 429 (its shared anonymous pool saturates for every caller) or 5xx after its bounded retries, or cannot be reached, S2 is skipped for the rest of the call, and for the next 10-15 min in every call (then one probe decides whether it is back); every ref it did not answer resolves through **OpenAlex**, then **Crossref** (both keyless; set `AII_POLITE_CONTACT` for their higher-limit polite pool). DOI/arXiv hits must agree with the ref's title or first author, so a mislinked record is dropped rather than cited; title hits need a near-exact title. The BibTeX has the same layout, keys and fields as S2's, so `references.bib` cannot tell them apart; each entry's `source` (`semantic_scholar`, `openalex` or `crossref`) says which API answered.
4. **Post-process** → entry type, venue and year from the DOI's Crossref record (a preprint DOI Crossref links to its published version is cited as that version; S2's publication type decides when Crossref has no record), family names braced (`{De Domenico}`, `{DerSimonian}`); normalise fields so the entry renders cleanly (more than 10 authors keep 5 plus "and others", printed "et al."; S2's mangled accents like `Ram'e` restored; straight quotes as LaTeX quotes; arXiv records as `journal = {arXiv preprint arXiv:<id>}`, never `volume = {abs/<id>}`); fix citation key (AuthorYYYY, accents folded); inject DOI

The ability server runs a single worker (`max_threads: 1`). Multiple concurrent tool calls are queued — each runs independently (no cross-request aggregation). Batching happens within each request.

### Input format

```json
{
  "references": [
    {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
    {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
    {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
  ]
}
```

Each reference object can have:
- `doi` — DOI string (ArXiv DOIs like `10.48550/arXiv.XXXX.XXXXX` auto-convert to ArXiv IDs)
- `arxiv` — ArXiv ID (e.g. `"2305.14325"`)
- `title` — Paper title (used for search/match when no DOI/ArXiv)
- `author` — First author last name (for cleaner citation key)
- `year` — Publication year (int, for citation key)

At least one of `doi`, `arxiv`, or `title` is required per reference.

### Output format

```json
{
  "success": true,
  "bib_text": "@inproceedings{Vaswani2017, ...}\n\n@article{Wei2022, ...}",
  "total": 3,
  "found": 3,
  "failed_count": 0,
  "entries": [{"citation_key": "Vaswani2017", "bibtex": "...", "title": "...", "doi": "...", "arxiv": "", "source": "semantic_scholar"}],
  "failed": []
}
```

Called as a tool (or through `--json`), it returns these entries and writes no file. A bibliography
is built only through the CLI's `--out`, which also writes the record.

### Workflow

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Run the CLI below with the full list in **one call** and `--out ./references.bib`
3. The script merges the fetched entries into `references.bib` (created if absent) and writes a
   record of each one to `references.json` beside it: source database, S2 paperId / DOI / arXiv id,
   title, first author, year. Later calls with `--out` append to both files and keep them in sync;
   a second paper under a key already taken gets a letter suffix (`Smith2020a`), which the output
   lists — cite the key it prints.
4. Check the failed list — for any missed papers, follow the **fallback procedure** below

`references.bib` and `references.json` are written ONLY by this script for papers. Never write or
paste a paper's BibTeX entry by hand, and never edit `references.json`: the paper step checks every
`\cite` key against `references.bib` and every entry's title and first author against its record,
and a paper entry the script did not write blocks the paper from being published.

### A source that is not a paper: `aii_semscholar_bib__non_paper`

The one exception is a source that is genuinely NOT a paper and has no record to fetch. Its
`kind` is one of `book`, `historical_work`, `software`, `dataset`, `model_card`, `web_page` or
`standard`. Record it with the non-paper script (`$SKILL_DIR` as in the CLI section below), never by typing it into `references.bib`: the
script appends its `@misc` entry and marks it in `references.json` (`"source": "non_paper"`, its
kind, URL, access date and ISBN), and the paper step's check accepts exactly that entry. A
hand-typed entry has no record and fails the check.

```bash
python3 "$SKILL_DIR/scripts/aii_semscholar_bib__non_paper.py" --out ./references.bib --sources '[
  {"kind": "model_card", "key": "Qwen2024", "author": "{Qwen}", "year": 2024,
   "title": "Model card of the {Qwen2.5} {32B} instruction-tuned code model",
   "url": "https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct",
   "note": "Hugging Face model Qwen2.5-Coder-32B-Instruct", "accessed": "2026-10-27"}
]'
```

It writes this entry (cite it by the key it prints):

```bibtex
@misc{Qwen2024,
 author = {{Qwen}},
 title = {Model card of the {Qwen2.5} {32B} instruction-tuned code model},
 howpublished = {\url{https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct}},
 note = {Hugging Face model Qwen2.5-Coder-32B-Instruct, accessed 27 October 2026},
 year = {2024}
}
```

Each source needs `kind`, `author`, `title`, `year` and the `url` it is read at (a digitised copy
for a historical work or a book); `accessed` defaults to today, and `isbn`, `publisher` and `note`
are optional. The script refuses a paper: a `doi`, `arxiv`, `journal`, `venue`, `booktitle`,
`volume` or `pages` field, or a URL on a paper host or holding a DOI
(`royalsocietypublishing.org/doi/10.1098/...` is a paper). Anything with a DOI or an arXiv id is
fetched by it with `aii_semscholar_bib__fetch`, a book included; a paper it cannot fetch is not
cited. A key the script already recorded, or one you typed in by hand, is replaced; a fetched
paper's key is refused.

### Check every fetched entry against its published record (MANDATORY)

The script's entries are raw material, not proof. Reviewers rejected papers whose journal articles
printed as "In Science, volume ...", whose years were a preprint's, and whose particles dropped.

- **Cite the published version.** When a paper has a journal or proceedings version, fetch it by
  that DOI, never by its arXiv or preprint DOI. Look it up on Crossref by title
  (`curl -s "https://api.crossref.org/works?query.bibliographic=<title>&rows=3"`).
- **Compare each entry with its Crossref record** (`curl -s https://api.crossref.org/works/<DOI>`)
  and correct it in `references.bib` to match: entry type (a journal article is `@article` with
  `journal=` and no `booktitle=`), year, authors (every name, spelled and ordered as Crossref has
  them; the script's "and others" past five may stay), venue name and volume.
- **Brace-protect** particles and capitals BibTeX would mangle: `{De Domenico}` (else it prints
  "Domenico"), `{DerSimonian}`, `From {L}ouvain to {L}eiden`.
- Those are the only edits allowed. The title's words stay as fetched, bar a stray character such
  as the footnote digit in "good ideas1", and so does the first author.
  An entry whose title or first author is wrong is re-fetched by its correct DOI, and every
  `\cite` of it moves to the key the script prints.
- After compiling, check the PRINTED reference list in the PDF (see aii-paper-to-latex), not only
  the `.bib`.

### Fallback for failed references (MANDATORY)

NEVER fabricate BibTeX. For each failed reference:
1. **WebSearch** for `"Title" author year` (try `site:arxiv.org` too)
2. **WebFetch** the paper page → extract its DOI or ArXiv ID and exact title
3. Retry the script with that DOI / ArXiv ID / exact title (same `--out`)
4. Still not found → the paper is not cited. Remove the citation (and any claim that rests only on
   it); there is no hand-written fallback for a paper (only for a non-paper source, above).

---

### CLI (how to build a bibliography)

```bash
SKILL_DIR="$(realpath "$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-semscholar-bib")" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --out ./references.bib --refs '[
  {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
  {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
  {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
]'
```

`--out, -o PATH` — merge the entries into PATH and record them in `references.json` beside it (always use it for a bibliography)
`--json, -j` — output raw JSON instead of .bib text

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then run the script with that `.venv`'s python (it falls back to the local core when the server is unreachable), `--out` included — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```

**If it fails with `No module named 'requests'`** (the shared venv is missing or Python resolved
`..` through a symlink; `realpath` above prevents the latter), skip the venv and run the same
command through uv, `--out` and `--refs` unchanged:
```bash
uv run --no-project --python 3.12 --with-requirements "$SKILL_DIR/scripts/server_requirements.txt" python "$SKILL_DIR/scripts/aii_semscholar_bib__fetch.py" --out ./references.bib --refs '[{"arxiv": "1706.03762", "author": "Vaswani", "year": 2017}]'
```
````

### [5] SYSTEM-USER prompt · 2026-12-22 11:03:36 UTC

```
[Image: original 2048x1057, displayed at 2000x1032. Multiply coordinates by 1.02 to map to original image.]
```

### [6] SYSTEM-USER prompt · 2026-12-22 11:04:20 UTC

```
You are revising the reader-facing text of a short empirical paper and returning it as LaTeX body fragments. Do NOT change any number, claim, citation key or figure/table meaning except where this brief says so. Return ONLY the text described under OUTPUT below, nothing else.

AUDIENCE AND REGISTER: an expert reader in computational linguistics. First person plural "we" only where the authors act. Sentences mean 18 to 24 words, none over 30. No em dashes, no semicolons, no colon reveals ("the result: ..."), no "delve", "underscore", "showcase", "pivotal", "moreover", "notably", "crucial", "seamless". Hedge by scope, not by modal verbs (no may, might, could, potentially). Sentence case headings. Plain verbs.

PROCESS TERMS: the text must not mention pipelines, iterations, revisions, drafts, agents, budgets or how long anything took.

REQUIRED CHANGES (apply all):
1. ABSTRACT: 90 to 180 words, 4 to 9 sentences, one paragraph. Keep at most five numbers (the headline d = 0.022 at 16,000 pieces, the 8,000-piece value 0.009, and the 0.02 threshold are allowed). No confidence intervals, p-values or secondary statistics. State the evidence grade in words beside the headline: "confirmed in eight runs across three experiments on WikiText-103". Also state that the difference falls below the threshold at 8,000 pieces, falls below it under partial control for piece count and word length, and reverses sign under per-symbol normalization. Open on the subject, not on technique: start with word frequency as a stable property of language, then the open question of how the subword segmentation changes what a character model learns about frequency.
2. INTRODUCTION must contain ONLY: the problem and why it matters; the gap, with "It therefore remains unclear how ..." tied to the prior-work sentence just before it; the idea in one or two sentences; a contributions list carrying the headline numbers (16,000 pieces d = 0.022 across three draws, 8,000 pieces 0.009 below threshold, partial and per-symbol results, and the piece-count variance R-squared 0.250 versus 0.133 at 8,000 pieces with its reversal on the second population); then one sentence pointing to \ref{fig:overview} at its end; then one roadmap sentence. Remove the literature survey and the method description from the introduction: those sentences move to Related Work and Method, where the same citations already appear. Keep the figure markers exactly as: [FIGURE:fig1] and then [FIGURE:fig2] placed after the contributions list and the pointer sentence. Refer to Figure 2 in text as Figure~\ref{fig:headline} with one sentence on what it shows (five estimates of d at 16,000 pieces, all left of the 0.02 threshold).
3. CITATIONS: use \citep{key} or \cite{key} with these keys only: Piantadosi2011 (word length and information), Pimentel2023 (surprisal and frequency), Zipf1949 (frequent words are short), Sennrich2016, Schuster2012 (WordPiece), Kudo2018 (SentencePiece), Kudo2018a (subword regularization), Bostrom2020, Zhemchuzhina2022, Merity2016 (WikiText-103), Kneser1995, Chen1999, HuggingFaceTokenizers2024 (tokenizers library). Do NOT cite Gage. The sentence "BPE was introduced as a data-compression algorithm [7]" must be rewritten without any citation to a data-compression paper; keep Sennrich2016 for the adaptation to translation. Do not write [n] numbers; use only \cite keys. Keep every claim's citation attached to the sentence it supports.
4. COUNT OF RUNS: the paper reports eight runs for the 16,000-piece total score: the five estimates in Table~\ref{tab:main16} plus three tokenizer retraining replicates. Say "eight runs across three experiments" everywhere. Remove every "four experiments".
5. TABLE AND FIGURE REFERENCES: write Table~\ref{tab:main16} (16,000-piece table), Table~\ref{tab:main8} (8,000-piece table), Table~\ref{tab:controls} (partial and per-symbol table), Table~\ref{tab:appA} (appendix full configurations), Table~\ref{tab:appB} (appendix order sensitivity), Table~\ref{tab:appC} (appendix piece-count statistics), Table~\ref{tab:appD} (appendix retraining stability). Figures: Figure~\ref{fig:overview} (overview), Figure~\ref{fig:headline} (across experiments at 16,000 pieces), Figure~\ref{fig:controls} (scoring variants), Figure~\ref{fig:mechanism} (piece-count variance). Never type a literal "Table 1", "Table A1" or "Figure 1". Each figure and table is referenced in the text before its marker, and interpreted in the text. Table markers: put [TABLE:main16] after the paragraph that first discusses Table 1 (Section 5.1), [TABLE:main8] after 5.2, [TABLE:controls] after 5.3, [TABLE:appA], [TABLE:appB], [TABLE:appC], [TABLE:appD] at the appendix paragraphs that introduce them. Figure markers in body: [FIGURE:fig1] and [FIGURE:fig2] after the introduction; [FIGURE:fig3] at the end of Section 5.3 paragraph that discusses it; [FIGURE:fig4] at the end of the Section 5.4 paragraph that discusses it. Use Figure~\ref in each of those paragraphs before the marker.
6. METHOD: keep the existing method text (preprocessing, tokenizer training, character model, evaluation) but add here the BPE versus unigram construction description that was removed from the introduction, in two or three plain sentences. Do not describe the procedure history.
7. DISCUSSION: keep the same findings. Where the draft says the 16,000-piece difference "arises from the character model's relationship with the boundary pattern", replace it with: "This study does not test which part of the character model produces the larger difference at 16,000 pieces." Where it says a further difference in extracted information "is not needed to explain the finding", write "The piece-count account accounts for most of the total-score difference, but this study does not test whether any further difference remains."
8. LIMITATIONS: keep the six numbered items as a \begin{enumerate} list with the bold lead-ins converted to \textbf{}. Item 2 must describe the discount range boundary and the failed calibration of the extended-range experiment without the word "pipeline".
9. CONCLUSION: no new numbers beyond those in the body. Keep it to one or two paragraphs.
10. Keep every number exactly as written in the draft below. Do not add numbers.

OUTPUT FORMAT (exact markers, in this order, each on its own line):
===ABSTRACT===
(abstract paragraph)
===BODY===
\section{Introduction}  ... through \section{Conclusion} ... (use \section and \subsection only, no numbering in headings)
\appendix
\section{Appendix}? NO: instead, the appendix sections are: \section{Full results across configurations}, \section{Order sensitivity}, \section{Piece-count statistics}, \section{Tokenizer retraining stability}, \section{Data and code access}. Use \label{app:...} only where it is needed. Put [TABLE:appA] etc. inside them.
Do NOT output a References section or a bibliography command. Do NOT output \begin{document}, the preamble, \maketitle, or \bibliography.

DRAFT TO REVISE (follow the REQUIRED CHANGES above):

ABSTRACT:
Word frequency is one of the most stable statistical properties of natural language. How the segmentation algorithm that splits words into subword pieces changes what a character-level model learns about frequency has not been tested directly. This study compares byte pair encoding (BPE) and unigram tokenization at vocabulary sizes 8,000 and 16,000 on WikiText-103 text, fitting interpolated Kneser-Ney character 5-grams to each segmented stream. On total score at 16,000 pieces, the unigram tokenizer yields a higher Spearman correlation with held-out frequency than BPE by d = 0.022, confirmed in eight runs across four experiments on WikiText-103. At 8,000 pieces the difference is 0.009, below the pre-registered 0.02 threshold. The difference falls below the threshold after controlling for piece count and word length, and reverses sign under per-symbol normalization. The tokenizer effect on total-score frequency prediction is confirmed at 16,000 pieces but does not hold under alternative scoring methods.

INTRODUCTION (draft):
Word frequency is among the most studied properties of natural language. Frequent words tend to be shorter than rare ones [Zipf1949], and word lengths are better predicted by average information content than by raw frequency [Piantadosi2011]. Language model surprisal correlates with word frequency, with Spearman coefficients reaching 0.4 to 0.6 [Pimentel2023]. These findings are robust across corpora. How the segmentation algorithm that precedes a character model changes the frequency information it extracts has not been measured.
Modern language models read text not as raw characters but as subword units [Sennrich2016, Schuster2012, Kudo2018]. The two main algorithms for building a subword vocabulary are byte pair encoding (BPE) [Gage, Sennrich2016] and the unigram language model [Kudo2018a]. BPE merges the most frequent adjacent symbol pair at each step, so its piece set reflects corpus bigram statistics. The unigram model starts from a large candidate set and prunes pieces by their marginal contribution to a unigram log-likelihood. Because these construction rules differ, the same word receives different segmentations, and a character model trained on the resulting sequences sees different input.
No prior work reports a direct comparison of BPE and unigram segmentation on the Spearman correlation between a character n-gram score and held-out word frequency. Bostrom and Durrett [Bostrom2020] compare BPE and unigram at 20,000 tokens but report only token-level statistics, not per-word frequency correlations. Zhemchuzhina, Filippov and Yamshchikov [Zhemchuzhina2022] show that Zipf-law token distributions arise regardless of tokenization but fit no character model. Pimentel et al. [Pimentel2023] compute a Spearman correlation between per-word surprisal and frequency but do not compare tokenizers. It therefore remains unclear how the tokenizer changes what a character-level model learns about frequency.
This study trains BPE and unigram tokenizers at vocabulary sizes 8,000 and 16,000 on WikiText-103 text [Merity2016] and fits interpolated Kneser-Ney [Kneser1995] character 5-grams to each segmented stream. The evaluation measures the Spearman rank correlation between each word type's model score and its held-out count. The comparison is replicated across three disjoint article splits and tested under partial controls for piece count, word length and per-symbol normalization.
The main contributions are:
- At 16,000 pieces, the unigram tokenizer produces a higher Spearman correlation with held-out word frequency than BPE. The mean difference of 0.022 replicates across three article draws with all intervals excluding zero. At 8,000 pieces the difference is 0.009, below the 0.02 threshold.
- The difference falls below the threshold after controlling for piece count and word length, and reverses sign under per-symbol normalization. The finding is therefore conditional on the scoring variant.
- BPE piece counts explain more variance in log word frequency than unigram piece counts on one population (R-squared 0.250 versus 0.133 at 8,000 pieces). This ordering reverses on a different population.
[FIGURE:fig1]
[FIGURE:fig2]

RELATED WORK (draft):
Subword tokenization algorithms. BPE was introduced as a data-compression algorithm [Gage] and adapted to open-vocabulary neural machine translation by Sennrich, Haddow and Birch [Sennrich2016]. The unigram language model tokenizer [Kudo2018a] builds a vocabulary by pruning a large candidate set according to its contribution to a unigram likelihood. The SentencePiece toolkit [Kudo2018] provides both algorithms in a single framework. Schuster and Nakajima [Schuster2012] describe the WordPiece method, which also builds on likelihood-based merging. This study compares BPE and unigram following Bostrom and Durrett [Bostrom2020].
BPE versus unigram. Bostrom and Durrett [Bostrom2020] compare BPE and unigram tokenization for masked language model pretraining. They find that unigram tokens align more closely with morphological boundaries and that unigram-based models match or outperform BPE on downstream tasks. Their comparison uses token-level metrics, not per-word frequency correlations under a character model. Zhemchuzhina, Filippov and Yamshchikov [Zhemchuzhina2022] demonstrate that the Zipf-law shape of the token frequency distribution is invariant to the tokenizer. This study differs from both by measuring how the tokenizer changes the correlation between a character-model score and held-out word frequency.
Word frequency and word length. The relationship between word frequency and word length is a classical finding in quantitative linguistics. Zipf [Zipf1949] observed that frequent words tend to be short. Piantadosi, Tily and Gibson [Piantadosi2011] showed that word lengths are better predicted by average information content than by frequency alone. Pimentel et al. [Pimentel2023] revisited this finding using subword language models. They computed Spearman correlations between surprisal and frequency but only under a single (unigram) tokenizer. The present study adds the comparison between tokenizers on the same metric.
Character n-gram language models. Interpolated Kneser-Ney smoothing [Kneser1995, Chen1999] is a standard technique for n-gram language models. Chen and Goodman [Chen1999] provide a thorough empirical comparison of smoothing methods and find modified Kneser-Ney to be among the best. This study uses the simpler interpolated variant with a single absolute discount, chosen on a validation split.

METHOD (draft):
The method has four stages: data preprocessing, tokenizer training, character model fitting, and evaluation. All stages are deterministic given the random seed.
Data preprocessing. The corpus is the training partition of WikiText-103 (wikitext-103-raw-v1) [Merity2016], pinned to a fixed Hugging Face Hub version. Text is normalized with NFKC (no lowercasing). A word is defined as a maximal run of letters, digits and embedded punctuation. Articles are assigned at random (by seed) to two disjoint sets: a language-model split and a held-out frequency split. The language-model split trains both tokenizers and character models. The held-out split provides word counts. No article contributes to both.
Tokenizer training. BPE and unigram tokenizers are trained on the language-model split using the Hugging Face tokenizers library [HuggingFaceTokenizers2024] with a Whitespace pre-tokenizer, at vocabulary sizes 8,000 and 16,000. Each word type from the held-out split is segmented into pieces. Pieces within a word are joined by a vertical-bar boundary marker, and words are separated by spaces. The boundary marker is the only channel through which the tokenizer choice affects the character model. A control that removes the marker produces identical strings from both tokenizers, yielding a Spearman difference of zero.
Character model fitting. An interpolated Kneser-Ney character model of order 5 is trained on each segmented language-model stream. Each model uses one absolute discount selected on the official WikiText-103 validation split. The candidate range spans 0.5 to 0.9 in the first experiment and extends to 0.10 to 0.99 in later experiments. The discount is never chosen on the held-out split. The score for each word type is the total log-probability assigned by the character model to the word's segmented form.
Evaluation. The primary metric is the Spearman rank correlation between each word type's total log-probability score and the natural log of its held-out count. The statistic d is defined as the BPE correlation minus the unigram correlation, so a negative d means unigram produces a higher correlation. Confidence intervals come from 2,000 paired bootstrap resamples over word types. A pre-registered threshold of |d| > 0.02 with an interval excluding zero defines a difference. Two control variants of the score are also tested. The first is a partial correlation controlling for piece count and word length. The second is a per-symbol score, dividing total log-probability by the number of scored symbols.

EXPERIMENTAL SETUP (draft):
Five experiments test the same question with progressively stronger controls and replication. All use WikiText-103 raw text and the same evaluation metric.
Single-draw experiment (pre-registered threshold) trains on a single article split with seed 0. The language-model split contains 1,164 articles (about 20 million characters, 3.46 million word tokens). The held-out split contains 1,740 articles (5.01 million word tokens, 129,438 word types). The discount range spans 0.5 to 0.9. This experiment also includes a re-derivation from the saved per-type table, a shuffled-label null control, three tokenizer retraining replicates, and a boundary-marker removal control.
Mechanism probe measures the Spearman correlation between piece count alone and log word frequency, without training a character model. It uses the WikiText-103 validation split (16,432 lowercase alphabetic word types of length 1 to 30) and three tokenizer training windows (seeds 0, 1, 2).
Controlled experiment (partial and per-symbol controls) adds partial correlations, per-symbol normalization, and a second language-model and held-out sample. The primary draw contains 127,271 word types after excluding types with unknown-token markers. The discount range extends to 0.98.
Replication experiment (three-draw) draws three disjoint article sets from WikiText-103 with seeds 0, 1 and 2, and runs the full pipeline on each. The discount range extends from 0.10 to 0.99.
Extended-range experiment extends the discount range to 0.995 on the same article counts as the single-draw experiment. Its cross-experiment calibration with the single-draw experiment failed the 0.002 threshold. Its numbers are reported separately and not compared directly with the other experiments.

RESULTS (draft):
5.1 Spearman difference at 16,000 pieces. Table 1 reports the Spearman difference d at vocabulary size 16,000 and order 5. [TABLE main16: Experiment | Draw(s) | Types | d (BPE minus unigram) | 95% CI; Single-draw seed 0 129,438 -0.0281 [-0.0303, -0.0259]; Controlled primary 127,271 -0.0271 [-0.0292, -0.0250]; Replication draw 0 seed 0 129,341 -0.0214; draw 1 seed 1 131,950 -0.0225; draw 2 seed 2 129,649 -0.0226.] The total-score 16,000-piece claim is confirmed: d is negative and exceeds 0.02 in magnitude in all eight runs across four experiments. The mean across the three replication draws is -0.0222. The Spearman correlations range from 0.457 to 0.485, with the unigram tokenizer higher in every case.
5.2 Spearman difference at 8,000 pieces. [TABLE main8: Single-draw seed 0 -0.0139 [-0.0162, -0.0116]; Controlled primary -0.0120 [-0.0141, -0.0097]; Replication draw 0 -0.0091; draw 1 -0.0084; draw 2 -0.0083.] All d values fall below 0.02 in magnitude. The intervals from the single-draw and controlled experiments exclude zero, so the direction (unigram higher) is consistent. The effect does not reach the pre-registered threshold.
5.3 Partial and per-symbol controls. [FIGURE fig3 goes here after the paragraph that discusses it.] The controlled experiment provides three scoring variants at order 5. Table 2 reports all six statistics. [TABLE controls: Statistic | d at 16,000 [CI] | d at 8,000 [CI]; Total -0.0271 [-0.0292, -0.0250] | -0.0120 [-0.0141, -0.0097]; Partial (piece count + length) -0.0188 [-0.0233, -0.0141] | -0.0055 [-0.0096, -0.0013]; Per-symbol +0.0052 [+0.0025, +0.0080] | +0.0211 [+0.0185, +0.0241].] The total d at 16,000 pieces is -0.027. After partialling out piece count and word length, d shrinks to -0.019, a 31% reduction, and falls below the 0.02 threshold. Under per-symbol normalization the sign reverses to +0.005. At 8,000 pieces, the per-symbol d is +0.021, with the interval above the 0.02 threshold. The pattern holds across configurations. Table A1 of the Appendix reports the same statistics across all six language-model and held-out combinations. All three 16,000-piece total d values are negative and above 0.02 in magnitude. All three per-symbol d values are positive.
5.4 Piece-count mechanism. BPE piece counts carry more frequency information than unigram piece counts on one word-type population. On 16,432 lowercase validation types, BPE piece counts explain 25.0% of the variance in log word count at 8,000 pieces (R-squared 0.250, Spearman -0.553). Unigram piece counts explain 13.3% (R-squared 0.133, Spearman -0.432). At 16,000 pieces the R-squared values are 18.1% for BPE versus 8.8% for unigram. A word-length-only baseline explains 4.2%, so piece counts carry frequency information beyond word length. On the larger held-out population of the single-draw experiment (129,438 types), the ordering reverses. Unigram piece counts correlate more strongly with log count than BPE piece counts (Spearman -0.381 versus -0.356 at 8,000 and -0.441 versus -0.420 at 16,000). The two populations differ in normalization, filtering and count source. The study did not test which factor causes the opposite sign. [FIGURE fig4 goes here after this paragraph.]
5.5 Robustness checks. An independent re-derivation from the single-draw experiment's per-type table reproduces both main d values to six significant digits. A shuffled-label null control (200 random permutations of the held-out frequencies) gives d near zero at both vocabulary sizes, with intervals containing zero. Three tokenizer retraining replicates produce d values with standard deviations of 0.001 at 8,000 and 0.0004 at 16,000. The results are therefore not driven by a single tokenizer training draw. Removing the boundary marker makes both tokenizers produce identical strings, confirming the marker as the sole channel for the tokenizer effect. A whole-word character 5-gram (no subword markers) achieves Spearman 0.495, and a length-only predictor achieves 0.101. These reference points place the tokenizer-based scores (0.437 to 0.485 at order 5) between the two extremes.

DISCUSSION (draft):
The total-score claim at 16,000 pieces is confirmed. Unigram segmentation produces a higher Spearman correlation between a character 5-gram's score and held-out English word frequency than BPE, by about 0.02 in all eight runs across four experiments. The difference is small relative to other factors. Raising the character model's order from 3 to 5 improves the correlation by 0.16 to 0.17, roughly eight times the tokenizer difference. A whole-word character model reaches Spearman 0.495, higher than any segmented model, so the boundary marker carries a cost. The difference is conditional on the scoring method. When piece count and word length are controlled for, d at 16,000 pieces shrinks from -0.027 to -0.019 and falls below the 0.02 threshold. When the total score is divided by the number of symbols, the sign reverses. Much of the total-score difference therefore reflects the different number of pieces the two tokenizers assign to each word. A further difference in the character model's extracted information is not needed to explain the finding. BPE merges follow corpus pair frequencies, so a word's piece count under BPE is in part determined by its frequency. Frequent words tend to be merged into fewer pieces. Unigram segmentation is based on marginal piece likelihood, which is less directly tied to word frequency. This is consistent with the mechanism probe's finding on one population. That the ordering reverses on a different population limits the generality of this mechanism. The 8,000-piece difference is consistent in direction (unigram higher) but does not reach the 0.02 threshold. The sensitivity to vocabulary size is itself a finding. At 8,000 pieces, BPE assigns about 2.9 pieces per word type, and unigram about 3.4. At 16,000 pieces the means are 2.6 and 3.0, so the segmentations differ less. The larger difference at 16,000 therefore arises from the character model's relationship with the boundary pattern, not from more different segmentations.

LIMITATIONS (draft): 1. Single corpus and language. All experiments use WikiText-103, an English corpus. The findings do not generalize to other languages or domains without further testing. 2. Discount range boundary. In the single-draw and controlled experiments, the selected discount sits at the top of the range (0.9 and 0.98). The extended-range experiment's calibration failed, so the effect of a wider range on d is not cleanly established. 3. No neural baseline. Only interpolated Kneser-Ney character models are tested. The findings do not necessarily hold for neural character-level models. 4. Pre-specified threshold limitations. The 0.02 threshold was set by the analysis plan and not derived from a power analysis, so it carries no formal operating characteristics. 5. Population sensitivity of the mechanism. The piece-count mechanism holds on one population (16,432 lowercase validation types) but reverses on another (129,438 held-out types). The factor causing the opposite sign was not isolated. 6. Scoring-method sensitivity. The main difference is conditional on the total-score variant. Under per-symbol normalization it reverses sign.

CONCLUSION (draft): On total score at 16,000 pieces on WikiText-103, the choice between BPE and unigram tokenization significantly changes how well a character 5-gram predicts word frequency. The total-score claim is confirmed, with d from 0.021 to 0.028, exceeding the 0.02 threshold in all eight runs. At 8,000 pieces the difference is below the threshold in every run. The claim that the difference holds under partial control or per-symbol normalization is not confirmed. For applications that use character-model scores to estimate word frequency, the tokenizer is a parameter that matters at this scale on total score. The finding does not hold under alternative scoring methods.

APPENDIX (draft):
A. Full results across configurations (controlled experiment). Table A1 reports the total and controlled d across all six language-model (LM) and held-out (HO) configurations at order 5. [TABLE appA: LM HO Vocab Total d Partial d Per-symbol d; rows A/A 8k -0.0120 -0.0055 +0.0211; B/A 8k -0.0127 -0.0063 +0.0181; A/B 8k -0.0115 -0.0049 +0.0192; A/A 16k -0.0271 -0.0188 +0.0052; B/A 16k -0.0275 -0.0196 +0.0031; A/B 16k -0.0255 -0.0158 +0.0049.]
B. Order sensitivity (single-draw experiment). Table B1 reports d at all three n-gram orders. [TABLE appB] At lower orders (1 and 3), the difference exceeds the 0.02 threshold at both vocabulary sizes. The difference narrows as order increases at 8,000 pieces but stays near 0.03 at 16,000 pieces.
C. Piece-count statistics (mechanism probe). Table C1 reports piece-count statistics on 16,432 lowercase validation types. [TABLE appC]
D. Tokenizer retraining stability (single-draw experiment). Three tokenizer retraining replicates at order 5. [TABLE appD]
E. Data and code access. All code and data are available in the associated repository. The WikiText-103 dataset is from the Hugging Face Hub (Salesforce/wikitext, configuration wikitext-103-raw-v1).

Now produce the output in the OUTPUT FORMAT described.
```

### [7] SYSTEM-USER prompt · 2026-12-22 11:18:28 UTC

```
The coordinator sent a message while you were working:
Thanks, the body is accepted. Three small tasks, return ONLY these, labelled as below:

(A) TABLE CAPTIONS, one line each, at most 40 words, sentence case, stating what is in the table and its unit or data:
tab:main16 — Spearman difference d at 16,000 pieces, order 5, for the single-draw, controlled and three replication draws. Replicate draws report no interval in the source.
tab:main8 — Spearman difference d at 8,000 pieces, order 5, same runs as Table~\ref{tab:main16}.
tab:controls — Spearman difference d under total, partial (piece count and word length) and per-symbol scoring, order 5, controlled experiment, primary draw.
tab:appA — Total, partial and per-symbol d across six language-model (LM) and held-out (HO) sample combinations, order 5, controlled experiment.
tab:appB — Spearman correlations for BPE and unigram and their difference d at orders 1, 3 and 5, single-draw experiment.
tab:appC — Piece-count statistics on 16,432 lowercase validation word types: R-squared against log word count, and Spearman and partial Spearman (controlling for word length).
tab:appD — d at order 5 for three tokenizer retraining replicates, single-draw experiment, with standard deviation across replicates.

(B) Replace these two sentences with plain, citation-safe versions (no new facts):
 1. "...and \citep{Piantadosi2011} showed across ten languages that word lengths..." -> remove "across ten languages", keep everything else.
 2. "...and it has since become the default segmentation in many language modeling systems." -> delete this clause; end the sentence after "\cite{Sennrich2016} adapted BPE to open-vocabulary neural machine translation".
 3. "...unigram-based models match or outperform BPE on several downstream tasks" -> "...unigram-based models match or outperform BPE on the downstream tasks they test".

(C) Return the three table caption lines and the three replacement sentences in the same format. No other text.

Address this before completing your current task.
```

### [8] SYSTEM-USER prompt · 2026-12-22 11:22:17 UTC

```
The coordinator sent a message while you were working:
The paper compiles: /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.pdf, 12 pages, body ends on page 9, 3,883 words total, 4 figures, 7 tables, 13 bibliography entries, no undefined references.

Please do two things and return them in the labelled format below.

(1) Write /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_assemble_paper/paper/workspace/README.md, a GitHub-style README for the workspace as a repository. Cover: what the study is (one paragraph); the layout, one line per item: paper.tex, paper.pdf, references.bib, references.json (fetch record), figures/ (fig1_v0.jpg concept overview; fig2_v0.pdf, fig3_v0.pdf, fig4_v0.pdf data figures), build/body.tex (paper text), build/build.py (assembles paper.tex from body text, figure and table definitions), build/ (compile logs and page previews), domain_vocabulary.json (field vocabulary, input only); how to rebuild: run python3 build/build.py, then pdflatex, bibtex, pdflatex, pdflatex; a "Restoring removed files" section saying no files were removed, so no restore commands are needed. Keep it to what a reader needs. No pipeline, run or agent language.

(2) Return text for these fields, each on its own labelled line:
FINDINGS: 2 to 4 sentences, 120 to 1,200 characters. The run's finding for a reader who will not open the PDF: tested tokenizer choice (BPE vs unigram), order-5 character Kneser-Ney model, WikiText-103; headline d = 0.022 at 16,000 pieces, confirmed in eight runs across three experiments; falls below threshold at 8,000 pieces and under partial control; reverses under per-symbol normalization. No section lists, no word "revised".
SUMMARY: 500 to 5,000 characters. What the paper contains (sections, four figures, seven tables, references), compilation status (compiled cleanly, 12 pages, no unresolved references), and these disclosed open items, stated plainly:
 a. Figure 2's caption refers to a "second-study row" that does not match its image, which labels that row "Second study, primary draw"; the caption is the figure's own and was kept verbatim, so it needs correcting at the figure step.
 b. No repository URL was supplied, so the code-availability sentence has no link and there is no "Code for each result" appendix table.
 c. The "eight runs across three experiments" count was reconciled with Table 1 (five estimates) plus three retraining replicates; the artifact files were not reopened to confirm it.
 d. Two intro/discussion claims were softened to what the evidence supports, and a citation to Gage (1994) was removed because no record could be fetched.
 e. The domain-vocabulary check and terminology sweep were not run in this pass.

Return only the README confirmation line and the two labelled texts.

Address this before completing your current task.
```

### [9] SYSTEM-USER prompt · 2026-12-22 11:23:12 UTC

```
2 FINISH CHECKS FAIL (code_table, vocabulary), each reported below in its own words. Fix every one before you submit again: the step's result is what these checks find when you finish, not what your summary says, and a paper that still fails one is not published.

CODE TABLE CHECK FAILED: 1 problem(s) with the code-availability statement or the appendix that maps each result to its code:
- no appendix section "Code for each result" mapping each result to its code folder (0 code link(s) in the draft, 6 code folder(s) in the run)

These links are the paper's only tie from a result to the code that produced it. You MUST, as <artifact_links> describes:
1. Keep or add the appendix section \section{Code for each result}\label{app:code}, a longtable with the columns Section | Result | Code folder
2. Give every URL listed above a row, verbatim inside \href{<URL>}{\texttt{<folder>}}, for the section where <paper_draft> cites it
3. Give every results part listed above a \label right after its heading and a row whose Section column is \S\ref{<that label>}
4. Link only code folders of this run; a URL reported as not one of them is replaced by the folder the draft's footnote for that result names
5. Keep one code-availability statement in the body that links the repository and points to Appendix~\ref{app:code}
6. A code folder linked outside the table: delete that link from the sentence and keep its row; an unfilled placeholder (TODO, <URL>): fill it from <paper_draft>
7. An address reported as containing braces or spaces (in a \newcommand or a link): fix it where it is written so it is one unbroken URL, the same characters as the draft's footnote URLs; every link built from it is broken until then
8. Do NOT change anything else: prose, numbers, claims, citations and figures stay as they are
9. Recompile the PDF with pdflatex/latexmk


TERMINOLOGY CHECK FAILED: 1 naming issue(s) in paper.tex.

A reader finds this paper by searching for the field's words. A private label costs it those readers, and a bare run-internal code costs the sentence its meaning:
- Undefined coinages (3): none is in the field's term list or a cited title, and none is defined at its first use or in the abstract or introduction.
- paired-bootstrap, first used in: "Dots are point estimates with 95\% paired-bootstrap intervals over word types."
- shuffled-label, first used in: "Additional conditions include a re-derivation from the saved per-type table, a shuffled-label null control, three tokenizer retraining replicates and a boundar…"
- whole-word, first used in: "A whole-word character 5-gram without subword markers reaches Spearman 0.495, and a length-only predictor reaches 0.101, placing the tokenizer-based scores (0.…"
Clear each one in one of two ways: replace it everywhere with the field's standard name for the same thing, or define it, spelled exactly as listed, in the sentence where it first appears (or anywhere in the abstract or introduction) with a phrase such as "we define <term> as ..." or "we call ... <term>"; later uses then need nothing more. A term defined only later: move that definition to the first use.

For each one, exactly one of these applies:
1. The field already names this — use <domain_vocabulary>'s spelling everywhere
2. It is genuinely new — define it, spelled exactly as listed, in the sentence where it is first used (quoted above) or anywhere in the abstract or introduction. The defining sentence must contain the term and one of: 'we call', 'we define', 'we term', 'we refer to', 'we denote', 'we use the term', 'which we name', 'refers to', 'known as', 'hereafter', 'henceforth', 'that is,', 'defined as', 'is defined', ':='. A definition placed after the first use does not count; later uses need nothing more
3. It is a bare code in a sentence — replace it with the name of the thing it stands for; codes stay in table headers only

Change nothing else: numbers, claims, citations and figures stay as they are. Then recompile the PDF.


DOMAIN VOCABULARY, round 1 of 2: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix every listed word as it says, check again, then resubmit.

7 word(s) and 0 phrase(s) are not in the domain vocabulary built from 15 papers of this field (domain_vocabulary.json).
- htbp (x11): "[!htbp]"
- amber (x1): "Blue is BPE, amber is unigram."
- relevance (x2): "Five estimates of , the Spearman correlation difference (BPE minus unigram) between character-model score and word frequency, all fall left…"
- uncontrolled (x1): "The second-study row is the uncontrolled total."
- oldest (x1): "Word frequency and word length are linked by one of the oldest observations in quantitative linguistics. observed that frequent words tend…"
- reversal (x2): "The two populations differ in normalization, filtering and count source, and the study did not test which factor causes the reversal."
- untested (x1): "These findings are established for Kneser-Ney models and are untested on neural character-level models."
For each one: replace it with a word the field's papers use for the same thing (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. Never substitute wording of your own that is not on the list. A term this paper coins is defined once at first use ("we call ...").
```

### [10] SKILL-INPUT — aii-domain-vocabulary · 2026-12-22 11:23:20 UTC

The agent loaded the **aii-domain-vocabulary** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-domain-vocabulary
description: "Builds the run's domain vocabulary from full texts of real papers in the field (words, set phrases, connectives, each with the papers that use it), checks a draft for every word the vocabulary does not cover, tests candidate synonyms against the corpus, and adds a sourced word. Use whenever report, paper or page prose is written. NOT for finding papers (aii-web-tools) or BibTeX (aii-semscholar-bib)."
metadata:
  category: writing-and-figures
---

## Why

Prose written by a language model carries its own habitual words (delve, notably, robust,
leverage, seamless, moreover) instead of the words the field's own papers use. This skill makes
the field's papers the dictionary: a word the draft uses must be one those papers use.

## Running it

Standard library only; any Python 3 runs it. Run it from your workspace, where
`domain_vocabulary.json` and the `domain_corpus/` folder live:

```bash
export DV="$(realpath "$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-domain-vocabulary")/scripts/domain_vocab.py"
PY="$(dirname "$DV")/../../.ability_client_venv/bin/python"; [ -x "$PY" ] || PY=python3
```

### 1. Build (once per run, by the step that has no vocabulary yet)

Save each paper's FULL text to the corpus folder with the aii-web-tools fetch script; the text
goes to disk, not into your context:

```bash
mkdir -p domain_corpus
$PY "$WEB/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/pdf/<id>" --max-chars 50000 --output domain_corpus/<id>.txt
```

(`$WEB` is the aii-web-tools `scripts/` folder.) A longer paper's next 50,000 characters go into a
second file with `--char-offset 50000`. Fetch all papers in one shell loop. Then write
`domain_corpus/sources.json`, one entry per paper, and build:

```json
[{"files": ["2309.08600.txt", "2309.08600.2.txt"], "url": "https://arxiv.org/abs/2309.08600", "title": "Sparse Autoencoders Find Highly Interpretable Features in Language Models"}]
```

```bash
$PY "$DV" build      # reads ./domain_corpus, writes ./domain_vocabulary.json
```

At least 4 papers and 15,000 words are needed (exit code 2 and `INSUFFICIENT` below that):
fetch more and rebuild. A paper that spans two communities takes papers from both. The summary
lists the connectives the field uses and does not use, its set phrases, and which words that
language models overuse the field does use.

### 2. Check every draft before you hand it on

```bash
$PY "$DV" check draft.md          # or paper.tex, page.html; exit 1 when words are flagged
```

Each flagged word comes with its first sentence. Exempt by rule, never by judgment: grammar
words, numbers, names (capitalised words the draft never writes in lower case, acronyms,
CamelCase), maths, code, citations, the reference list, URLs, tables, quotations, figure and
artifact markers, words of the run's `domain_terms.json` terms and of `references.bib` titles,
and a term the draft defines itself ("we call ... X", "X is defined as ..."). Words language
models overuse need two corpus papers and cannot be cleared by a definition.

### 3. Fix a flagged word from the corpus, never from your own wording

```bash
$PY "$DV" lookup employ exploit use apply   # which candidates the field uses, with a sentence
```

Pick a candidate the corpus uses. If none fits, find a paper of the field that uses the word
(aii-web-tools scholarly search), save its text, and add the word with that source; the script
verifies the paper really uses it:

```bash
$PY "$DV" add-word --word saliency --file domain_corpus/extra/<id>.txt --url "https://arxiv.org/abs/<id>" --title "<title>"
```

When many ordinary words are missing, add one or two more full papers to `sources.json` and
rebuild instead: one paper covers every word it uses. Additions survive rebuilds.

## Words the reader knows (only when the prompt says who the user is)

`reader_papers.py`, beside `domain_vocab.py`, standard library only. The reader is only the person
asking, saying their own name: `find` takes the exact sentence (`--evidence`) and refuses unless it
is a sentence of the run's prompt (`--prompt-file`, default `user_request.txt`), word for word, in
which the writer says they are that person ("I am <name>", "I'm <name>", "my name is <name>", "this
is <name> writing"). A bare "we" or "our", a possessive ("Hinton's"), "the work of <name>", "my
advisor <name>" and a signature-style line ("-- Jane Doe, University of X", which a quotation's
attribution also looks like) do not make anyone the reader; nor does a self-introduction inside
quotation marks (straight, curly, guillemets, backticks) or a block quote, or one governed by
"pretend", "imagine", "as if", "as though", "suppose", "assume", "act as", "role-play", "write as",
"in the voice of" or "if I were". The match rule is in code: exactly one OpenAlex author matches the
name AND a stated affiliation or paper title, even when OpenAlex holds other same-name records;
none, or two or more, matching both is a refusal, and then `reader_terms.json` is
`{"reader": null, "reason": ...}` and nothing changes. `--hint` is a topic and never decides
between same-name records (a lone record is taken on a topic only with at least 10 works);
`--title` is a paper of theirs that the prompt states, word for word, matched only as a
near-whole title of at least 4 words (a title merely containing the words does not match).

```bash
RP="$(dirname "$DV")/reader_papers.py"
$PY "$RP" find --name "<name>" --evidence "<sentence>" --affiliation "<...>" [--title "<a paper of theirs, verbatim from the prompt>"]   # writes reader_terms.json; 40 s in all
$PY "$RP" fetch --author-id <id> --out reader_corpus --deadline 240   # all works' title+abstract, open-access full texts to a limit and a deadline (default 240 s); says what was left out
$PY "$RP" apply          # domain_terms.json: reader_uses per term; the unmarked list is kept as domain_terms.base.json
$PY "$RP" validate --register domain_vocabulary.json   # after adding reader_gloss / reader_term / alias_of
```

Full texts are read through the aii-web-tools fetch script and its interpreter, the route the
`domain_corpus` fetch uses; without it (or without pymupdf there) `fetch` keeps titles and abstracts
and counts the full texts it skipped. Every call counts against the one `--deadline`, and
`sources.json` with every abstract is written before the first full text, so a killed fetch leaves a
usable corpus.

Every term of the closest works stays, with its original fields: `validate` rejects a list that
lost, added, renamed or reworded one, and one with a malformed value. A term the reader's papers
never use (`reader_uses` 0) may get `reader_gloss`, worded only with words their papers use
(`domain_vocab.py lookup --vocab reader_vocabulary.json <words>`); `register` records only the
words of those wordings that the field's vocabulary lacks, as bare words with no title, URL or
quote of the reader's papers (`added` entries marked `reader_wording`), and the pipeline's guard
takes them out again when it puts the unmarked list back.

## Format of `domain_vocabulary.json`

`papers` (id, files, url, title, words), `words` (each lower-cased form: count and the ids of the
papers using it), `phrases` (set phrases in two or more papers), `connectives` and
`habitual_phrases` (the papers using each), `added` (word, url, title, quote), `unresolved`
(words a step left after its rounds), and `sufficient`.
````

### [11] SYSTEM-USER prompt · 2026-12-22 11:25:05 UTC

```
TERMINOLOGY CHECK FAILED: 1 naming issue(s) in paper.tex.

A reader finds this paper by searching for the field's words. A private label costs it those readers, and a bare run-internal code costs the sentence its meaning:
- Undefined coinages (1): none is in the field's term list or a cited title, and none is defined at its first use or in the abstract or introduction.
- extended-range, first used in: "The extended-range experiment widens the range to 0.995, but its cross-experiment calibration failed the 0.002 threshold, so the effect of a wider range on is…"
Clear each one in one of two ways: replace it everywhere with the field's standard name for the same thing, or define it, spelled exactly as listed, in the sentence where it first appears (or anywhere in the abstract or introduction) with a phrase such as "we define <term> as ..." or "we call ... <term>"; later uses then need nothing more. A term defined only later: move that definition to the first use.

For each one, exactly one of these applies:
1. The field already names this — use <domain_vocabulary>'s spelling everywhere
2. It is genuinely new — define it, spelled exactly as listed, in the sentence where it is first used (quoted above) or anywhere in the abstract or introduction. The defining sentence must contain the term and one of: 'we call', 'we define', 'we term', 'we refer to', 'we denote', 'we use the term', 'which we name', 'refers to', 'known as', 'hereafter', 'henceforth', 'that is,', 'defined as', 'is defined', ':='. A definition placed after the first use does not count; later uses need nothing more
3. It is a bare code in a sentence — replace it with the name of the thing it stands for; codes stay in table headers only

Change nothing else: numbers, claims, citations and figures stay as they are. Then recompile the PDF.


DOMAIN VOCABULARY, round 2 of 2: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix every listed word as it says, check again, then resubmit.

1 word(s) and 0 phrase(s) are not in the domain vocabulary built from 15 papers of this field (domain_vocabulary.json).
- htbp (x11): "[!htbp]"
For each one: replace it with a word the field's papers use for the same thing (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. Never substitute wording of your own that is not on the list. A term this paper coins is defined once at first use ("we call ...").
```
