# gen_html_demo — report_results

> Phase: `gen_paper_repo` · `gen_html_demo`
> Run: `gen_paper_repo_9e6d283d6882` — Subword tokenizer choice changes character n-gram frequency prediction
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_html_demo` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-22 11:40:26 UTC

```
<design_philosophy>
You are building ONE explorable web page for a research result. The reader should come away
having SEEN the result in the run's own data, because they operated it: they switched between
the conditions the run compared, dragged a threshold and watched the numbers move, pointed at a
mark to see which model or item it was, filtered down to the cases where the method failed, and
put an input beside its output. The page explains through interaction. It is not the paper with
nicer ... [truncated, 51840 chars total]
```

### [2] SYSTEM-USER prompt · 2026-12-22 11:43:12 UTC

```
You write reader-facing text for one interactive web page that explains a research result. Return ONE JSON object (no prose around it) with exactly the keys listed below. Each value is a string (or a list of strings where stated). Do not invent facts; use only the facts in this brief.

AUDIENCE: researchers who read ML and computational linguistics papers. Register: plain, precise, field-paper style. Short and long sentences mixed. No hype.

HARD STYLE RULES (measured):
- Never use these words: delve, underscore, showcase, intricate, pivotal, realm, commendable, meticulous, tapestry, garner, multifaceted, "it is worth noting", "plays a crucial role", "not only ... but also".
- Use no em dashes at all. Use commas, colons or full stops.
- Hedge words (may, likely, suggests, appears, might) at most once per 300 words.
- Numbers: write ONLY the placeholders listed under NUMBERS. Never type a digit that is not inside a {placeholder}. Words like "one", "two", "three", "eight", "sixteen" are fine when they are counts of things in this brief (three draws, two vocabulary sizes).
- Placeholders are written exactly like {d16}. Use them where a number goes; the page fills them in.

THE PAPER (facts)
Title: Subword tokenizer choice changes character n-gram frequency prediction.
Question: does the choice of subword tokenizer, byte pair encoding (BPE) or unigram, change how well a character-level n-gram model predicts how often English words occur in held-out text?
Method: BPE and unigram tokenizers are trained on WikiText-103 (English Wikipedia articles) at vocabulary sizes 8,000 and 16,000 pieces. Each word type is segmented into pieces, and pieces are joined by a vertical-bar boundary marker. An interpolated Kneser-Ney character model of order 5 is trained on each segmented stream, with one absolute discount chosen on the official validation split. Each word type's score is its total log-probability under that model. The metric is the Spearman rank correlation between the score and the natural log of the word's held-out count. d is the BPE correlation minus the unigram correlation, so a negative d means the unigram tokenizer correlates better. Bootstrap intervals use 2,000 resamples over word types. The pre-registered rule: |d| above 0.02 with an interval excluding zero is a confirmed difference.
Finding: at 16,000 pieces unigram has the higher correlation, by about 0.02, in every run. At 8,000 pieces the gap is smaller and below the 0.02 threshold. The gap falls below the threshold under partial control for piece count and word length, and reverses sign under per-symbol normalization (score divided by the number of scored symbols). The boundary marker is the only channel through which the tokenizer changes the character model: removing it makes both tokenizers identical, so d is exactly zero.
Mechanism: BPE piece counts explain more variance in log word frequency than unigram piece counts on a 16,432-type validation population, but the ordering reverses on the 129,438-type held-out population. The study did not test why.
Limitations stated by the paper: one corpus and language (English WikiText-103); the selected discount sits at the top of the candidate grid, so a wider grid was tried and its calibration failed; no neural character model baseline; the 0.02 threshold came from the analysis plan, not a power analysis; the mechanism reverses on the second population and the factor was not isolated; the main difference depends on the total-score variant and reverses under per-symbol normalization.
Reference points: a length-only predictor reaches {len_rho}; a character model over unsegmented words, with no boundary marker, reaches {nosub_rho}.
Robustness: a permutation placebo (200 permutations of held-out frequencies) gives d near zero with intervals containing zero; three tokenizer retraining replicates vary by a standard deviation of {sd8} at 8,000 and {sd16} at 16,000.
Repository, paper and report: the paper is the primary link.

