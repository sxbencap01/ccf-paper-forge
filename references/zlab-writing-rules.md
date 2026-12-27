# ZLab Top-Conference Writing Rules (Distilled Reference)

Distilled from Princeton Zhuang Liu Lab (`zlab-princeton-internal/writing-guide`) and aligned with CCF-A venues. Every rule carries its canonical ID for audit traceability.

## 1. General Principles (`G.1–G.5`)
- **G.1 Write for the reader, not yourself.** Minimize reader decoding cost; introduce at most **one** coined core term (e.g., ResNet, Transformer) unless strictly necessary.
- **G.2 State the core contribution explicitly in 2–3 sentences.** Make it unmistakable in Abstract and Introduction, and reinforce/rephrase across the paper.
- **G.3 Tell a story with an unavoidable conflict.** Establish a sharp tension in Motivation (existing methods fail on X, two goals appear incompatible, or common belief contradicts evidence) before revealing your solution.
- **G.4 Align experiments to core claims.** The vast majority of experiments (datasets, settings, key baselines) must directly prove core claims rather than side curiosities.
- **G.5 Never overclaim.** Prefer smaller, rock-solid claims with explicit scope qualifiers over exaggerated claims.

## 2. Structure (`S.1–S.12`)
- **S.1** One clear point per paragraph; a reader must summarize each paragraph in one sentence effortlessly—otherwise split it.
- **S.2** Paragraph length: 5–8 lines (single-col) or ≤14 lines (double-col, excluding citations). Merge <3-line orphan paragraphs.
- **S.3** Abstract ≤18 lines (single-col); shorter and punchier is better (10–15 lines ideal).
- **S.4** Keep method-level implementation details (data versions, tooling, hyperparameters) out of Introduction; move forward-referenced details to Method.
- **S.5** Give the core contribution section (method, benchmark construction, or analysis) proportional depth and detail.
- **S.6** Include concrete **failure cases** (especially for VLM, VQA, and generation tasks) in main text or appendix.
- **S.7** Explicitly discuss **limitations**.
- **S.8** Place **Related Work before Conclusion** by default so the Introduction → Method narrative stays unbroken (only move earlier if strictly required as prerequisite background).
- **S.9** Keep Related Work tight: 2–3 solid paragraphs (6–8 lines each excl. citations, max 4 paragraphs), using `\paragraph{}` rather than `\subsection`.
- **S.10** **Conclusion must go beyond Abstract** (implications, interpretation, forward-looking discussion; consider titling it *Conclusion and Discussion*).
- **S.11** Use specific, informative section titles in Method/Analysis (e.g., a crisp question or action phrase) instead of generic labels.
- **S.12** No `\subsubsection`; no section containing only a single lone `\subsection`.

## 3. Language (`L.1–L.10`)
- **L.1** Cut every redundant word without losing meaning (`is a method that does` → `does`; `in order to` → `to`).
- **L.2** Ban subjective self-praise adjectives (`novel`, `critical`, `great`, `groundbreaking`, `revolutionary`). Use factual descriptors (`new`, `simple`, `comprehensive`) when warranted.
- **L.3** Zero grammar/spelling errors or typos—explicitly double-check every **caption** after final edits.
- **L.4** Mix short and long sentences; avoid overusing `which`, `that`, `and`, or trailing `-ing` participles (`highlighting`, `demonstrating`)—split into clean sentences.
- **L.5** Never claim something is `commonly assumed` / `widely believed` without a supporting citation.
- **L.6** Eliminate AI cliché vocabulary (`delve`, `underscore`, `tapestry`, `testament`, `pivotal`, `paramount`, `leverage` when plain verbs work).
- **L.7** Keep tense consistent within each section (present tense default; Related Work may use past or present consistently).
- **L.8** No contractions (`isn't` → `is not`, `don't` → `do not`, `can't` → `cannot`).
- **L.9** Define every abbreviation on first use unless paired with a defining citation.
- **L.10** Use `i.e.,` ("that is") and `e.g.,` ("for example") accurately—both periods + trailing comma (`e.g., ImageNet`).

