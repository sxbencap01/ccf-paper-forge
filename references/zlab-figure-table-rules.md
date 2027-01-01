# Dual-Track Figure, Plot & Table Standards (Track B Default + Track A Switchable)

Combines **CCFA-Skills (`ccf-visual-composer`) / `paperbanana` / `edit-banana`** with **Princeton ZLab (`figure-guide`)** visual rigor.

## Core Principle (Applies to ALL Tracks)
> A reader skimming only the core figures and tables (at most glancing at captions) must grasp your primary claims and conclusions without hunting through body text.

---

## Conceptual, Method & Architecture Diagrams

### Track B (DEFAULT): Three-Stage Visual Generation + Optional Editable Decomposition
Use by default for Method Overview, Architecture Diagrams, System Pipelines, and Teaser Figures:

1. **Stage 1 — Scientific Prompt Formulation (Prompt `P`)**:
   - Read the actual Method text, caption, and target venue slot first.
   - Distinguish **implemented computation** (inputs, tensors, operators, losses, outputs) from conceptual motivation. Never invent modules missing from the method.
   - Keep **one core message per figure**: put the key idea in the main diagram and move secondary sub-pipelines to later figures or Appendix (avoid overcrowded multi-row, rainbow-boxed diagrams).
   - Specify clean typography (Arial/Helvetica default), high contrast, restrained semantic palette (2–4 chromatic roles + 8–15% tint group fills from `ccfa_*` / `okabe_ito` in [palette-and-accessibility.md](palette-and-accessibility.md) with **explicit HEX codes** in prompt `P`), and concise labels/math symbols.
2. **Stage 2 — Draft Generation (`G0`)**:
   - Invoke `ccf-visual-composer` (via host image generation) or `paperbanana` (when image-generation API quota is configured) with `P` and curated top-venue reference images (e.g., ICCV/CVPR/NeurIPS exemplars).
3. **Stage 3 — Targeted Refinement (`G1`) & Optional Vector Edit**:
   - Inspect `G0` at final publication scale. Run one focused refinement pass (`G1`) using the same `P` + concrete defect list (fix clipped text, misaligned arrows, wrong math notation, uneven spacing) while locking accepted topology.
   - If fine manual editing of labels, LaTeX math, or connectors is required, decompose `G1` using **`edit-banana`** (`python main.py -i G1.png -o out_dir`) to obtain an editable `.drawio.xml`.

### Track A (SWITCHABLE): ZLab Minimalist Vector (HTML/CSS → Vector PDF or Python/PPT)
Activate when the user explicitly requests "Track A", "纯矢量极简风", "Kaiming/MAE/DyT 风格", or "HTML 转矢量 PDF":

- **Font**: Pure **Arial** (or Helvetica) sans-serif throughout; avoid serif fonts in diagrams.
- **Line & Color Craft**: Pure black text, thin crisp black borders, sharp black thin arrows filling box gaps (no long awkward gaps); avoid bolding whole label classes; replace redundant divider lines with light solid background blocks + white gaps; dark-fill + white-text option (DyT style) is encouraged.
- **Anti-AI-HTML Guardrail**: Never produce typical "AI web-card" HTML diagrams (all-caps headers, heavy drop shadows, washed-out gray text/arrows/borders, excessive bolding).
- **Layout Exploration**: Render **3–4 distinct layout candidates side by side** in one HTML page, let the user select the strongest structure, then print to **vector PDF** via Chrome (never HTML → PNG → PDF) and trim whitespace with `pdfcrop`.

---

## Quantitative Plots (Always Code-Rendered Vector PDF)

Never generate data/ablation plots with image-generation models. Always render via Python (`matplotlib`/`seaborn`) or R (`academic-figure-skill` / `polish-sci-figures`) using `templates/zlab_plot_style.py`:

- **Font & Readability**: `Arial` / `Helvetica`, `pdf.fonttype = 42`. Tick/label/legend/title font sizes (`8–9.5 pt` at `3.25 in` single-column width) must closely match the LaTeX caption size when viewed at **100% PDF zoom**.
- **Geometry**: Line/scatter plots should be **slightly wide rectangles** (e.g., `3.25 × 2.1 in`), not squares or tall rectangles. Bar charts use crisp rectangular bars (no rounded corners).
- **Axes & Grid**: Always set **clean, round manual Y-axis ticks** (e.g., `55, 60, 65, 70, 75, 80`—never matplotlib auto-ticks like `30.3, 71.1, 96.9`). Add a subtle dashed background grid (`ls='--'`, `lw=0.6`, `color='#b0b0b0'`).
- **Palette & Accessibility**: Follow [palette-and-accessibility.md](palette-and-accessibility.md) and audit via `scripts/palette_tool.py --audit <palette>`. Default to `okabe_ito` (CVD-safe), `cns` (6/12-color), or `zlab` (`#1b76d2`, `#dc8969`, `#483e8c`); ban `jet`/`rainbow`/`tab10`/`Set1` raw defaults; lock entity→color mappings across every panel and pair color with markers/line styles. Heatmaps must avoid red-green, share explicit limits/center across comparisons, and mark `NaN` distinctly from zero.
- **Export**: Vector **PDF** with `bbox_inches='tight', pad_inches=0.01` (or `pdfcrop`). Only true raster samples (microscopy, photos, generation grids) use high-res PNG/JPG.

---

## Tables (MAE / Kaiming He LaTeX Standard)

Use `templates/mae_zlab_macros.tex`:
- **Zero vertical lines** (`|`) anywhere in the table.
- Generous vertical padding (`\tablestyle{4pt}{1.1}`) and thick top/mid/bottom rules (`\shline`, 1pt).
- Equal-width centered numeric columns (`x{54}`) with column headers centered directly above numbers.
- **Bold only the single best value per column**—never bold entire rows or headers.
- Include concrete qualitative examples / generation samples for data or vision-generation papers, and concise PyTorch/pseudocode blocks for core algorithms.

---

## Captions, Page Layout & Visual Rhythm

- **Captions**: Detailed and self-contained for all key figures/tables (never a half-line stub for a main result); 1–2pt smaller than body text (`\captionsetup{font=footnotesize}`); placed below figures and tables (unless venue style mandates table-top); check figure↔caption and caption↔text vertical spacing manually.
- **Placement & Alignment**:
  - Core message figures take **full width** (one concept per row; never squeeze an unrelated ablation beside a hero figure).
  - Figures/tables sit **within half a page** of their first text reference (especially from Experiments onward); every figure/table must be referenced at least once.
  - Side-by-side figures must center the inter-figure gap relative to the page (do not let a left Y-axis label shift visual center rightward) and align vertical centers + caption baselines.
- **Rhythm & Variety**: Mix figure types (method schematic, qualitative samples, line/bar plots, heatmaps, varied table sizes); interleave figures and tables rather than dumping all tables together; avoid 2 consecutive text-only pages.
