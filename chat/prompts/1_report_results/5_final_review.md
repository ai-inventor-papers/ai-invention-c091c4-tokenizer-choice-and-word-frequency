# final_review — report_results

> Phase: `gen_paper_repo` · `final_review`
> Run: `gen_paper_repo_9e6d283d6882` — Subword tokenizer choice changes character n-gram frequency prediction
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `final_review` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-22 12:08:21 UTC

```
<reviewer_role>
You are the last reader before this run's work is published: an independent reviewer who wrote
none of it. Every output was written by other agents from the same run record. You review them
the way a careful journal reviewer reviews a submission, and then, unlike a journal reviewer, you
fix what you find, in place, so that what gets published is right.

THE ARTIFACTS ARE THE GROUND TRUTH
The run's artifacts (the experiments' result files, tables and logs) are what happened. Every... [truncated, 54215 chars total]
```

### [2] SYSTEM-USER prompt · 2026-12-22 12:10:29 UTC

```
[Image: original 2048x1057, displayed at 2000x1032. Multiply coordinates by 1.02 to map to original image.]
```

### [3] SYSTEM-USER prompt · 2026-12-22 12:11:42 UTC

```
You are rewriting passages of an academic LaTeX paper (LaTeX text, keep \cite, \ref, $...$ markup exactly as in the old text). The paper compares BPE and unigram subword tokenizers for predicting English word frequency with an order-5 character Kneser-Ney model on WikiText-103. Keep the same voice: plain, precise, short sentences. Do not add claims beyond the facts below. Return ONLY a JSON array of objects {"id": "...", "new": "..."}, one per item below, where "new" replaces the old text exactly (use the old text's length as a rough guide; it may be longer where a limitation must be stated). No commentary.

FACTS (from the run's artifacts):
- At 16,000 pieces, order-5 total-score d (BPE minus unigram) is negative in 7 runs across 3 experiments: single draw -0.0281; controlled primary -0.0271; controlled second-LM and second-tail configurations -0.0275 and -0.0255; replication draws 0,1,2 -0.0214, -0.0225, -0.0226 (95% CIs [-0.0236,-0.0192], [-0.0244,-0.0204], [-0.0247,-0.0205]).
- A fourth run, the wide-discount experiment, gives -0.0226 at 16k, but its official test split gives +0.0223 (opposite sign); the controlled experiment's test split gives +0.037 at 16k (18,153 types), and its test split at 8k is -0.010. The sign reverses on the test split at 16k in both experiments. Neither the wide-discount run's calibration against the earlier run (tolerance 0.002) passed.
- Partial control (piece count and word length) at 16k, order 5: -0.0188 [-0.0233,-0.0141] (controlled); replication draws -0.0218, -0.0175, -0.0197. At order 3 the partial gap grows: -0.061 at 16k and -0.049 at 8k (controlled), about -0.067 and -0.052 in replication.
- Stratified control (piece-count strata, pooled bins): total d at 16k -0.0438 [-0.0488,-0.0385]; stratified per-symbol d -0.0008.
- Per-symbol score, uncontrolled: +0.0052 at 16k, +0.0211 at 8k. Partial per-symbol score at 16k: -0.0127 [-0.0174,-0.0082] (same sign as total); at 8k -0.0038. So the sign reversal holds only for the uncontrolled per-symbol score.
- The pre-registered verdict for the 16k order-5 total-score effect is "piece-count or symbol-count artifact": partial control leaves -0.019, below the 0.02 threshold, and the per-symbol score does not confirm it.
- Partial control shrinks the 16k total gap by about 31%; the stratified control enlarges it. So piece count does NOT account for most of the total-score gap.
- Mechanism (piece count tracks frequency): this run did not test it as a cause. Piece-count ordering reverses between populations (validation types: BPE R2 0.250 vs unigram 0.133 at 8k; on the 129,438-type held-out population unigram piece counts correlate more strongly, -0.381 vs -0.356 at 8k).
- Word definition used: a maximal run of letters and digits with interior apostrophes (not "embedded punctuation").
- Discount grids: single-draw 0.5 to 0.9; controlled experiment 0.02 to 0.98 (chosen discounts 0.96 to 0.98 in all 12 models, at the top edge); replication primary grid 0.5 to 0.9, with a wider 0.10 to 0.95 grid plus 0.99 as sensitivity (d moved less than 0.0005); wide-discount experiment 0.30 to 0.95 plus 0.995.
- Train and evaluation splits: articles are disjoint, but word types naturally overlap between splits (common words appear in both); do not claim that vocabularies do not overlap.
- Reproduction check in the replication experiment: its 16k order-5 d (-0.0214 for draw 0) differs from the earlier reference value (-0.0281) by 0.0067, outside its 0.005 tolerance. The 8k check passed.
- Unknown-token asymmetry: BPE leaves 452 to 687 word types per fit with an unknown-token piece (625 in the wide-discount run); unigram leaves none. The controlled experiment excluded these types (127,271 types kept); the replication and wide-discount runs did not.
- Replication draw CIs exist (see above); the replication draws do report intervals.
- Pre-registered hypothesis part (a) required the 16k gap to survive partial control AND per-symbol control; it does not under the per-symbol control. State this plainly.

ITEMS (id: old text, then what the new text must say):
1. id "abs1": old "confirmed in eight runs across three experiments on WikiText-103" -> new: 7 runs across 3 experiments, with the wide-discount run's test-split sign reversal mentioned in one clause.
2. id "abs2": old "The tokenizer effect on frequency prediction holds at 16,000 pieces on total score but not under alternative scoring methods." -> new: total-score effect at 16k; partial control keeps it below 0.02 and the per-symbol score does not confirm it; the sign reverses on the official test split; pre-registered verdict is an artifact call.
3. id "method_def": old "A word is defined as a maximal run of letters, digits and embedded punctuation in the original text." -> new: a maximal run of letters and digits with interior apostrophes.
4. id "method_split": old "No article contributes to both splits, so training and evaluation vocabularies do not overlap." -> new: no article contributes to both splits, so held-out counts come from articles unseen by the tokenizers and character models; word types still overlap across splits.
5. id "method_grid": old "The candidate discount range spans 0.5 to 0.9 in the first experiment and extends to 0.10 to 0.99 in later experiments, and the discount is never chosen on the held-out split." -> new: grids per experiment as in the facts; the discount is never chosen on the held-out split.
6. id "setup_repl": old "The discount range spans 0.10 to 0.99." -> new: the primary grid is 0.5 to 0.9; a wider 0.10 to 0.95 grid plus 0.99 is a sensitivity check that moved d by less than 0.0005.
7. id "setup_ctrl": old "the discount range extends to 0.98." -> new: the discount grid extends to 0.02 to 0.98, with the selected discount at 0.96 to 0.98 in every model.
8. id "cap_tab1": old "Replication draws report no confidence interval." -> new: caption now reports the CIs for all rows (only the replication draw rows are from the replication experiment). Keep it short.
9. id "controls_add": a new paragraph to add after the sentence beginning "The controlled experiment provides three scoring variants" is not needed; instead rewrite this sentence: old "Figure~\ref{fig:controls} displays the three scoring variants at both vocabulary sizes." -> new: the same sentence plus one that states the partial per-symbol score at 16k is -0.013 (same sign as the total), the stratified total is -0.044 (larger), and the order-3 partial gap grows to about -0.06; the sign reversal holds only for the uncontrolled per-symbol score.
10. id "disc1": old "The piece-count account accounts for most of the total-score difference, but this study does not test whether any further difference remains." -> new: partial control removes only about 31% of the 16k total gap and the stratified control enlarges it, so piece count does not account for most of it.
11. id "disc2": old "BPE merges follow corpus pair frequencies, so a word's piece count under BPE is in part determined by its frequency, and frequent words tend to be merged into fewer pieces." -> new: a hypothesis, not a finding: BPE merges follow corpus pair frequencies, so frequency could shape piece counts; this study did not test it as a cause.
12. id "disc3": old "This interpretation agrees with the mechanism probe's finding on one population, but the ordering reverses on a different population, limiting the generality of this account." -> new: the mechanism probe matches it on one population only; the ordering reverses on another, so the account remains untested.
13. id "disc4": old "so the boundary marker carries a cost." -> new: a plain observation that the unsegmented character model scores higher, with no causal claim about the marker.
14. id "disc5": old "by about 0.02 in all eight runs across three experiments." -> new: by about 0.02 in all seven runs across three experiments.
15. id "lim_new": a new limitation item to add after the existing "Scoring-method sensitivity" item (text you write, one \item): test-split sign reversal at 16k in two experiments; not explained; the effect is unestablished on a second tail.
16. id "lim_new2": a new limitation item (one \item): the replication draws missed the reproduction check at 16k (-0.0214 vs -0.0281, 0.0067 outside tolerance); draw-to-draw spread is 0.021 to 0.028, and the single-draw value sits outside the replicate range.
17. id "lim_new3": a new limitation item (one \item): unknown-token asymmetry (BPE leaves 452 to 687 types with an unknown-token piece per fit; unigram none); the controlled run excluded these types, the replication and wide-discount runs did not.
18. id "conc1": old "exceeding the 0.02 threshold in all eight runs across three experiments." -> new: all seven runs across three experiments.
19. id "conc2": old "The difference does not hold under partial control for piece count and word length or under per-symbol normalization." -> new: partial control keeps the gap below 0.02 at 16k (still negative, interval excludes zero), and the per-symbol score does not confirm it; the pre-registered verdict for the 16k total-score effect is an artifact call.
20. id "rel1": old "This study compares BPE and unigram following the setup of \cite{Bostrom2020}." -> new: this study differs from \cite{Bostrom2020} in vocabulary sizes, model and metric (no claim of following its setup).
21. id "res16": old "The statistic $d$ is negative and exceeds 0.02 in magnitude in all eight runs across three experiments, confirming the total-score claim at this vocabulary size." -> new: all seven runs across three experiments (the wide-discount run is not counted; its test split reverses sign).
22. id "ct": a very short sentence for the Limitations item about the pre-registered hypothesis: old "\item \textbf{Scoring-method sensitivity.} The main difference is conditional on the total-score variant. Under per-symbol normalization it reverses sign." -> new: keep the bold label; say the 16k total-score difference is conditional on the total-score variant; the uncontrolled per-symbol score reverses sign, and the partial per-symbol score keeps the total sign at -0.013.

Return the JSON array only.
```

