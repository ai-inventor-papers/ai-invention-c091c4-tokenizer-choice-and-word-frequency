# Iteration 1 research report

## What this is

This is the internal research report for iteration 1 of a run asking how the choice between BPE and unigram subword tokenization changes the Spearman correlation between a character 5-gram's per-word score and held-out word frequency on WikiText-103. The experimental results live in the artifact workspaces (art_5WvPJKPSLobZ, art_YgcIXIsN6vAr, art_oRcl-JToH50F), not in this folder. This folder holds the report text, figures, tables, bibliography and supporting scripts.

## Layout

- `paper_draft.md` — the report
- `figures/` — two forest-plot specs and their rendered charts (fig1_v0 and fig2_v0, PNG and PDF)
- `scripts/make_fig_specs.py` — builds the figure specs from the artifacts' output JSON
- `scripts/make_tables.py` — emits every table from the artifacts' output JSON
- `scripts/tables_iter1.md` — the generated tables
- `references.bib` and `references.json` — bibliography, written by the citation tools
- `domain_vocabulary.json` and `domain_corpus/` — field vocabulary built from six papers
- `domain_terms.json` — 51 field terms checked against those papers
- `style_exemplars.md` — verbatim passages used as style exemplars
- `field_extras.json` — empty
- `reader_terms.json` — no reader named in the request
- `.aii/manifest.yaml` — no heavy paths

## How to run

Build figures (the renderer is `scripts/chart_gen.py` in the aii-data-fig-gen skill):

    python3 scripts/make_fig_specs.py
    python3 chart_gen.py --spec figures/fig1_spec.json --out figures/fig1_v0
    python3 chart_gen.py --spec figures/fig2_spec.json --out figures/fig2_v0

Build tables:

    python3 scripts/make_tables.py

Both scripts read the artifact output files from fixed paths on the run's volume, so they run only on that volume.

## Restoring removed files

No file in this folder is marked for deletion. Nothing needs restoring.
