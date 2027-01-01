---
name: ccf-paper-forge
description: >-
  End-to-end CCF-A top-conference (CVPR, NeurIPS, ICML, ICLR, ACL, AAAI, TPAMI) research
  lifecycle skill combining the CCFA-Skills specialist family with Princeton ZLab's writing,
  figure/table, and 6-phase exhaustive paper-checking standards. Covers topic ideation,
  conflict-driven framing, experiment design, LaTeX drafting/polishing, dual-track figure
  production (default Track B: CCFA three-stage visual generation + PaperBanana/Edit-Banana;
  switchable Track A: ZLab minimalist vector), deterministic TeX/Bib pre-submission audit,
  rebuttal, and open-source dissemination. Use when the user asks for CCF 顶会选题写作全流程,
  顶会论文从选题到投稿, ZLab+CCFA 融合工作流, or 顶会终稿穷举质检.
---

# CCF Paper Forge (CCF 顶会全流程锻造工坊)

An integrated, stage-gated workflow for CCF-A computer science & AI venues (CVPR, ICCV, NeurIPS, ICML, ICLR, ACL, AAAI, IEEE TPAMI). It fuses:

- **CCFA-Skills (18 specialists)** for upstream ideation, literature discovery, experiment engineering, full-manuscript drafting, Track B visual composition, venue-specific policy compliance, and rebuttal.
- **Princeton ZLab Guides (`writing-guide`, `figure-guide`, `ai-paper-checking`)** for razor-sharp top-venue writing rules, MAE table/plot craft, and a zero-sampling 6-phase pre-submission audit engine.

## Shared Preflight & Workspace Hygiene

1. Whenever delegating to any `ccf-*` specialist, keep `ccf-humanization` first and `ccf-common` second active once per task (do not duplicate preflight reports).
2. Keep one stable task folder (default `ccfa-workfiles/<purpose>/<artifact-id>/`) or the user's paper repo. Never create `v2` / dated duplicates of `main.tex`; update in place or emit minimal revision suggestions per user mode.
3. Preserve scientific evidence, uncertainty, and actual numbers strictly. Never fabricate experiments, baselines, citations, or score gains.

## 6-Stage End-to-End Pipeline

Enter at the user's current stage—do not force earlier stages when upstream work is already complete.

| Stage | Goal | Specialist Owners | Hard Quality Gates (ZLab + CCFA) |
| :--- | :--- | :--- | :--- |
| **1. Ideation & Framing** | Lock problem, novelty, and conflict story | `ccf-idea-optimizer`, `ccf-idea-reviewer`, `ccf-literature-searcher` | **G.2** Core contribution expressible in 2–3 clear sentences; **G.3** explicit unavoidable conflict/tension; **G.1** at most 1 coined core term; concrete closest-work mechanism diff |
| **2. Experiment & Evidence** | Design & run discriminating experiments | `ccf-experiment-designer`, `ccf-research-engineer`, `ccf-project-scaffolder` | **G.4** Majority of experiments directly back core claims across datasets/baselines; **S.6** planned failure cases; **Fig. 2** concise PyTorch/pseudocode block for core algorithm |
| **3. Drafting & Polishing** | Write or refine LaTeX manuscript | `ccf-paper-writer`, `ccf-humanization` (+ optional `research-paper-writing`) | Choose Writing Mode: **`conference-story`** ([zlab-writing-rules.md](references/zlab-writing-rules.md), default for 8–9p CVPR/NeurIPS/ICLR) or **`journal-mirror`** ([journal-mirror-writing.md](references/journal-mirror-writing.md), for IEEE Trans/Elsevier SCI: 10-sentence 15–25w Abstract ↔ 10-paragraph mirrored Intro with 1-paragraph-per-method comparisons in P5–P7, 3×≤25w contributions, ≤85-char Highlights & P10 organization). Always enforce [mae_zlab_macros.tex](templates/mae_zlab_macros.tex), zero `subsubsection`/orphan `subsection`, zero AI em-dashes/self-praise words, strict `\citet`/`\citep`. Offer **Draft Mode** (CCFA) vs. **Minimal Suggestion Mode** (ZLab LLM.1) |
| **4. Dual-Track Visuals** | Produce method figures, plots & tables | **Default Track B**: `ccf-visual-composer` / `paperbanana` + `edit-banana`; **Alt Track A**: ZLab vector HTML/Python + `academic-figure-skill` / `polish-sci-figures` | Load [zlab-figure-table-rules.md](references/zlab-figure-table-rules.md) & [palette-and-accessibility.md](references/palette-and-accessibility.md). **Track B is default** for conceptual/method/teaser figures (explicit HEX from `ccfa_*` / `okabe_ito` in prompts); **Python vector PDF + MAE vertical-line-free tables** always govern quantitative plots & tables; lock entity→color mappings globally and audit with `scripts/palette_tool.py` |
| **5. 6-Phase Exhaustive Audit** | Zero-sampling pre-submission QA | Local `scripts/audit_tex_bib.py` + `ccf-paper-reviewer` + `ccf-integrity-auditor` + `ccf-submission-checker` | Load [exhaustive-audit-protocol.md](references/exhaustive-audit-protocol.md). Compile PDF → run Python deterministic audit → batch LLM review (≤5 rules/batch, read raw figures + full PDF incl. Appendix) → per-section independent ICML/NeurIPS review → parallel live web `.bib` verification → bilingual report with **Ctrl+F searchable strings** |
| **6. Submission, Rebuttal & Release** | Camera-ready, rebuttal & dissemination | `ccf-submission-checker`, `ccf-rebuttal-writer` | **SUB.1–4** Exact page fill for conference submission, strip `\comments` and source comments before arXiv; **CR.1–4** clean code README; **D.1–6** X thread, blog, 5-min video checklist |