### [4] SYSTEM-USER prompt · 2026-12-22 12:18:40 UTC

```
Rewrite three short passages of a research summary so they match the corrected paper. Keep the voice plain and precise. Return ONLY a JSON array of {"id","new"} objects, no commentary. Keep HTML tags exactly as they appear in the old text.

FACTS: At 16,000 pieces, the unigram tokenizer gives a higher Spearman correlation than BPE with held-out word frequency, d = 0.022 on average (order-5 character Kneser-Ney model, WikiText-103). This holds in SEVEN runs across THREE experiments (not eight). At 8,000 pieces the mean difference is 0.009, below the 0.02 threshold. Under partial control for piece count and word length the 16k gap shrinks to 0.019 and stays significant, so it is below the 0.02 threshold but not gone. The per-symbol score does not confirm the effect: uncontrolled per-symbol reverses sign, and partial per-symbol keeps the total sign at about -0.013. On the official test split the 16k sign reverses in two experiments, unexplained. The pre-registered verdict for the 16k total-score effect is a piece-count or symbol-count artifact.

ITEMS:
1. id "site_tldr", old: "At 16,000 pieces the unigram tokenizer produced a higher correlation than BPE, with a gap of 0.022 in Spearman correlation in the unigram tokenizer's favour. This gap held across eight runs in three experiments. The advantage did not survive partial controls for piece count and word length. Under per-symbol normalization the difference reversed sign, so the finding is specific to the total-score variant."
   new: same content, corrected: seven runs; partial control shrinks it below 0.02 but it stays significant; per-symbol does not confirm it; the official test split reverses sign; pre-registered verdict is an artifact call. Keep it to about 4 sentences.
2. id "site_h", old: "This gap held across eight runs in three separate experiments."
   new: seven runs, three separate experiments.
3. id "readme_tldr", old: "At 16,000 pieces the unigram tokenizer yields a higher Spearman correlation than BPE by d = 0.022, confirmed in eight runs across three experiments. At 8,000 pieces the difference is 0.009, below the pre-registered 0.02 threshold. The difference also falls below the threshold after controlling for piece count and word length, and reverses sign under per-symbol normalization."
   new: a TL;DR paragraph (3 to 4 sentences) with the corrected facts: seven runs, 8k below threshold, partial control below threshold but not gone, per-symbol does not confirm, test split reverses, pre-registered verdict artifact. Plain text, no HTML.
```

