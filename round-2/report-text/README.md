# Subword tokenizer choice and character n-gram prediction of word frequency

This module holds the lab-notebook report for a research run asking whether the choice between BPE and unigram subword tokenization changes the Spearman correlation between a character 5-gram's per-word score and held-out English word frequency. Five experiments were run across two iterations. The total-score gap at 16,000 pieces is negative (unigram ahead, d from -0.021 to -0.028) in every run. At 8,000 pieces the gap is below the 0.02 threshold in every run. The gap reverses sign under per-symbol normalization and falls to or below 0.02 under partial control for piece count and word length.

## Layout

- `paper_draft.md` -- the report, covering framing, iteration 1 (experiments 1 and 2), iteration 2 (experiments 3, 4 and 5 plus recovered iteration-1 outputs), the closing summary and the reference list.
- `references.bib` -- BibTeX entries for all cited works.
- `references.json` -- machine-readable bibliography with DOIs and source metadata.
- `figures/fig3_v0.png` -- experiment 5 bar chart of mean d by score variant and vocabulary size.
- `figures/fig4_v0.png` -- piece-count R squared comparison across experiment 2 and experiment 3 populations.
- `figures/*_spec.json` -- Vega-Lite or similar specifications for each figure.
- `style_exemplars.md` -- sentence-level style exemplars drawn from papers in the field.
- `domain_terms.json` -- vocabulary list for the field's standard terms.
- `domain_vocabulary.json` -- extended vocabulary reference.
- `domain_corpus/` -- full-text PDFs and extracts of the cited field papers.
- `field_extras.json` -- supplementary field metadata.
- `reader_terms.json` -- reader-facing term definitions.

## How to run

The experiments are in the artifact folders referenced by the report (experiment 1 through experiment 5). The report itself is built from `paper_draft.md` and requires no compilation step.

## Restoring removed files

Nothing in this workspace is marked for deletion and no restore is needed.
