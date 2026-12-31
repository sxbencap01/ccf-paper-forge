# Journal Mirror Mode (顶刊镜像八股写作规范)

Designed for CCF-A / SCI top-tier journals (IEEE TPAMI, TIP, TNNLS, TKDE, TIFS, PR, Information Fusion) and multi-module system papers. Combines a strict **3×3 symmetric mirror structure** (Abstract ↔ Introduction) with `ccf-paper-forge` anti-template / de-AI rigor.

---

## Global Invariants

1. **Strict 3×3 Closed-Loop Symmetry**: `3 Existing Method Families (S2 / P2) ↔ 3 Core Limitations (S3 / P3) ↔ 3 Solution Modules / Method Comparisons (S5–S7 / P5–P7)`. Never introduce 3 flaws and only address 2, or introduce an unmotivated 4th module.
2. **High-Level Problem Abstraction**: Keep setup-specific numbers and hyperparameters out of S1/P1 (e.g., generalize `16--512 labeled images` → `a limited subset of labeled images`).
3. **Zero Self-Praise & Zero AI Clichés**: Ban `novel / critical / great / groundbreaking / delve / underscore / tapestry`, contractions (`don't` → `do not`), and excessive em-dashes (`---`).
4. **Lock Logic First, Soften Surface Parallelism Second**: Draft with strict structural symmetry, then vary sentence openings and transition phrasing (avoid mechanical three-in-a-row `For X, we ...`) so prose reads naturally to reviewers.

---

## Part 1: Abstract — 10-Sentence General-to-Specific Mirror (`JM-ABS`)

**Hard targets**:
- **Length**: **10 sentences** (9 sentences acceptable if S8–S9 cover experimental takeaways completely).
- **Per-sentence word count**: **15–25 words per sentence** (total ~160–220 words; ≤18 lines single-column).
- **Clean prose**: No citations, no heavy equations, no undefined acronyms.

| Sentence | Role | Required Content & Guardrails |
| :--- | :--- | :--- |
| **S1** | **Background & Task Definition** | Define the task goal and core constraint in one abstract, generalizable sentence (*`<Task> aims to <goal> by <mechanism> from <constraint>.`*). Strip narrow numeric ranges. |
| **S2** | **Existing Approaches (3 Families)** | Group prior work into **3 clean families**: *`Existing methods <do X> through A, B, or C.`* Prune minor side categories that break 3-way symmetry. |
| **S3** | **Limitations (3 Flaws, 1-to-1)** | Start with `However,` and state one mechanistic limitation for each family in the **exact same order** as S2 (Flaw A, Flaw B, Flaw C). Avoid vague phrasing (*"suboptimal performance"*). |
| **S4** | **Proposed Framework (Overview)** | *`In this paper, we propose <Method>, a/an <positioning> combining <core ideas> at <cost/efficiency property>.`* Coin at most **one** new core term (the method name). |
| **S5** | **Design 1 (Addresses Flaw A)** | Explain the mechanism resolving **Flaw A** and its direct effect. |
| **S6** | **Design 2 (Addresses Flaw B)** | Explain the mechanism resolving **Flaw B** and its direct effect. |
| **S7** | **Design 3 (Addresses Flaw C)** | Explain the mechanism resolving **Flaw C** and its direct effect. *(Vary openings across S5–S7—e.g., `To address ...,`, `By ...,`, `Furthermore, ...`—while preserving strict 1-to-1 mapping.)* |
| **S8** | **Experimental Scope** | Report concrete evaluation breadth: number of datasets/benchmarks and number of competing baselines. |
| **S9** | **Primary Quantitative Results** | Report headline metric gains (1-decimal precision where standard, e.g., `81.2%`) without overclaiming. |
| **S10** | **Closing Value / Code Release** *(optional)* | Highlight ablation confirmation, generalization/efficiency, or code availability without repeating S4/S9. |

---

## Part 2: Introduction — 10-Paragraph Mirror with 1-to-1 Method Comparisons (`JM-INTRO`)

**Hard targets**:
- One clear core point per paragraph (`S.1`); 5–8 lines single-column / ≤14 lines double-column excl. citations (`S.2`).
- Keep implementation hyperparameters and version numbers out of Introduction (`S.4`).