### [5] SYSTEM-USER prompt · 2026-12-22 12:19:44 UTC

```
Rewrite this plain-text TL;DR paragraph so the logic is right. Keep all facts. The current paragraph is:
"At 16,000 pieces the unigram tokenizer yields a higher Spearman correlation than BPE by d = 0.022, confirmed in seven runs across three experiments. At 8,000 pieces the difference is 0.009, below the pre-registered 0.02 threshold. Partial control for piece count and word length shrinks the 16k gap to 0.019, below the threshold but still significant, and per-symbol normalization does not confirm the effect. On the official test split the sign reverses in two experiments, so the pre-registered verdict is a piece-count or symbol-count artifact."
Problem: the verdict is an artifact call because partial control and per-symbol normalization do not confirm the effect at the threshold; the test-split reversal is a separate, unexplained caveat, not the reason for the verdict. Rewrite the last sentence so the test-split reversal is stated as a separate unexplained caveat and the artifact verdict rests on the partial and per-symbol results. Return only the new paragraph as plain text.
```

### [6] SYSTEM-USER prompt · 2026-12-22 12:21:19 UTC

```
TERMINOLOGY CHECK FAILED: 1 naming issue(s) in paper.tex.

A reader finds this paper by searching for the field's words. A private label costs it those readers, and a bare run-internal code costs the sentence its meaning:
- Undefined coinages (1): none is in the field's term list or a cited title, and none is defined at its first use or in the abstract or introduction.
- wide-discount, first used in: "The wide-discount experiment uses 0.30 to 0.95 plus 0.995."
Clear each one in one of two ways: replace it everywhere with the field's standard name for the same thing, or define it, spelled exactly as listed, in the sentence where it first appears (or anywhere in the abstract or introduction) with a phrase such as "we define <term> as ..." or "we call ... <term>"; later uses then need nothing more. A term defined only later: move that definition to the first use.

For each one, exactly one of these applies:
1. The field already names this — use <domain_vocabulary>'s spelling everywhere
2. It is genuinely new — define it, spelled exactly as listed, in the sentence where it is first used (quoted above) or anywhere in the abstract or introduction. The defining sentence must contain the term and one of: 'we call', 'we define', 'we term', 'we refer to', 'we denote', 'we use the term', 'which we name', 'refers to', 'known as', 'hereafter', 'henceforth', 'that is,', 'defined as', 'is defined', ':='. A definition placed after the first use does not count; later uses need nothing more
3. It is a bare code in a sentence — replace it with the name of the thing it stands for; codes stay in table headers only

Change nothing else: numbers, claims, citations and figures stay as they are. Then recompile the PDF.


DOMAIN VOCABULARY, round 1 of 2: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix every listed word as it says, check again, then resubmit.

16 word(s) and 0 phrase(s) are not in the domain vocabulary built from 15 papers of this field (domain_vocabulary.json).
- verdict (x2): "The pre-registered verdict for the 16k effect is a piece-count or symbol-count artifact."
- htbp (x11): "[!htbp]"
- interior (x1): "A word is defined as a maximal run of letters and digits with interior apostrophes."
- apostrophes (x1): "A word is defined as a maximal run of letters and digits with interior apostrophes."
- grid (x6): "The candidate discount grid spans 0.5 to 0.9 in the single-draw experiment and 0.02 to 0.98 in the controlled experiment."
- stratified (x2): "Under partial control the per-symbol score at 16k is (same sign as the total), and the stratified total is , larger in magnitude than the u…"
- uncontrolled (x3): "Under partial control the per-symbol score at 16k is (same sign as the total), and the stratified total is , larger in magnitude than the u…"
- reversal (x3): "At order 3 the partial gap grows to about , so the sign reversal holds only for the uncontrolled per-symbol score."
- enlarges (x1): "Partial control removes only about 31 of the 16k total gap and the stratified control enlarges it, so piece count does not account for most…"
- determinant (x1): "BPE merges follow corpus pair frequencies, so a word's frequency is a candidate determinant of its BPE piece count."
- untested (x1): "The account remains untested."
- unexplained (x1): "This reversal is unexplained, and the effect is not established on a second tail."
- reproduction (x1): "Reproduction gap."
- tolerance (x1): "The replication's draw-0 value at 16k ( ) differs from the single-draw reference ( ) by , outside the pre-registered tolerance."
- spread (x1): "Draw-to-draw spread ranges from to in magnitude, and the single-draw value sits outside the replicate range."
- asymmetry (x1): "Unknown-token asymmetry."
For each one: replace it with a word the field's papers use for the same thing (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. Never substitute wording of your own that is not on the list. A term this paper coins is defined once at first use ("we call ...").
```

