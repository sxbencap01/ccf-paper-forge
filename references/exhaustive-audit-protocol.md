# 6-Phase Exhaustive Pre-Submission Audit Protocol

Synthesizes Princeton ZLab's `ai-paper-checking` zero-sampling meta-prompt with `ccf-paper-reviewer`, `ccf-integrity-auditor`, and `ccf-submission-checker`.

## Non-Negotiable Audit Principles

1. **Zero sampling — check exhaustively**: Every rule, every paragraph, every figure (including raw source files), every table, every `.bib` entry, and the entire Appendix. Never cap findings at "Top 3".
2. **Searchable `Ctrl+F` anchors required for every finding**: Quote an exact substring from the paper (plus figure/page/section context). Line numbers alone are invalid because edits shift line numbers.
   - Good: `Search: "substantially more than commonly assumed" — unsupported claim without citation (L.5)`
   - Good: `Figure 7, p.13 — Search caption: "cross-task transfer" — heatmap annotations smaller than caption`
   - Bad: `Line 632 has an issue` / `Some figures have small text`
3. **Immediate disk persistence**: Write each phase's findings immediately to `phase2_results.md`, `phase3_results.md`, `phase4_results.md`, and `phase5_results.md` inside the task's audit directory. Never hold all findings only in memory until the end.

---

## Phase 1: Project Discovery & Real PDF Compilation
1. Locate the main `.tex` file containing `\begin{document}` and resolve all `\input` / `\include` files and `.bib` files.
2. Verify or compile the up-to-date PDF (`pdflatex -interaction=nonstopmode -shell-escape` → `bibtex` → `pdflatex` × 2). If compilation fails, stop and report exact LaTeX errors first.

## Phase 2: Deterministic Python Script Audit (`phase2_results.md`)
Run the bundled deterministic auditor first (always re-reading fresh files on disk—never rely on cached memory):
```bash
python3 scripts/audit_tex_bib.py --tex <main.tex> --out <audit_dir>/phase2_results.md
```
*(On Windows, use `-X utf8` with your verified Python 3 interpreter.)*
Checks performed deterministically across `.tex` and `.bib`:
- Abstract line/word budget (`S.3`), short/long paragraph anomalies (`S.2`), `\subsubsection` & lone `\subsection` (`S.12`), Related Work placement (`S.8`).
- Self-praise words (`L.2`), AI clichés (`L.6`), contractions (`L.8`), `i.e.`/`e.g.` punctuation (`L.10`), unsupported `"commonly assumed"`/`"widely believed"` (`L.5`).
- Em/en-dash overuse (`F.2`), excessive `\textbf` (`F.3`), mixed hyphenation/naming (`F.1`), precision anomalies (`F.6`).
- Missing space before `\cite*` (`C.8`), `\citep` used as sentence subject (`C.5`), duplicate `.bib` entries (`C.7`), `pages`/`volume` in conference `.bib` entries & unverified arXiv entries (`C.6`).
- Unreferenced figures/tables, missing `\includegraphics` paths, raster PNG/JPG used for plots, vertical rules `|` in `tabular`, active author comments / leftover TODOs (`SUB.3`).

Extend the script for any custom project-specific macro checks when needed.

## Phase 3: Batched Parallel LLM Full-Paper & Visual Audit (`phase3_results.md`)
Audit all semantic, visual, and double-checked deterministic rules:
- **Hard batching cap**: **Maximum 5 rules per LLM call / subagent**, run in parallel batches so attention never dilutes.
- **Three mandatory inputs**:
  1. Full `.tex` source (content, language, structure, citations).
  2. Compiled PDF **every single page** (visual layout, 100% zoom font scale, widow lines/paragraphs, spacing, figure-to-text distance, page rhythm, Appendix density).
  3. **Original raw figure files** resolved from `\includegraphics{path}` (inspect raw PDF/PNG/SVG directly rather than downscaled PDF thumbnails; fall back to PDF only if raw file is absent).
- **Appendix parity**: Enforce the exact same standards on the entire Appendix (`AP.1–AP.8`).
- Append every completed batch immediately to `phase3_results.md`.

## Phase 4: Per-Section Independent Deep Review (`phase4_results.md`)
Launch **one parallel call per main section** (Abstract, Introduction, Method, Experiments, Related Work, Conclusion, custom sections) plus one combined call for Appendix.
- Think beyond checklists from an **ICML/NeurIPS/CVPR Reviewer + general reader** lens (integrating `ccf-paper-reviewer`'s scientific soundness & claim-evidence rigor):
  1. **Weaknesses** (ranked most critical first, anchored to exact quoted phrases & paragraph locations).
  2. **Strengths** (ranked most important first).
- Probe logical gaps, missing baselines/ablations, unsupported claims, unclear notation, and redundant prose.
- Also run `ccf-submission-checker` for exact target-year venue/track policies (page limit, double-blind anonymity, required statements/checklists).
- Write findings immediately to `phase4_results.md`.

## Phase 5: Exhaustive Parallel Live Citation Verification (`phase5_results.md`)
**Never judge publication status or existence from LLM memory.**
- Partition all `.bib` entries across parallel agents using web search (`search_web` / `ccf-integrity-auditor`):
  1. Verify the paper exists and matches exact title, authors, and year (`C.2`).
  2. Check whether every `arXiv` entry has since been published at a peer-reviewed conference/journal and provide the upgraded entry (`C.6`).
  3. Record a real **verification URL** (Semantic Scholar, Google Scholar, OpenReview, or official proceedings) for every single entry.
- Write results immediately to `phase5_results.md`.

## Phase 6: Report Assembly & Bilingual Export
Read `phase2_results.md` through `phase5_results.md` and format only (do not re-audit):
- Open with an explicit **Disclaimer** stating automated checks can contain false positives/negatives and every item requires author verification.
- Severity tags: 🔴 **FAIL** (Must Fix) / 🟡 **WARN** (Should Fix) / 🟢 **PASS** / 🔵 **INFO**.
- Sections:
  1. **Summary** (counts + full list of all FAIL and WARN items)
  2. **Phase 2: Deterministic Python Audit**
  3. **Phase 3: Batched LLM Content, Visual & Layout Audit**
  4. **Phase 4: Per-Section Reviewer Assessment & Venue Compliance**
  5. **Phase 5: Full Bibliography Verification (with URLs)**
  6. **Prioritized Action Items** (Must Fix / Should Fix / Nice to Have)
- Deliverables: Produce `PAPER_CHECK_REPORT.md` (English) and `PAPER_CHECK_REPORT_CN.md` (complete Chinese translation—never mix languages in one file, never abridge the Chinese version). If `pandoc` + `xelatex` are installed, compile wide-page PDFs (`paperwidth=10in`, `margin=0.7in`).
