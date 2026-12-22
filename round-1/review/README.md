# Review report folder

This folder holds an audit of an internal research report. The audited report is a lab-notebook record of a study on whether BPE versus unigram subword tokenization changes how well a character 5-gram predicts WikiText-103 word frequency. The report also includes a piece-count probe and a literature survey. The audit recomputed headline numbers from the artifact folders under `gen_art/` and they matched.

Layout:

- `.terminal_claude_agent_struct_out.json` contains the structured audit output, including numeric scores, per-section critiques, and an artifact ranking.
- `.aii/manifest.yaml` lists no heavy paths. No large data files are stored here and no restore steps are needed.
- `README.md` is this file.

To read the audit, open the JSON file and look for the top-level keys `scores`, `critiques`, and `artifact_ranking`. Each critique entry names the section it addresses and gives a plain-text assessment.