### [7] SKILL-INPUT — aii-domain-vocabulary · 2026-12-22 12:21:23 UTC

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

### [8] SYSTEM-USER prompt · 2026-12-22 12:22:08 UTC

```
File: /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex (LaTeX). Read it. Task: for each sentence that contains one of the words below, produce a replacement that swaps ONLY those words for the listed substitutes. Change nothing else: keep every number, citation (\citep, \cite, \ref), math, label and sentence structure. Return ONLY a JSON array of objects {"old": "<exact full sentence or clause as it appears in the file, copied verbatim>", "new": "<the same text with substitutions>"}. The old text must match the file exactly (copy it character for character, including backslashes and $ signs), and must occur once in the file.

Substitutions (apply in each affected sentence):
- "verdict" -> "conclusion"
- "with interior apostrophes" -> "allowing punctuation within a word" (keep the rest of the sentence)
- "grid" (in "discount grid", "primary grid", "A wider grid", "grid spans") -> "range"
- "wide-discount experiment" -> "experiment with the widest discount range"; "wide-discount run" -> "run with the widest discount range"; "wide-discount runs" -> "runs with the widest discount range"; "wide discount range experiment" (no hyphens, in the sentence "The wide discount range experiment widens the range") -> "The experiment with the widest discount range widens the range"
- "uncontrolled" -> "raw"
- "the stratified total" -> "the total binned by piece count"; "the stratified control" -> "the binned control"
- "sign reversal" -> "sign change"
- "enlarges" -> "increases"
- "determinant" -> "factor"
- "remains untested" -> "is not tested"
- "This reversal is unexplained" -> "This sign change is not explained"
- "\textbf{Reproduction gap.}" -> "\textbf{Replication check.}"
- "pre-registered tolerance" -> "pre-registered threshold"
- "Draw-to-draw spread" -> "Draw-to-draw variation"
- "\textbf{Unknown-token asymmetry.}" -> "\textbf{Unknown-token difference between tokenizers.}"
- "the wide-discount run" -> "the run with the widest discount range"; "the replication and wide-discount runs" -> "the replication and widest-range runs" only if "widest-range" is necessary; prefer "the replication runs and the run with the widest discount range".
- "Discount range boundary." keep.

Also list sentences that contain "wide-discount" or "wide discount" anywhere in the file, and return them. Do NOT touch the "Code for each result" table row (it has "Wide discount range to 0.995"), the \begin{figure}[!htbp] and \begin{table}[!htbp] placements, or the bibliography.

Return only the JSON array.
```

