# gen_viz_1 — report_results

> Phase: `gen_paper_repo` · `gen_viz`
> Run: `gen_paper_repo_9e6d283d6882` — Subword tokenizer choice changes character n-gram frequency prediction
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_viz_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-22 10:05:23 UTC

```
<research_methodology>
Create figures that belong in a top-venue paper.

- Every figure needs a clear takeaway visible at a glance.
- Choose chart types that match the data relationship (comparisons, trends, correlations, distributions).
- Include uncertainty (error bars, confidence intervals) when showing experimental results.
- Keep it clean — no clutter, clear labels with units, readable at print size.
</research_methodology>

<safeguard_research_reporting>
When the research concerns bypassin... [truncated, 49080 chars total]
```

### [2] SKILL-INPUT — aii-concept-fig-gen · 2026-12-22 10:05:30 UTC

The agent loaded the **aii-concept-fig-gen** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-concept-fig-gen
description: "Generates and edits CONCEPT FIGURES — architecture and pipeline diagrams, flow charts, cover and hero artwork — with OpenAI GPT Image 2.6 Sunburst (the default tier, with a --quality dial), GPT Image and Gemini Nano Banana image models through OpenRouter, at 2K (or 1K) and a chosen aspect ratio and quality, in parallel batches. Use whenever a figure must be DRAWN because no dataset sits behind it, or an existing image needs editing from a text instruction. Triggers: concept figure, figure_type='concept', architecture diagram, pipeline diagram, flow chart, cover image, conceptual artwork, image generation, image editing, gpt image 2.6, sunburst, nano banana, gemini image. NOT for: anything with numbers behind it — bars, curves, heatmaps, confusion matrices, scaling laws — which an image model only approximates, so use aii-data-fig-gen; multi-round variant batches are amg-iter-image-gen-human; calling a TEXT model over OpenRouter is aii-openrouter-llms; displaying a file is amg-meta-computer-use (Mac apps)."
metadata:
  is_adrian_approved: true
  category: writing-and-figures
---

# Image Generation & Editing (nano_banana)

> **Not for data figures.** An image model approximates numbers: bars come
> back close to but not equal to their labels, and axis ticks do not divide
> evenly. Nothing downstream detects it. If the figure has numbers behind
> it, use `aii-data-fig-gen`, which renders them deterministically.

Generate images via OpenRouter's dedicated images API (`/api/v1/images`) through the ability server, on four paid tiers tried in order with automatic fallback, every one at the size the call names, 2K by default or 1K, never above 2K: `sunburst26` (`openai/gpt-image-2.6-sunburst`, GPT Image 2.6, default, quality `high`) → `gpt` (`openai/gpt-5.4-image-2`) → `pro` (`google/gemini-3-pro-image-preview`, Nano Banana Pro) → `flash` (`google/gemini-3.1-flash-image-preview`, Nano Banana 2, the safety net every tier ends on). The `OPENROUTER_API_KEY` lives on the ability server — this skill routes requests through `call_server()`. Inside an AI Inventor run the call still goes to the run's `OPENROUTER_BASE_URL` on the run's own key, so every image counts against the run's OpenRouter budget; past it, generation fails with a message starting "AI Inventor per-run OpenRouter budget".

## Setup

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-concept-fig-gen"
G="$SKILL_DIR/scripts/concept_fig_gen.py"
PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

## Generate Image

```bash
$PY $G --prompt "prompt describing the image" --output output.jpg --aspect-ratio 16:9
```

## Limits — 2K at most, 5 images a figure, 25 a run

Inside an AI Inventor run the metering proxy enforces these whatever this
script or the run's config asks:

- **2K at most.** A request above 2K (a `size` longest edge over 2048px, a
  `resolution` of `4K`) or Sunburst 2.5 (`openai/gpt-image-2.5-sunburst`,
  which renders only at 4K) is refused with `aii_image_size_refused`. 1K
  and 2K are both accepted.
- **At most 5 paid image calls per figure session** (one gen_viz dispatch)
  **and 25 per run, for at most 5 figures a run.** The next one is refused
  with `aii_image_cap_reached`.
  Generate at most 5 candidates for a figure, then pick the best of them.

