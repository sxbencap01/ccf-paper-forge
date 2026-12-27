# CCF Paper Forge (`ccf-paper-forge`)

**CCF 顶会全流程锻造工坊** — An end-to-end Agent Skill (`SKILL.md`) for CCF-A computer science & AI venues (**CVPR, ICCV, NeurIPS, ICML, ICLR, ACL, AAAI, IEEE TPAMI**), fusing:

- **[CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)** — full-lifecycle research specialist routing (ideation, literature discovery, experiment engineering, drafting, Track B visual generation, venue policies, and rebuttal).
- **Princeton ZLab Guides** ([`writing-guide`](https://github.com/zlab-princeton-internal/writing-guide), [`figure-guide`](https://github.com/zlab-princeton-internal/figure-guide), [`ai-paper-checking`](https://github.com/zlab-princeton-internal/ai-paper-checking)) — 70+ concrete top-venue writing rules, MAE table/plot standards, and a 6-phase zero-sampling pre-submission audit engine.

---

## Highlights

- **6-Stage End-to-End Pipeline**: Ideation & Conflict Framing → Experiments & Evidence → Drafting & LaTeX Polishing → Dual-Track Visuals → 6-Phase Exhaustive Pre-Submission Audit → Submission, Rebuttal & Dissemination.
- **Dual-Track Figure Production**:
  - **Default — Track B (Visual-First + Editable Decomposition)**: Three-stage conceptual/method/teaser generation (`ccf-visual-composer` / `paperbanana`) + optional raster-to-Draw.io decomposition (`edit-banana`), gated by ZLab 100%-zoom legibility and caption standards.
  - **Switchable — Track A (ZLab Minimalist Vector)**: Pure Arial/Helvetica HTML/CSS → Chrome vector PDF (`pdfcrop`) with 3–4 side-by-side layout candidates.
  - **Quantitative Plots & Tables (Always Vector Code)**: Matplotlib template (`templates/zlab_plot_style.py`) + MAE vertical-line-free LaTeX tables (`templates/mae_zlab_macros.tex`).
- **Zero-Dependency Deterministic TeX/Bib Auditor (`scripts/audit_tex_bib.py`)**: Scans `main.tex` (recursively following `\input`/`\include`) and `.bib` files for 15+ deterministic ZLab rules and outputs a Markdown/JSON report with exact **`Ctrl+F`-searchable snippets**.

---

## Repository Structure

```text
ccf-paper-forge/
├── SKILL.md                                  # Agent skill entrypoint (6-stage orchestration)
├── references/
│   ├── zlab-writing-rules.md                 # 70+ numbered ZLab writing/citation/submission rules
│   ├── zlab-figure-table-rules.md            # Track B (default) & Track A visual + MAE table rules
│   └── exhaustive-audit-protocol.md          # 6-phase zero-sampling pre-submission audit protocol
├── templates/
│   ├── mae_zlab_macros.tex                   # Drop-in LaTeX preamble & MAE table macros
│   └── zlab_plot_style.py                    # ZLab Matplotlib vector PDF template
└── scripts/
    └── audit_tex_bib.py                      # Phase 2 deterministic LaTeX & BibTeX auditor (stdlib only)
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
python3 scripts/audit_tex_bib.py --tex path/to/main.tex --out phase2_results.md
```
Optional flags: `--bib path/to/refs.bib`, `--json phase2_results.json`.

### 2. Generate a ZLab-Style Vector Plot
```bash
python3 templates/zlab_plot_style.py
```

### 3. Trigger in Your AI Coding Agent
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