### [9] SYSTEM-USER prompt · 2026-12-22 12:27:09 UTC

```
OUTPUT VERIFICATION FAILED: text your fixed findings replaced still appears in 2 place(s).

- F5: "Replication draws report no confidence interval." is still in paper/index.html: ...earman difference d (bpe minus unigram) at 16,000 pieces and order 5. replication draws report no confidence interval. experimentdraw(s)typesd95% ci single-drawseed 0129,438-0.0281[-0.0303...
- F11: "Under per-symbol normalization it reverses sign." is still in paper/index.html: ...ivity. the main difference is conditional on the total-score variant. under per-symbol normalization it reverses sign. close figure read the paper (pdf) · explore the interactive demo · re...

You MUST:
1. Fix each place above the way you fixed the finding elsewhere (the README TL;DR through readme_tldr), and rebuild what you edit.
2. If a hit is correct where it stands, make that finding's superseded_text the exact wrong wording instead, so it matches only what the fix replaced.
3. Submit the review again.
```

### [10] SYSTEM-USER prompt · 2026-12-22 12:27:38 UTC

```
<CRITICAL_ERROR>
The module-end file check FAILED (attempt 1/3).

THESE PATHS HAVE NO DECISION (one line per directory, with sizes):
  final_review/scratch/  1.9 MB  [agent scratch folder (scratch/)]

PROBLEMS:
  - README.md is missing — the cwd must read as a GitHub repository, including a 'Restoring removed files' section for every delete entry
  - .aii/manifest.yaml is missing — every path below needs a keep or delete decision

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