| Paragraph | Mirrors | Required Content |
| :--- | :--- | :--- |
| **P1** | **Abstract S1** | Real-world motivation, task importance, and core constraint leading to the central research question. |
| **P2** | **Abstract S2** | Expand the **3 existing method families** (A, B, C) with accurate representative citations (`\citet`/`\citep`). |
| **P3** | **Abstract S3** | Deepen the **3 mechanistic limitations** (Flaws A, B, C) to establish an unavoidable conflict showing why trivial tweaks fail. |
| **P4** | **Abstract S4 + Fig. 1 Anchor** | Formally introduce `<Method>` (`In this paper, we propose ...`), present **Fig. 1** comparing our method visually against representative existing approach(es), and transition explicitly to the per-method comparisons below. |
| **P5** | **Abstract S5 (Compare Method 1)** | **Dedicated comparison against Existing Method / Family 1**: follow the 4-step micro-pattern below (**Anchor → Similarity → Core Differences → Benefit**). |
| **P6** | **Abstract S6 (Compare Method 2)** | **Dedicated comparison against Existing Method / Family 2**: follow the same 4-step micro-pattern with varied phrasing. |
| **P7** | **Abstract S7 (Compare Method 3)** | **Dedicated comparison against Existing Method / Family 3**: complete the 3-way similarity/difference breakdown matching Fig. 1. |
| **P8** | **Abstract S8–S9** | Summarize benchmark datasets, baselines, headline quantitative improvements, and key ablation findings. |
| **P9** | **Contributions + Highlights** | Exactly **3 bullets**: **Bullet 1 = Problem Discovery / Insight**, **Bullets 2–3 = Proposed Solutions**. Each bullet is **1 sentence, ≤25 words**. For journal submission (Elsevier/IEEE), distill into **3 Highlights ≤85 characters each (including spaces)**. |
| **P10** | **Paper Organization** | One concise paragraph outlining remaining sections (*`The remainder of this paper is organized as follows...`*). **Keep for journals; drop for 8–9 page conferences.** |

### Mandatory 4-Step Micro-Pattern for Each Comparison Paragraph (P5 / P6 / P7)

Each comparison paragraph compares **one specific existing method or family** against ours—never mix multiple methods inside one paragraph:

1. **Anchor (1 sentence)**: Name the existing method/family being compared (and reference the corresponding sub-figure in Fig. 1 if applicable).
2. **Similarity first (1 sentence)**: State objectively what both methods share (common goal, setting, or paradigm—e.g., *"The similarity between the two is that both..."*) to maintain scholarly fairness.
3. **Core differences (2–3 sentences)**: Contrast how the existing method operates and why it hits Flaw $i$ versus our distinct mechanism.
4. **Concrete benefit (1 sentence)**: Close with the direct theoretical or empirical gain resulting from that difference.

**Anti-repetition phrasing rotation**:
- P5: `Compared with <Method A>, both ... However, <Method A> ..., whereas our ...`
- P6: `Similar to <Method B>, our framework ... Unlike <Method B>, which ..., we ...`
- P7: `While <Method C> also ..., it relies on ... By contrast, our ...`

---

## Journal vs. Conference Adaptation Toggles

| Element | **Journal Mode (`journal-mirror`)** | **Conference Mode (`conference-story`)** |
| :--- | :--- | :--- |
| **P10 Organization paragraph** | **Keep** | **Remove** (save page budget) |
| **P5–P7 Method comparisons** | 3 dedicated paragraphs (1 per method) | Condense to 1–2 tight paragraphs if 8-page limit is tight |
| **P9 Highlights (≤85 chars)** | **Generate & verify** | **Optional** (keep ≤25-word contributions or weave into P4) |
| **Related Work placement** | Standard Section II or before Conclusion per journal norm | Before Conclusion by default (`S.8`) |

---

## Automated Verification Command

Run the bundled Phase 2 auditor in `journal-mirror` mode to check Abstract sentence count, 15–25 word per-sentence bounds, Introduction contribution bullet counts/word limits (≤25 words), and optional Highlights character limits (≤85 chars):

```bash
python3 scripts/audit_tex_bib.py \
  --tex path/to/main.tex \
  --mode journal-mirror \
  --highlights path/to/highlights.txt \
  --out phase2_results.md
```
