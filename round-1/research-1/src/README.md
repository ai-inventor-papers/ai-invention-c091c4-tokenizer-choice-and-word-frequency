# Literature survey: tokenizer choice and word frequency prediction

This directory holds the output of a literature survey asking whether any prior work has measured the Spearman rank correlation between a character n-gram per-word score and held-out English word frequency under both Byte Pair Encoding and unigram tokenization at matched vocabulary size.

## File layout

- `research_out.json` -- structured output fields (title, summary, answer, card fields)
- `research_report.md` -- novelty map table, norms sheet, and verdict paragraph
- `reproducibility.md` -- search queries, tool details, fetch failures, and retracing instructions
- `.aii/manifest.yaml` -- artifact manifest

## How to reproduce

Follow the eight searches listed in `reproducibility.md` using a standard web search tool. Fetch the HTML versions of each matched paper from arxiv.org/html/ and check for the terms listed in that file. The survey date was 2026-12-21.

## Storage

There are no heavy files and nothing to restore.
