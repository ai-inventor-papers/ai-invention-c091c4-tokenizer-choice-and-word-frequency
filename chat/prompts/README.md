# Prompts

Complete, auto-generated record of **every prompt the AI Inventor system gave each agent** across this run — generated at repository-upload time so it captures all steps. For the full conversation (assistant turns, thinking, tool calls and results) see the sibling `../messages/` folder.

- Run: `gen_paper_repo_9e6d283d6882` — Subword tokenizer choice changes character n-gram frequency prediction

Each prompt is labelled by type and timestamped, with its full untruncated body:

- **SYSTEM-USER** — the pipeline-generated role/instruction prompt placed in the user slot.
- **HUMAN-USER** — the task / human-typed message into the agent stream.
- **SKILL-INPUT** — a skill the agent loaded; its `SKILL.md` instructions, verbatim.

Layout mirrors the run's module tree: one folder per high-level phase, a `round_N/` per iteration where the phase iterates, then each module — a single-task module is one `.md` file, a parallel module (gen_plan / gen_art / gen_viz / gen_demo_art) is a folder with one `.md` per task.

## Index

- **1. report_results** — `gen_paper_repo`
  - `1_gen_viz/` — 8 task(s)
    - `chat/prompts/1_report_results/1_gen_viz/gen_viz_1.md` — 9 prompts
    - `chat/prompts/1_report_results/1_gen_viz/gen_viz_2.md` — 2 prompts
    - `chat/prompts/1_report_results/1_gen_viz/gen_viz_3.md` — 2 prompts
    - `chat/prompts/1_report_results/1_gen_viz/gen_viz_4.md` — 3 prompts
    - `chat/prompts/1_report_results/1_gen_viz/gen_viz_report_1.md` — 2 prompts
    - `chat/prompts/1_report_results/1_gen_viz/gen_viz_report_2.md` — 2 prompts
    - `chat/prompts/1_report_results/1_gen_viz/gen_viz_report_3.md` — 3 prompts
    - `chat/prompts/1_report_results/1_gen_viz/gen_viz_report_4.md` — 2 prompts
  - `2_gen_demo_art/` — 5 task(s)
    - `chat/prompts/1_report_results/2_gen_demo_art/gen_demo_art_experiment_1.md` — 6 prompts
    - `chat/prompts/1_report_results/2_gen_demo_art/gen_demo_art_experiment_2.md` — 4 prompts
    - `chat/prompts/1_report_results/2_gen_demo_art/gen_demo_art_experiment_3.md` — 5 prompts
    - `chat/prompts/1_report_results/2_gen_demo_art/gen_demo_art_experiment_4.md` — 11 prompts
    - `chat/prompts/1_report_results/2_gen_demo_art/gen_demo_art_experiment_5.md` — 6 prompts
  - `3_gen_full_paper/` — 3 task(s)
    - `chat/prompts/1_report_results/3_gen_full_paper/gen_full_paper.md` — 11 prompts
    - `chat/prompts/1_report_results/3_gen_full_paper/gen_paper_site.md` — 5 prompts
    - `chat/prompts/1_report_results/3_gen_full_paper/gen_report_doc.md` — 5 prompts
  - `chat/prompts/1_report_results/4_gen_html_demo.md` — 5 prompts
  - `chat/prompts/1_report_results/5_final_review.md` — 10 prompts