Either refusal ends the whole tier chain at once: the script tries no other
model and exits with an error starting "STOPPED, no other image model
tried". Do not retry; use the best image you already have. Data figures
(`aii-data-fig-gen`) are not image calls and are never counted.

## Cost — check before you generate

Every OpenRouter image is paid, on free-backend runs too. Every tier draws
at the one size `--image-size` names, 2K (default) or 1K: the two OpenAI
tiers get an explicit pixel `size` with a longest edge of 2048px (2048x1152
at 16:9) or 1024px at 1K (1024x576), the two Gemini tiers `resolution: "2K"`
or `"1K"`.

| `--model` | ~Price at 2K | Falls back to |
|---|---|---|
| `sunburst26` | $0.043 (quality `high`) | `gpt`, `pro`, `flash` |
| `gpt` | $0.19 | `pro`, then `flash` |
| `pro` | $0.134 | `flash` |
| `flash` | $0.101 | none (it IS the fallback) |

1K has no rate of its own in the table: an unmeasured 1K price is the model's
2K price, its upper bound, so a 1K image is never priced as free.

`sunburst26` (`openai/gpt-image-2.6-sunburst`, the default) is $0.043 at 2K
and quality `high` an image, measured live 15 Dec 2026 at 16:9 in ~32 s; its other
`--quality` rungs at 2K are not measured, and cost reporting answers them
with the measured 4K price for that rung, an upper bound. Every call reports
its real charge back, so the table only ever stands in for a response that
carried no `usage` block.

**You do not normally choose this**: the pipeline sets it from the run's
`gen_paper_repo.gen_viz.image_model` config, `sunburst26` in every preset. A
call that exhausts its retries on one tier moves to the next one in the
chain, and every charge the provider reports is recorded — including one on
a response that came back priced and carrying no image, which is a refusal
(quota, moderation) rather than a blank a retry fills in. Such a response is
not asked for again at the same price, and the figure's failure still names
what the body said.