## 4. Formatting & Layout (`F.1–F.7`, `LA.1–LA.4`)
- **F.1** Global consistency: italicization of `e.g.`/`i.e.`, hyphenation (`pre-training` vs `pretraining`), model naming (`GPT-4` vs `GPT 4`).
- **F.2** Keep em/en-dashes (`---` / `--`) to a bare minimum; delete AI-inserted em-dashes.
- **F.3** Use **bold** sparingly; never bold whole sentences or multiple phrases per paragraph.
- **F.4** Capitalize only sentence starts, titles, and proper nouns—not after colons, dashes, list bullets, table headers, or figure labels.
- **F.5** Use MAE compact paragraph heading macro (`\renewcommand{\paragraph}[1]{\vspace{1.25mm}\noindent\textbf{#1}}`) with sentence-case headings (`Mask sampling strategy.`).
- **F.6** Appropriate numeric precision (typically 1 decimal place: `81.2%`, not `81.23%`, unless benchmark requires 2 decimals).
- **F.7** Consistent math mode for numbers (`$82.8$` vs `82.8`) within prose and within tables.
- **LA.1** Eliminate all **widow lines** (1–3 words on a paragraph's last line) and **widow paragraphs** (1 line stranded on next column/page). Use `\usepackage{microtype}`.
- **LA.2** Do not compress for page limits while drafting; handle final page fitting in the last 24 hours.
- **LA.3** Place every figure/table right where readers expect it (typically right below the corresponding setup text).
- **LA.4** Inspect compiled PDF spacing around floats, captions, and page bottoms; adjust float placement or legal `\vspace` without violating venue rules.

## 5. Citations & Bibliography (`C.1–C.10`)
- **C.1–C.2** Every citation must be accurate, directly relevant, and **verified real** (title, authors, year, disambiguated method names). Never trust unverified LLM BibTeX.
- **C.3–C.4** Healthy citation coverage (typically 60+ refs, 90+ in mainstream areas) and even density.
- **C.5** Strict `\citet` vs `\citep`: remove citation—if sentence stays grammatical use `\citep`, if broken use `\citet`.
- **C.6** Clean `.bib` hygiene: 4-letter conference acronyms (`CVPR`, `ICML`, `ICLR`, `NeurIPS`, `ACL`, `AAAI`), strip `pages`/`volume`/`number` for conference entries, `@inproceedings` for conferences and `@article` for arXiv, and **always upgrade arXiv entries to their published venue version** when published.
- **C.7–C.9** Zero duplicate bib entries; space before every `\cite*`; chronological ordering inside multi-citations.
- **C.10** Soft citation/link colors (MAE blue `#0071BC` for citations, `#ED1C24` for internal links).

## 6. Appendix, Project Setup, LLM Policy, Submission & Release (`AP`, `P`, `LLM`, `SUB`, `CR`, `D`)
- **AP.1–AP.8** Apply identical writing/layout rigor to Appendix; no lone small float with half a blank page; use `\newpage` at section boundaries only when prior page is >50% full; sync every edited number/name between main text and Appendix; every section needs real prose (>3 lines); add mini-TOC if Appendix >5 pages; title it `\section*{\Large Appendix}` (not "Supplementary Materials").
- **P.1–P.5** Prefer single `main.tex` file; macro-define method names (`\newcommand{\method}{Name\xspace}`); remove stale `.tex`/`.bib`/images; use Overleaf+Dropbox sync and Grammarly.
- **LLM.1–LLM.4** Respect venue LLM disclosure rules; prefer minimal revision suggestions over full-text AI rewrites when user wants author-owned prose; run multi-model/fresh-session checks.
- **SUB.1–SUB.4** Conference submission fills the exact page limit (not 1 line over or under); sync OpenReview/arXiv abstracts (strip LaTeX macros); hide all author comments (`\commentsfalse`) and strip `.tex` comments/unused files before arXiv upload; add venue comment on arXiv after acceptance.
- **CR.1–CR.4 & D.1–D.6** Clean GitHub README with runnable commands, BibTeX, clickable links; prepare dissemination assets (GitHub release, X thread, blog/project page, 5-min presentation video, talks) without hype.