## Figure Production Default: Track B (with Switchable Track A)

- **Default — Track B (Visual-First + Editable Decomposition)**:
  1. **Conceptual / Method / Architecture / Teaser Diagrams**: Follow `ccf-visual-composer`'s three-stage workflow (Prompt P → Draft G0 → Targeted Refinement G1) or `paperbanana` (when image-generation API quota is available). Keep the scientific computation graph accurate (inputs, operators, representations, exact symbols) and avoid stuffing every minor sub-module into one overcrowded diagram.
  2. **Editable Post-Processing (Optional)**: When exact LaTeX notation, arrow tweaks, or text fixes are needed on a generated raster diagram, run `edit-banana` (if installed) to decompose it into an editable `.drawio.xml` file.
  3. **Universal ZLab Acceptance Gate (Applies to Track B too)**: Check the compiled PDF at **100% zoom**—diagram text size must stay close to the caption size (never tiny), avoid unnecessary visual clutter, ensure core figures span full width and sit within half a page of their citation, and write self-contained, detailed captions.
- **Quantitative Plots & Tables (Always Code-Rendered Vector)**:
  - Never use raster image generators for quantitative charts. Render via Python/Matplotlib using [zlab_plot_style.py](templates/zlab_plot_style.py) (or `academic-figure-skill` / `polish-sci-figures` for multi-panel plates): Arial/Helvetica sans-serif, wide aspect ratio (`3.25 × 2.1 in` single-col), clean manual Y-ticks, subtle dashed grid, vector PDF export + `bbox_inches='tight'`.
  - Format tables with [mae_zlab_macros.tex](templates/mae_zlab_macros.tex): zero vertical rules, `\tablestyle`, `\shline`, fixed-width centered numeric columns `x{54}`, bold only the best number per column.
- **Switchable — Track A (ZLab Minimalist Vector)**:
  - Activate when the user requests "纯矢量极简风 / Track A / Kaiming-MAE 风格 / HTML 转矢量 PDF": generate 3–4 side-by-side HTML/CSS layout candidates (pure black thin borders/arrows, Arial, no drop shadows or all-caps AI card styling), let the user pick one, and print to vector PDF via Chrome + `pdfcrop`.

## Quick Commands

### Run Phase 2 Deterministic TeX/Bib Audit
```bash
# Default (conference-story mode)
python3 scripts/audit_tex_bib.py --tex path/to/main.tex --out phase2_results.md

# Journal Mirror Mode (adds Abstract 10-sent / 15-25w, <=25w contributions & <=85-char Highlights checks)
python3 scripts/audit_tex_bib.py --tex path/to/main.tex --mode journal-mirror --highlights path/to/highlights.txt --out phase2_results.md
```
*(On Windows PowerShell, run `python -X utf8 <skill-dir>\scripts\audit_tex_bib.py --tex path\to\main.tex --out phase2_results.md`.)*
Optional flags: `--bib path/to/refs.bib` (auto-detected from `\bibliography` / `\addbibresource` if omitted), `--mode {conference,journal-mirror}`, `--highlights path/to/highlights.txt`, `--json` (also write machine-readable summary).

### Export & Audit Top-Journal Color Palettes
```bash
# List all 22 built-in palettes (Okabe-Ito, CNS, ZLab, ggsci, Paul Tol, 7 CCFA variants)
python3 scripts/palette_tool.py --list

# Export unified HEX palette to Python / R / CSS / LaTeX / JSON
python3 scripts/palette_tool.py --export ccfa_ceramic --format python
python3 scripts/palette_tool.py --export okabe_ito --format latex

# Audit WCAG contrast, grayscale luminance & Protanopia/Deuteranopia CVD safety
python3 scripts/palette_tool.py --audit okabe_ito
```

## Progressive References

Load only the reference file needed for the current stage:
- [references/zlab-writing-rules.md](references/zlab-writing-rules.md) — Full 70+ numbered ZLab writing, structure, language, format, layout, citation, appendix, submission & dissemination rules (`conference-story` mode).
- [references/journal-mirror-writing.md](references/journal-mirror-writing.md) — `journal-mirror` mode (顶刊镜像八股模式): 10-sentence 15–25w Abstract ↔ 10-paragraph Intro with 1-to-1 per-method similarity/difference comparisons, 3×≤25w contributions & ≤85-char Highlights.
- [references/zlab-figure-table-rules.md](references/zlab-figure-table-rules.md) — Track B & Track A diagram workflows, Matplotlib styling, MAE tables, captions, and page rhythm.
- [references/palette-and-accessibility.md](references/palette-and-accessibility.md) — Unified top-journal color palette & accessibility spec (core from `ccf-visual-composer`, supplemented by `academic-figure-skill`, `polish-sci-figures` & ZLab: 22 palettes, semantic roles, banned defaults, CVD/grayscale/typography gates).
- [references/exhaustive-audit-protocol.md](references/exhaustive-audit-protocol.md) — 6-Phase zero-sampling paper-checking protocol, subagent batching (≤5 rules/call), and bilingual PDF report assembly.
- [templates/mae_zlab_macros.tex](templates/mae_zlab_macros.tex) — Drop-in LaTeX preamble & MAE table macros.
- [templates/zlab_plot_style.py](templates/zlab_plot_style.py) — Drop-in ZLab Matplotlib plot template.