**The two OpenAI tiers ignore `resolution` outright** (verified live: they
return the same pixel dimensions whatever `resolution` tier is sent), so
this skill sends an explicit `size` (pixel width×height, derived from
`--aspect-ratio`, both dimensions rounded to the nearest multiple of 16 —
OpenRouter rejects anything else live with HTTP 400 "Width and height must
both be divisible by 16") plus a `quality` field: `sunburst26` the
`--quality` asked for (default `high`), `gpt` `high`. `--aspect-ratio`
itself is honoured directly by all four models. Edit mode (`--edit`) works
identically across all four tiers.

Read the words in the image back yourself. `success: true` means a valid JPEG of the
right size arrived — nothing reads the words in it.

## Edit Image

```bash
$PY $G --edit input.jpg --prompt "Make the background blue" --output edited.jpg
```

**Parameters:**
- `--prompt` / `-p` (required) — image description or edit instruction
- `--output` / `-o` (default: `./generated_image.jpg`) — output file path (always saved as `.jpg`; suffix is forced)
- `--edit` — path to source image for editing (omit for generation)
- `--aspect-ratio` (default: `16:9`) — valid: `1:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, `21:9`
- `--image-size` (default: `2K`) — resolution: `2K` or `1K`; every tier draws at the one size named, and nothing above 2K is accepted
- `--model` (default: `sunburst26`) — paid tier: `sunburst26` (`openai/gpt-image-2.6-sunburst`, GPT Image 2.6, $0.043/img at 2K high quality, quality via `--quality`, falls back to `gpt` then `pro` then `flash`), `gpt` (`openai/gpt-5.4-image-2`, ~$0.19/img, falls back to `pro` then `flash`), `pro` (Nano Banana Pro, ~$0.134/img, falls back to `flash`), or `flash` (Nano Banana 2, ~$0.101/img, cheapest, no further fallback). Normally set by the pipeline from `gen_paper_repo.gen_viz.image_model` (`sunburst26` in every preset).
- `--quality` (default: `high`) — sunburst26's render quality: `low`, `medium`, `high`, `xhigh` or `max`; the price follows the rung (table above, measured 15 Dec 2026 at 16:9). The other tiers keep their own pinned quality and ignore this flag. An invalid value is rejected before any backend call.
- `--style concept` — appends the paper's CONCEPT style: a top-venue Figure 1 for a
  single-column page 6.5 in wide, lettered panels with bold titles read left to right,
  the field's own objects instead of generic icons, thin grey panel frames, saturated
  colour that means one thing per colour, large labels, real text and numbers as given,
  no display formulas, the paper's typeface and the data figures' palette, the canvas
  filled edge to edge. Use it for every drawn paper figure. Without `--figure-style` the
  typeface is the house serif (Computer Modern style) and blue marks the method
- `--figure-style figure_style.json` — with `--style concept`, draws in the paper's
  figure style (see Figure style below): its typeface, serif or sans-serif, its role
  colours with the field's leading accent for the method, and its panel conventions
- `--style neurips` — appends the CHART style (axes, ticks, gridlines) for a plot
  drawn outside the paper pipeline; a paper's charts come from `aii-data-fig-gen`
- `--negative-prompt` — things to exclude from the image
- `--system` — system-level style instruction
- `--timeout` (default: `180`) — the WHOLE call's deadline, and therefore the
  retry budget. Each attempt gets the lesser of 180 s and whatever is left, and
  the loop will not start one it cannot finish: with 180 s and fast failures
  (a connection error, a 5xx) every attempt in the chain runs — up to twelve
  for the default `sunburst26` tier (3 attempts on each of sunburst26, gpt,
  pro, flash), nine for `gpt`, six for
  `pro`, three for `flash` — while on slow responses it stops and says how
  much budget was left rather than being cut off mid-request. Raise it if you
  want the full budget under slow responses — nine attempts of 180 s would
  need up to 1638 s.

## Print check (paper figures)

A paper prints a concept figure 6.5 inches wide; the image model drew it
thousands of pixels wide, where every label looks fine. After cropping, check
it the way the page shows it:

```bash
$PY "$SKILL_DIR/scripts/concept_print_check.py" fig1_v0.jpg --aspect 16:9
```

It fails a figure wider than 2.6:1 after the crop, or more than 15% wider than
the `--aspect` it was asked for (the drawing did not fill the canvas height),
then downscales it to 650 px wide and has a cheap vision model
(`anthropic/claude-sonnet-5.5`, about $0.003) list every label it cannot read
there, and every label printed under about 7 pt (capitals under about 7 px
tall at that width), readable or not. It writes `fig1_v0_print650.png` (read it back: it is what a reader
sees) and `fig1_v0.print_check.json`, the verdict the figure step reads, tied
to the image by its sha256. Exit 0 pass, 1 fail, 2 unchecked (no vision model
reachable, or a $0 run). `--no-vision` runs the aspect checks alone.

A legible figure can still be a sparse cartoon, so a paper figure is also
judged for MEANING AND STYLE against the field's own Figure 1s (see Domain
exemplars below):

```bash
$PY "$SKILL_DIR/scripts/concept_print_check.py" fig1_v0.jpg --aspect 16:9 \
  --style-note fig1_style_note.md \
  --reference exemplars/2412.07961/fig1_page.png --reference exemplars/2506.01939/fig1_page.png
```

The same model is shown up to three reference pages, the style note (your
notes on them, the claim the figure must show and its draft caption) and the
figure at 650 px, and fails it only for a blocking problem it names: a slogan
panel (a title over a generic icon or a lone word), no worked example, no real
number, far sparser than the references, a panel that does not show its own
claim, colours with no consistent meaning, flow drawn against the data (a
layer stack upside down, an arrow leaving or entering where the data does
not, input and output arrows in one colour side by side), or an arrow
crossing a label or brace. With `--figure-style figure_style.json` it also
fails labels set in the other typeface family than the paper's figure style
(serif where the style is sans-serif, or the reverse). Its answer sits under `style` in
the same verdict file and fails the figure like an unreadable label; the
figure step treats a verdict with no `style` entry as a check not run. Both
calls are booked to the run (about $0.02 together).

## Figure style (once per paper)

A paper's figures are drawn the way the top recent papers of its field draw
theirs, not in one house style: interpretability papers draw sans-serif
figures, a quantum-algorithms paper sets its figures in the serif of its
text. The paper draft step chooses the style ONCE, from the field's
best-cited recent papers:

```bash
$PY "$SKILL_DIR/scripts/figure_style.py" --field "mechanistic interpretability" \
  2403.19647 2406.04093 2408.05147 2211.00593 --out exemplars --write figure_style.json
```

It fetches each Figure 1 page as `fig1_exemplars.py` does (same `exemplars/`
folder), shows them to the vision model, which reports per page the
typeface family, accent colours, words and panel layout, and decides in
code: the majority family (a tie keeps serif), the house colour nearest the
field's leading accent for the method (grey stays the baseline, every colour
stays in the data figures' colourblind set), the word range from the median
words per figure, and one sentence of panel conventions. `figure_style.json`
is then the paper's: the pipeline hands it to every figure, a data figure
sets `"font_family": "DejaVu Sans"` when it is sans-serif, and a concept
figure passes `--figure-style figure_style.json` to `concept_fig_gen.py` and
to the print check. Without a vision model or a fetched page it writes the
house style with `"source": "default"` and exits 2. About $0.02.

## Domain exemplars (a paper's Figure 1)

Before drawing a paper's overview, look at how the top recent papers of its
field draw theirs: they draw the field's own objects on one real example,
print real numbers and give each colour one meaning, which no rule conveys as
well as two or three of them do.

```bash
$PY "$SKILL_DIR/scripts/fig1_exemplars.py" 2412.07961 2506.01939 2504.05228 --out exemplars
```

For each arXiv id it downloads the PDF, finds the page whose text carries the
"Figure 1" caption (pages 1 to 4) and renders it to
`exemplars/<id>/fig1_page.png`. Read each page back and keep the two or three
whose Figure 1 is an overview (a pipeline, a worked example, a concept beside
a result); a pure results chart is no model, so fetch the next candidate. The
ids come from the paper's own bibliography (the draft names them after "Style
references:" in the Figure 1 spec) or one web search such as
`<field keywords> arXiv 2025 ICLR OR NeurIPS OR ICML`. The ids run in
parallel, each download and render has a timeout, the call returns at
`--deadline` seconds (150 by default) with what it has, and a page fetched
before is reused. Nothing in it is paid. It needs poppler's `pdftotext` and
`pdftoppm`. Write 3 to 5 lines of notes per kept page (layout, roughly how
many words, the real objects and numbers it shows, what its colours mean) into
the style note, then adapt the closest one to the paper's own objects and
numbers: never copy an exemplar's content.

## Parallel Batch Generation

Use GNU `parallel` for multiple images:

```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-concept-fig-gen"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
export G="$SKILL_DIR/scripts/concept_fig_gen.py"
parallel -j 5 -k --group --will-cite 'eval {}' ::: \
  "\$PY \$G -p \"prompt 1\" -o output_1.jpg --aspect-ratio 21:9" \
  "\$PY \$G -p \"prompt 2\" -o output_2.jpg --aspect-ratio 16:9" \
  "\$PY \$G -p \"prompt 3\" -o output_3.jpg --aspect-ratio 1:1"
```

## Preview

Do **NOT** open generated images in a GUI viewer (`loupe`, `xdg-open`, `eog`,
etc.). This skill is for automated / headless generation (e.g. pipeline figure
steps), and popping image windows clutters the user's desktop. Inspect images
programmatically if needed (read the file, check the returned JSON), not by
opening a viewer.

For interactive, human-curated review of multiple figure variants — where the
user wants to arrow-navigate batches in `loupe` — use the
`amg-iter-image-gen-human` skill instead; loupe-driven review is its job, not
this one's.

## Features

- **Model**: default `openai/gpt-image-2.6-sunburst` (`--model sunburst26`, quality `high` at 2K, $0.043/image measured); `--model gpt` selects `openai/gpt-5.4-image-2`; `--model pro` selects `gemini-3-pro-image-preview` (Nano Banana Pro); `--model flash` selects `gemini-3.1-flash-image-preview` (Nano Banana 2). Each tier that exhausts its retries falls back to the next one down the chain (sunburst26 → gpt → pro → flash)
- **Auth**: API key on ability server (routed via `call_server()`)
- **Retries**: 3 attempts with exponential backoff per tier, then the next tier in the chain — as far as `--timeout` allows, since it is the deadline for the whole call
- **Edit mode**: Edit existing images with text instructions
- **Parallel**: GNU `parallel` with `-j 5` for batch generation
- **Headless**: never auto-opens a viewer (use `amg-iter-image-gen-human` for human review)

## Prompting Tips

- Name every element and where it sits — boxes, arrows, groupings, labels.
  The model places what you describe and invents what you leave out
- **Put the labels in their own closing sentence**, not inline in the sentence
  that describes the layout. "…three boxes joined by arrows. The boxes read
  Tokenizer, Transformer, Classifier." rendered all three words correctly;
  "…three labelled boxes left to right, Encoder, Router, Decoder, joined by
  arrows…" rendered `Enc:der`. Four out of four runs that stated the labels
  as a separate final sentence spelled every one of them right, including the
  same words the inline phrasing had corrupted. Word length was not the
  driver — `Transformer` and `Classifier` both came out clean
- Specify colors, fonts, layout, and what to exclude
- Use `--style concept` for a paper's drawn figure, with `--figure-style
  figure_style.json` when the paper has one. It sets the paper's typeface (the
  house serif, Computer Modern style, unless the figure style says sans-serif),
  pins the figure to the same colours every DATA figure in the paper uses — seaborn's
  `colorblind` — and tells the model not to let red-versus-green be the only
  difference between two elements, which is the one pairing that carries no
  meaning for about 8% of male readers
- Be detailed about LAYOUT and exact about TEXT: where each panel, object and
  arrow sits, its shape and colour, and the exact text, tokens and numbers it
  shows. A paper's concept figure prints 6.5 in wide and holds 2 to 4 lettered
  panels read left to right, about 80 to 120 words, mostly the paper's own text
  (a real prompt, the decisive tokens, a one-line code snippet), and labels of
  at most about eight words. Never ask for small text or generous white space:
  ask for large labels and a filled canvas
- Draw the field's own objects — token strips, code lines, layer stacks,
  probability bars, sampling trees, a small result thumbnail — never a generic
  icon (a gear, a brain, a thermometer, a question mark) and never a slogan
  panel, a title over an icon or a lone word
- **Draw the flow the way the data runs.** A model's layer stack has its
  input tokens at the BOTTOM, block 1 lowest and the last block highest, and
  its output leaving from the TOP (or the whole figure runs left to right);
  never a stack labelled "Layer 1" at the top while its input enters below.
  Drop per-layer labels rather than flip them: one side label ("Qwen3-8B, 36
  blocks") and a ⋮ for the hidden blocks. Every arrow starts where its data
  comes from and ends where it goes: an intervention applied at every block
  enters the whole column from the side, spanning all blocks; the next token
  leaves from the top of the position that predicts it. Input and output
  arrows get different colours, and never start side by side. Say each
  arrow's start, end and colour in the prompt, then check them on the image
- **Arrows never cross labels or braces.** Say in the prompt which side of
  each label, brace or box an arrow passes, or put the label where no arrow
  runs (a fork arrow through a brace label failed an independent review). Keep
  every label clear of the panel frame
- **Nothing under about 7 pt at print width.** The page prints the figure 6.5
  in wide: 7 pt is a capital letter about 7 px tall in the 650 px preview, or
  about 40 px in a 3840 px render. Small text comes from too many labels, so
  cut them before shrinking any: no per-layer or per-row labels, axis ticks
  only at the ends, one short side label
- Real numbers belong in an overview — the headline result, a k, a
  temperature, a count — each stated explicitly in the prompt and read back
  off the image to check it survived. If the figure is mostly numbers, it is a
  data figure: stop and use `aii-data-fig-gen`, which renders them instead of
  approximating them
- Every tier renders at 2K or 1K as the run names it, never more; for a cheap draft use `--quality low`

## Figure type templates

An image model draws what you name and invents what you leave out, so the
prompt for each kind of concept figure has a different set of things it
cannot omit. Each entry below names the kind, its usual aspect ratio and those
things; start from the one that matches and add the specifics.

- **Paper overview, Figure 1** (`16:9`) — the closest exemplar's template
  (see Domain exemplars): a left-to-right strip on one real example (input,
  then the method's steps, then the outcomes), a problem | solution or
  baseline | ours pair, or lettered panels going from a real artefact to the
  method to a small real result; the worked example's exact text and numbers;
  the headline number; what each colour means.
- **Architecture / pipeline diagram** (`16:9`, never wider than 2:1 in a
  paper) — every stage in order, left to right, drawn as the object it handles
  (a code file, a token strip, a layer stack); what flows along each arrow and which way it points; which stages are
  yours vs. baseline or off-the-shelf; where the boundary of the system sits.
- **Flow chart** (`16:9`) — each decision point and both of its
  outcomes; where a branch rejoins; the start and the terminal states; that
  arrows are labelled, not bare.
- **Side-by-side comparison** (`16:9`) — what the two panels are, in which
  order; that both use the SAME visual vocabulary so only the difference
  differs; a caption strip or heading per panel.
- **Conceptual artwork / cover** (`1:1`, `16:9`) — the single idea in one
  sentence; the metaphor and what maps to what; that no text appears unless you
  asked for it, since invented labels are the usual failure.

A well-scoped paper overview, as a model of the scale: the Figure 1 of
Forking Paths in Neural Text Generation (ICLR 2025), described the way a
prompt would ask for it: *"One wide strip read left to right on white. A grey
rounded box 'Initial Prompt' holds the real question 'Who is the current
British head of state? Let's think step by step.' A brown 'Base Path' line
carries the generated answer 'First, we know that the current year is 2024.
We also know that Queen Elizabeth was ...', with its forking tokens as small
red chips ('2024' against '2021', 'that' against 'who', 'was' against 'is')
and green 'Alternate Paths' curving off at each. On the right each path ends
in its 'Outcome': 'Queen Elizabeth II' and 'Keir Starmer' in pink, 'King
Charles III' in cyan. Brown means the base path, green an alternate, red the
forking token."* Real model text and real tokens, about 50 words, every
colour one meaning, no icons. A paper's own overview adds its headline number.
Never a row of slogan titles over a thermometer, a gear and a question mark.

Two things every entry shares: pass `--style concept` (it carries the paper's
typeface, palette and sizing), and read the image back to check that nothing was
invented — a stage that is not in your pipeline, an arrow that runs the wrong
way, a label you never wrote.

Reading it back is not optional, and re-running is a real fix. The same prompt
sent twice gave a correct three-box chain once and, the other time, four boxes
with `Encoder` in two of them and an arrow pointing at nothing — identical
text, different diagram. So a structure you cannot check by looking is a
structure you do not have; when it comes back wrong, generate it again rather
than editing the prompt, because the prompt was not what failed.

## Aspect Ratios

Pick by shape, not by venue. `--help` lists all ten; these are the ones a
paper figure normally wants.

| Ratio | Use Case |
|-------|----------|
| `16:9` | Wide: every paper concept figure (2 to 4 panels) |
| `21:9` | Ultra-wide: never a paper figure (labels too small) |
| `4:3`, `3:2`, `5:4` | Standard — one diagram with room around it |
| `1:1` | Square — a symmetric diagram, a cover image |
| `9:16`, `3:4`, `2:3`, `4:5` | Vertical — a stacked flow or poster |

**If the ability server is not running**, nothing needs doing: the CLI already
falls back to running the same function in-process, so `concept_fig_gen.py`
works standalone. Verified — with no server reachable it still reports its
own errors ("OPENROUTER_API_KEY not set")
rather than a connection failure.

What it needs is the deps. If the import fails, install them INTO THE VENV
`$PY` names above — creating a `.venv` in whatever directory you happen to be
standing in leaves `$PY` pointing at the same broken interpreter:
```bash
CLIENT_VENV="$SKILL_DIR/../.ability_client_venv"
uv venv "$CLIENT_VENV" --python=3.12          # only if it is not there yet
uv pip install --python="$CLIENT_VENV/bin/python" \
  -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [3] SYSTEM-USER prompt · 2026-12-22 10:06:56 UTC

```
[Image: original 2048x1152, displayed at 2000x1125. Multiply coordinates by 1.02 to map to original image.]
```

### [4] SYSTEM-USER prompt · 2026-12-22 10:08:10 UTC

```
[Image: original 2048x1152, displayed at 2000x1125. Multiply coordinates by 1.02 to map to original image.]
```

### [5] SYSTEM-USER prompt · 2026-12-22 10:08:59 UTC

```
[Image: original 2048x1152, displayed at 2000x1125. Multiply coordinates by 1.02 to map to original image.]
```

### [6] SYSTEM-USER prompt · 2026-12-22 10:09:47 UTC

```
[Image: original 2048x1152, displayed at 2000x1125. Multiply coordinates by 1.02 to map to original image.]
```

### [7] SYSTEM-USER prompt · 2026-12-22 10:10:35 UTC

```
[Image: original 2048x1152, displayed at 2000x1125. Multiply coordinates by 1.02 to map to original image.]
```

### [8] SYSTEM-USER prompt · 2026-12-22 10:11:15 UTC

```
You write reader-facing prose for a paper figure. Work in /work/work/run_FILo7TdY4m0F/4_gen_paper_repo/_3_gen_viz/gen_viz_1 . Return three labelled blocks in your reply (TITLE, SUMMARY, CAPTION) and also write README.md into that folder.

FACTS about the figure fig1_v0.jpg (final image, 3 lettered panels, left to right, no overall title):
- Panel (a) "Tokenizer segmentation": the word "uncomfortable" shown as an illustration of BPE vs unigram splitting it at different boundaries. Important: this is illustrative only; the run's output files do not store these piece strings, so the figure makes no piece-count claim. Do not describe piece counts.
- Panel (b) "Character 5-gram scoring": two character streams (BPE stream, Unigram stream) with a 5-character window and an arrow to "score". The per-word score values are NOT shown, because no output file holds them.
- Panel (c) "Spearman correlation with held-out frequency": grouped bars of Spearman rho between a character 5-gram Kneser-Ney model's word score and held-out word frequency, all word types, order 5. 8k vocab: BPE 0.437, unigram 0.451. 16k vocab: BPE 0.457, unigram 0.485. Bracket labelled d = -0.028 (BPE minus unigram, 16k, single data draw; bootstrap CI -0.030 to -0.026). Under the chart: mean d = -0.022 across 3 draws (a separate run; per-draw gaps -0.0214, -0.0225, -0.0226; 8k mean -0.0086). Bars are single-draw point values, no error bars drawn.
- Colours: blue = BPE, amber = unigram, grey = frames and axes only.
- Text: Unigram has the higher rho at both vocabulary sizes. Negative d means unigram correlates better. Lower-case word types of WikiText-103 English; a 20M-character language-model sample.
- Known limitation of the figure: the print check flagged that small labels (panel (b) cell letters, chart tick and category labels) are hard to read at 6.5 inches; the figure is delivered anyway.

WHAT TO WRITE:
1. TITLE: plain, 4 to 8 words, jargon-light, e.g. about how the tokenizer changes word-frequency prediction. No colon-subtitles, no "Figure".
2. SUMMARY: 500 to 1200 characters, what the figure shows, its three panels, colours, the result and the honest limits (panel (a) is illustrative, panel (b) shows no score values, the d = -0.028 bracket is one draw while -0.022 is a three-draw mean, legibility flag).
3. CAPTION: AT MOST 60 words. One sentence on what it shows and argues, then only what a reader cannot see: colour meaning (blue BPE, amber unigram), that bars are single-draw values, the sample (all word types of the held-out vocabulary, order-5 character model). Do not re-list axes or panels. State no number the figure does not carry. Keep it LaTeX-ready plain text, no markdown.
4. README.md in the folder: a GitHub-style README for this folder. Sections: what was done (figure only, built from the run's results), the layout with a line per important file (fig1_v0.jpg = deliverable; fig1_all/ = five candidate renders, reference only; exemplars/ = two reference Figure 1 pages from arXiv 2004.03720 and 1508.07909; fig1_style_note.md; figure_style.json; fig1_v0_print650.png = what the page shows; fig1_v0.print_check.json = print-check verdict, which FAILED on legibility), how it was made (concept_fig_gen.py, sunburst26, 2K, five attempts), and a "Restoring removed files" section stating that nothing was deleted and nothing needs restoring. Also mention that the figure's numbers come from results in the iteration 1 experiment 1 output (results/method_out.json) and iteration 2 experiment 5 (results/aggregate.json, report.md), by their paths inside those run folders.

RULES: plain sentences, no hype, no em-dash overuse. Do not add numbers beyond those above. Do not mention any e-mail or personal detail.
```

### [9] SYSTEM-USER prompt · 2026-12-22 10:11:29 UTC

```
[Image: original 2048x1057, displayed at 2000x1032. Multiply coordinates by 1.02 to map to original image.]
```