EXTRA FACT FOR THE PAGE (computed for this page from the paper's own per-type file, NOT in the paper): if the word types are restricted to those whose held-out count is at least k, the d at 16,000 pieces changes sign from about k = 5 onward (positive at k = 10 and above, with a sweep from k = 1 to k = 100). The page reports this as a range-restriction effect that the paper does not analyse. Write the sentence so it says this plainly and does not claim the paper is wrong.

NUMBERS (use these placeholders only; the page fills each with the exact value):
{d16} single-draw d at 16,000 pieces, order 5 (value -0.0281)
{ci16} its 95% interval (value [-0.0303, -0.0259])
{d8} single-draw d at 8,000 pieces, order 5 (value -0.0139)
{ci8} its interval (value [-0.0162, -0.0116])
{d16_total} controlled-run total d, 16,000 (value -0.0271)
{d16_partial} controlled-run partial d, 16,000 (value -0.0188)
{d16_persym} controlled-run per-symbol d, 16,000 (value +0.0052)
{d8_total} controlled-run total d, 8,000 (value -0.0120)
{d8_partial} (value -0.0055)
{d8_persym} (value +0.0211)
{rep16_mean} mean of three replicate draws at 16,000 (value -0.0222)
{rep8_mean} mean of three replicate draws at 8,000 (value -0.0086)
{len_rho} length-only Spearman (value 0.101)
{nosub_rho} unsegmented whole-word reference (value 0.495)
{sd8} replicate standard deviation at 8,000 (value 0.001)
{sd16} at 16,000 (value 0.0004)
{r2_bpe8} R-squared, BPE piece count, 8,000 (value 0.250); {r2_uni8} unigram 8,000 (0.133); {r2_bpe16} BPE 16,000 (0.181); {r2_uni16} unigram 16,000 (0.088); {r2_len} word length only (0.042)
{k} minimum held-out count (runtime value); {n} number of word types (runtime); {d} d at runtime (runtime values, the page computes them)
{vocab} the vocabulary size chosen by the reader (runtime, "8,000" or "16,000"); {order} order (runtime); {subset} subset name (runtime); {stat} statistic name (runtime); {rho_bpe}, {rho_uni} correlations (runtime); {ci} interval (runtime); {thr} threshold (runtime); {count} a count (runtime)

KEYS TO RETURN

"title_note": one sentence under the page title saying what the page lets the reader do (operate the views on the study's real per-word results). Max 35 words.

"lede_q": the question, one sentence, plain language.
"lede_a": the answer in 2 to 3 sentences. Must use {d16} with its meaning (single draw, 16,000 pieces, unigram higher) and say that at 8,000 pieces the gap is {d8}, below the 0.02 threshold. Include {ci16}.
"lede_caveat": one sentence: the gap depends on the scoring method and the frequency range of the words included. Max 35 words.

"headline_title": heading for the headline view, 4 to 7 words.
"headline_q": the question this view answers, one sentence ending with a question mark.
"headline_takeaway_template": ONE sentence stating what the currently chosen estimates show. Use {vocab}, {stat_label} (runtime name of scoring variant), {d_list} (runtime list of values), and say the threshold of 0.02 in words. It must be true for any selection: say "unigram higher" only where the sign is negative, and say the threshold is reached only when |d| is above 0.02 and the interval excludes zero. Keep it under 45 words.

"headline_controls_legend": two short labels: "Vocabulary size" and "Scoring variant", plus "Total score", "Partial control (piece count and word length)", "Per-symbol score".

"stepper_title": heading, 4 to 6 words. "stepper_q": one sentence: what the stepper shows.
"stage_1": object with keys "title", "in", "do", "out", "why". Stage 1 is the input word: the held-out word type "1920s" with held-out count {count}. Keep it short.
"stage_2": segmentation. Facts: at 8,000 pieces BPE gives {bpe8_pieces} piece and unigram gives {uni8_pieces} pieces; at 16,000 pieces BPE gives {bpe16_pieces} and unigram {uni16_pieces}. The piece strings are not recorded in the run's file, so say only counts. Keys same as stage_1.
"stage_3": character model score. Facts: order-5 total log-probability at 8,000 pieces: BPE {bpe8_o5}, unigram {uni8_o5}; at 16,000: BPE {bpe16_o5}, unigram {uni16_o5}; reference with no boundary marker {nosub_o5}. These are natural log-probabilities (higher is less negative). Keys same.
"stage_4": rank correlation over all word types. Facts: at 8,000 pieces, order 5, across all {n} types: BPE {rho_bpe8_all} and unigram {rho_uni8_all}. Keys same.
"stage_5": the difference and the verdict. d = BPE minus unigram = {d8}, interval {ci8}, below the 0.02 threshold. Keys same.
"stepper_example_note": one sentence that says this one word is an illustration, not evidence: a single word's score ordering does not decide the correlation across all types.
"stepper_buttons": ["Previous stage", "Next stage"] and "stepper_live_prefix": "Stage" (the page prints "Stage n of 5: title").

"explore_title": heading "Explore the evidence".
"orders_title": heading for view A, 4 to 7 words. "orders_q": the question: does the gap hold across n-gram orders and frequency ranges? One sentence.
"orders_controls": labels: "Model order" (with options "Order 1", "Order 3", "Order 5"), "Vocabulary size", "Word types included" (options: "All word types", "Types seen at least twice", "Seen once or twice (at or below the median)", "Seen more than twice (above the median)"). Provide these as an object.
"orders_takeaway_template": one sentence using {vocab}, {order}, {subset}, {rho_bpe}, {rho_uni}, {d}, {ci}. It must say which tokenizer has the higher correlation, and whether the interval excludes zero. If the d is positive say BPE is higher. Max 45 words.
"orders_note": one sentence explaining the bars and the d value shown, incl. that the bars start at zero and that a negative d means unigram higher.

"items_title": heading for view B, 4 to 7 words. "items_q": the question: what does the segmentation do to one word? One sentence.
"items_note": one sentence stating the record set: a seeded random sample of 600 of the 129,438 word types (seed 0), and that the aggregate statistics elsewhere use the full set.
"items_controls": labels: "Search by word", "Sort by", options "Held-out count (high to low)", "Word (A to Z)", "Word length", "BPE minus unigram score (8,000)"; "Vocabulary size" (reuse), and a checkbox label "Only words where BPE scores higher" .
"items_detail_labels": object with keys "word", "held_out_count", "length", "pieces", "score", "tokenizer_bpe", "tokenizer_unigram", "before_after", "verdict_higher", "verdict_equal", "no_selection". The detail panel shows the input (word), the BPE output (pieces and score) and the unigram output (pieces and score) side by side. "verdict_higher" is a template with {tokenizer} (the one with the higher score) and {count} (held-out count) and "verdict_equal" is for a tie.
"items_takeaway_template": one sentence stating how many of the shown words have higher scores under BPE and under unigram, for the chosen vocabulary, using {bpe_n}, {uni_n}, {shown}. Max 40 words.

"mech_title": heading for view C, 4 to 7 words. "mech_q": one sentence: does piece count carry frequency information, and does it hold on both word populations?
"mech_controls": labels: "Statistic" options "Spearman correlation" and "Variance explained (R-squared)"; "Word population" options "Validation types (16,432)" and "Held-out types (129,438)"; "Vocabulary size" reuse.
"mech_takeaway_template": one sentence using {stat}, {population}, {vocab}, {bpe_v}, {uni_v} saying which tokenizer's piece count tracks log frequency more closely in that selection. Must say that on the held-out population the ordering reverses. Max 45 words.
"mech_note": one sentence: R-squared is only computed on the validation population; the held-out population reports Spearman only. Max 35 words.

"try_title": heading "Try it: what if". 
"k_title": heading for what-if A, 4 to 7 words. "k_q": the question: how does the frequency range of the word types change the gap? One sentence.
"k_controls": label "Minimum held-out count" (the slider), "Vocabulary size" reuse.
"k_takeaway_template": one sentence using {k}, {n}, {vocab}, {d}, {rho_bpe}, {rho_uni}. If the sign of d is negative, say unigram higher. If positive, say BPE higher. Max 45 words.
"k_note": two sentences. The sweep is computed for this page from the paper's per-type file (the values are not in the paper). With k = 1 the numbers match the paper's all-types values, and with k = 2 and k = 3 they match the below and above median splits. Max 60 words.

"thr_title": heading for what-if B, 4 to 7 words. "thr_q": the question: which recorded estimates clear a chosen threshold on |d|? One sentence.
"thr_controls": label "Threshold on |d|" (slider).
"thr_takeaway_template": one sentence using {thr} and {count} and {total}: "{count} of {total} recorded estimates clear a threshold of {thr}." may be adapted, but it must say the count of estimates where |d| is at least the threshold and the interval excludes zero. Max 40 words.
"thr_note": one sentence: the table lists each recorded estimate with its interval as the run wrote it; the verdict uses only those recorded numbers. Max 35 words.

"fail_title": heading "Where it fails" (view D). "fail_q": the question: where does the unigram advantage not hold for individual words? One sentence.
"fail_controls": label "Vocabulary size" reuse; and radio options "Words where BPE's score is higher", "Words where unigram's score is higher".
"fail_takeaway_template": one sentence using {vocab}, {group}, {count_group}, {median_count}, {share_once}. Say that the per-word score comparison and the correlation sign can disagree: at 16,000 pieces more single words score higher under BPE, while the rank correlation is higher for unigram. Max 50 words.
"fail_not_shown_title": heading "What the study does not show".
"fail_not_shown": list of 5 short bullets (strings), drawn from the limitations above: (1) one corpus and language; (2) no neural character model; (3) the 0.02 threshold is from the plan, not a power analysis; (4) the mechanism reverses on a second population and the cause is not isolated; (5) the difference depends on scoring: it reverses under per-symbol normalization and falls under partial control. Plus add (6): the discount sits at the top of its grid, and a wider grid did not pass its calibration check.

"tryit_intro": one sentence: the what-if views recompute from recorded numbers or from the per-word file; they do not run a new experiment.

"prov_title": heading "Data behind each view". "prov_intro": one sentence saying each view's data file is named beside it in this list.

"gloss_title": heading "Glossary".
"gloss": object with these keys and one-to-two sentence definitions drawn from the paper's own wording: "Byte pair encoding (BPE)", "Unigram tokenizer", "Piece", "Word type", "Boundary marker", "Character 5-gram model", "Kneser-Ney smoothing", "Spearman rank correlation", "d", "Bootstrap interval", "Pre-registered threshold", "Partial control", "Per-symbol score", "R-squared", "Absolute discount".

"links_title": heading "Links".
"skip": "Skip to main content".
"nav_label": "Page sections". Nav item labels: "The finding", "How it works", "Evidence", "Try it", "Where it fails", "Data and terms".
"section_finding": "The finding"; "section_how": "How it works"; "section_evidence": "Explore the evidence"; "section_try": "Try it"; "section_fail": "Where it fails"; "section_footer": "Data and terms".
"chart_alt_headline": one sentence alt text for the headline chart (describes what it draws).
"chart_alt_orders": alt text for view A chart. "chart_alt_mech": view C chart. "chart_alt_k": view what-if A chart. "chart_alt_fail": view D chart.

Return only the JSON object.
```

### [3] SYSTEM-USER prompt · 2026-12-22 11:56:27 UTC

```
The coordinator sent a message while you were working:
Revise only the key "k_note" in your JSON and return the full JSON object again with that one change. Replace the value with two sentences, no em dashes: "These values are computed from the paper's per-type file and do not appear in the paper. With k of one the numbers match the paper's all-types values, k of two matches the types seen at least twice, and k of three matches the seen-more-than-twice subset; at 16,000 pieces d is near zero at k of five and reverses sign from k of ten upward, a range-restriction effect the paper does not analyze." Keep every other key unchanged. Return only the JSON.

Address this before completing your current task.
```

### [4] SYSTEM-USER prompt · 2026-12-22 11:58:41 UTC

```
The coordinator sent a message while you were working:
Thanks, the text is accepted. I need a few more reader-facing labels routed through you. Return ONLY one JSON object with exactly these keys, same style rules as before (no em dashes, no banned words, numbers only as placeholders where stated):

"stage_labels": {"in": "...", "do": "...", "out": "...", "why": "..."} (short field headings for a stage: what goes in, what is done, what comes out, why)
"stepper_aria": "accessible name for the stage navigation, 3 to 5 words"
"terms_heading": "heading above the row of term buttons, 3 to 5 words"
"readout_hint": "one sentence telling the reader to point at, focus or tap a mark to read its record. Max 20 words."
"no_interval": "phrase shown where a run recorded no interval, 2 to 4 words"
"zero_label": "label for the zero line, 2 to 4 words, meaning no difference"
"threshold_label": "label for the dashed lines at plus and minus 0.02, 3 to 5 words"
"axis_d": "x-axis title for d, one line, say negative means unigram higher"
"axis_rho": "y-axis title for Spearman correlation with log held-out count"
"axis_r2": "axis title for variance explained in log held-out count (R-squared)"
"axis_count": "axis title for a count of word types"
"axis_k": "x-axis title: minimum held-out count (k)"
"bpe_name": "BPE" ; "unigram_name": "unigram" ; "stat_spearman": "Spearman correlation" ; "stat_r2": "R-squared"
"population_validation": "validation types (16,432)" ; "population_heldout": "held-out types (129,438)"
"table_headers": {"estimate": "...", "d": "...", "interval": "...", "clears": "...", "excludes": "..."} (clears: whether |d| reaches the threshold; excludes: whether the interval excludes zero)
"row_labels": {"single": "Single draw, seed 0", "controlled": "Controlled run, primary draw", "replicate": "Replicate draw", "total": "Total score", "partial": "Partial control", "persym": "Per-symbol score"}
"subset_table_headers": {"subset": "Word types", "n": "Types", "d": "d", "interval": "95% interval"}
"list_heading": "heading above the list of sampled words, 2 to 4 words"
"detail_heading": "heading above the selected word's detail panel, 2 to 3 words"
"search_placeholder": "placeholder text for the word search box, an example word only"
"words_shown": "label for the count of words currently listed, 2 to 3 words"
"group_bpe": "how to name the BPE group in a sentence, one or two words" ; "group_unigram": "how to name the unigram group in a sentence"
"bar_group_labels_note": "one sentence explaining the counts bars in the where-it-fails view. Max 30 words."
"prov_label": "short label placed before each data file name, 1 to 3 words"
"link_report": "label for the full research report button" ; "link_repo": "label for the code repository link"; "link_paper": "Read the paper (PDF)"
"not_applicable": "short phrase for a value that does not apply, 2 to 3 words"

Return only the JSON.

Address this before completing your current task.
```

### [5] SYSTEM-USER prompt · 2026-12-22 11:58:53 UTC

```
The coordinator sent a message while you were working:
Three corrections, then return the full JSON object again with all keys (same as before, with these three values changed; keep everything else exactly as you returned it):
1. "group_bpe" must be "BPE" and "group_unigram" must be "unigram" (they are used inside a sentence that already says "score higher under").
2. "bar_group_labels_note" must say: "Each bar counts all 129,438 held-out word types at the chosen vocabulary size where that tokenizer's total score is higher." Do not say sampled words there. Max 30 words.
3. Any other place where you described the failure bars as sampled: none should remain; the counts come from the full file.
Return only the JSON.

Address this before completing your current task.
```
