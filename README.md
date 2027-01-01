# CCF Paper Forge (`ccf-paper-forge`)

**CCF 顶会全流程锻造工坊** — An end-to-end Agent Skill (`SKILL.md`) for CCF-A computer science & AI venues (**CVPR, ICCV, NeurIPS, ICML, ICLR, ACL, AAAI, IEEE TPAMI**), fusing:

- **[CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)** — full-lifecycle research specialist routing (ideation, literature discovery, experiment engineering, drafting, Track B visual generation, venue policies, and rebuttal).
- **Princeton ZLab Guides** ([`writing-guide`](https://github.com/zlab-princeton-internal/writing-guide), [`figure-guide`](https://github.com/zlab-princeton-internal/figure-guide), [`ai-paper-checking`](https://github.com/zlab-princeton-internal/ai-paper-checking)) — 70+ concrete top-venue writing rules, MAE table/plot standards, and a 6-phase zero-sampling pre-submission audit engine.

---

## Highlights

- **6-Stage End-to-End Pipeline**: Ideation & Conflict Framing → Experiments & Evidence → Drafting & LaTeX Polishing (**Dual Writing Modes**: `conference-story` ZLab flow + `journal-mirror` 顶刊镜像八股流) → Dual-Track Visuals → 6-Phase Exhaustive Pre-Submission Audit → Submission, Rebuttal & Dissemination.
- **Dual Writing Modes**:
  - **`conference-story`** (CVPR / NeurIPS / ICLR / ICML / ACL): Single unavoidable conflict story, compact Introduction, Related Work before Conclusion.
  - **`journal-mirror`** (IEEE TPAMI / TIP / TNNLS / TKDE / Elsevier SCI): 10-sentence Abstract (15–25 words/sentence) ↔ 10-paragraph mirrored Introduction with **1-paragraph-per-method similarity/difference comparisons (P5–P7)**, 3×≤25-word Contributions (1 finding + 2 solutions), ≤85-character Highlights, and Organization paragraph.
- **Dual-Track Figure Production**:
  - **Default — Track B (Visual-First + Editable Decomposition)**: Three-stage conceptual/method/teaser generation (`ccf-visual-composer` / `paperbanana`) + optional raster-to-Draw.io decomposition (`edit-banana`), gated by ZLab 100%-zoom legibility and caption standards.
  - **Switchable — Track A (ZLab Minimalist Vector)**: Pure Arial/Helvetica HTML/CSS → Chrome vector PDF (`pdfcrop`) with 3–4 side-by-side layout candidates.
  - **Quantitative Plots & Tables (Always Vector Code)**: Matplotlib template (`templates/zlab_plot_style.py`) + MAE vertical-line-free LaTeX tables (`templates/mae_zlab_macros.tex`).
- **Unified Top-Journal Palette & Accessibility System (`references/palette-and-accessibility.md` + `scripts/palette_tool.py`)**: Anchored on `ccf-visual-composer` (Okabe-Ito, ggsci NPG/AAAS/NEJM/Lancet/JCO, Paul Tol, 7 `ccfa_*` diagram variants, semantic role lock) and supplemented by `academic-figure-skill`, `polish-sci-figures`, and ZLab (CNS 6/12-color & diverging/sequential sets, banned default blacklist, harmonized Arial/Helvetica + mathtext typography, zero-dependency Python/R/CSS/LaTeX/JSON exporter & WCAG/grayscale/CVD Protanopia-Deuteranopia auditor).

- **Zero-Dependency Deterministic TeX/Bib Auditor (`scripts/audit_tex_bib.py`)**: Scans `main.tex` (recursively following `\input`/`\include`) and `.bib` files for 15+ deterministic ZLab rules (plus optional `journal-mirror` Abstract/Contributions/Highlights checks) and outputs a Markdown/JSON report with exact **`Ctrl+F`-searchable snippets**.

---

## Repository Structure

```text
ccf-paper-forge/
├── SKILL.md                                  # Agent skill entrypoint (6-stage orchestration)
├── references/
│   ├── zlab-writing-rules.md                 # 70+ numbered ZLab writing/citation/submission rules
│   ├── journal-mirror-writing.md             # Journal Mirror Mode: 10-sent Abstract, 10-para Intro & Highlights
│   ├── zlab-figure-table-rules.md            # Track B (default) & Track A visual + MAE table rules
│   ├── palette-and-accessibility.md          # Unified top-journal color & accessibility spec (22 palettes)
│   └── exhaustive-audit-protocol.md          # 6-phase zero-sampling pre-submission audit protocol
├── templates/
│   ├── mae_zlab_macros.tex                   # Drop-in LaTeX preamble & MAE table macros
│   └── zlab_plot_style.py                    # ZLab Matplotlib vector PDF template
└── scripts/
    ├── audit_tex_bib.py                      # Phase 2 deterministic LaTeX & BibTeX auditor (stdlib only)
    └── palette_tool.py                       # Multi-format palette exporter & WCAG/grayscale/CVD auditor
```

---

## Installation

### Antigravity (`~/.gemini/config/skills`)
```bash
git clone https://github.com/sxbencap01/ccf-paper-forge.git ~/.gemini/config/skills/ccf-paper-forge
```

### Claude Code (`~/.claude/skills`)
```bash
git clone https://github.com/sxbencap01/ccf-paper-forge.git ~/.claude/skills/ccf-paper-forge
```

### Codex (`~/.codex/skills` or `~/.agents/skills`)
```bash
git clone https://github.com/sxbencap01/ccf-paper-forge.git ~/.codex/skills/ccf-paper-forge
```

*(Recommended companions: install [mikubaka88/CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills), [dwzhu-pku/PaperBanana](https://github.com/dwzhu-pku/PaperBanana), and [BIT-DataLab/Edit-Banana](https://github.com/BIT-DataLab/Edit-Banana) alongside this skill for full Track B orchestration.)*

---

## Quick Usage

### 1. Run Deterministic Phase 2 LaTeX/BibTeX Audit
```bash
# Conference mode (default)
python3 scripts/audit_tex_bib.py --tex path/to/main.tex --out phase2_results.md

# Journal Mirror mode (also audits Abstract 10-sent/15-25w, <=25w contributions & <=85-char Highlights)
python3 scripts/audit_tex_bib.py --tex path/to/main.tex --mode journal-mirror --highlights highlights.txt --out phase2_results.md
```
Optional flags: `--bib path/to/refs.bib`, `--mode {conference,journal-mirror}`, `--highlights path/to/highlights.txt`, `--json phase2_results.json`.

### 2. Export or Audit a Top-Journal Color Palette
```bash
python3 scripts/palette_tool.py --list
python3 scripts/palette_tool.py --export ccfa_ceramic --format python
python3 scripts/palette_tool.py --audit okabe_ito
```

### 3. Generate a ZLab-Style Vector Plot
```bash
python3 templates/zlab_plot_style.py
```

### 4. Trigger in Your AI Coding Agent
Open a new session and prompt naturally, e.g.:
- *"Use `ccf-paper-forge` to sharpen the conflict story and contribution framing for my CVPR idea."*
- *"Use `ccf-paper-forge` (Track B) to design the method overview figure and MAE-style main results table."*
- *"Use `ccf-paper-forge` to run the full 6-phase exhaustive pre-submission check on `main.tex`."*

---

## Attribution & License

Built by synthesizing workflow concepts from:
- [mikubaka88/CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)
- Princeton Zhuang Liu Lab: [writing-guide](https://github.com/zlab-princeton-internal/writing-guide), [figure-guide](https://github.com/zlab-princeton-internal/figure-guide), and [ai-paper-checking](https://github.com/zlab-princeton-internal/ai-paper-checking)

Released under the [MIT License](LICENSE).
