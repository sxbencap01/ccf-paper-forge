#!/usr/bin/env python3
"""CCF Paper Forge — Phase 2 Deterministic LaTeX & BibTeX Auditor.

Zero-dependency Python 3 script implementing deterministic checks from
Princeton ZLab's writing-guide, figure-guide, and ai-paper-checking protocol.

Every finding emits a Ctrl+F-searchable snippet from the source file so authors
can jump straight to the exact text even after edits shift line numbers.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple


@dataclass
class Finding:
    severity: str  # FAIL | WARN | PASS | INFO
    rule: str
    category: str
    file: str
    line: int
    search: str
    message: str


SEVERITY_BADGE = {
    "FAIL": "🔴 FAIL",
    "WARN": "🟡 WARN",
    "PASS": "🟢 PASS",
    "INFO": "🔵 INFO",
}

SELF_PRAISE_RE = re.compile(
    r"\b(novel|critical|great|groundbreaking|revolutionary|unprecedented|remarkable|remarkably)\b",
    re.IGNORECASE,
)
AI_CLICHE_RE = re.compile(
    r"\b(delve|delves|delving|underscore|underscores|underscoring|tapestry|testament|"
    r"pivotal|paramount|meticulous|meticulously|realm of|in today's|it is worth noting)\b",
    re.IGNORECASE,
)
CONTRACTION_RE = re.compile(
    r"\b(isn't|aren't|wasn't|weren't|don't|doesn't|didn't|can't|won't|wouldn't|"
    r"couldn't|shouldn't|haven't|hasn't|hadn't|we're|they're|it's|that's|there's)\b",
    re.IGNORECASE,
)
UNSUPPORTED_BELIEF_RE = re.compile(
    r"\b(commonly assumed|widely believed|generally accepted|widely assumed|commonly believed)\b",
    re.IGNORECASE,
)
BAD_EG_IE_RE = re.compile(
    r"(?<!\w)(?:e\.g\.(?!,|\s*\\)|i\.e\.(?!,|\s*\\)|eg\.|ie\.|e\.g\s|i\.e\s)",
    re.IGNORECASE,
)
CITET_SUBJECT_RE = re.compile(
    r"\\citep\{[^}]+\}\s+(?:show|shows|showed|propose|proposes|proposed|introduce|"
    r"introduces|introduced|demonstrate|demonstrates|demonstrated|find|finds|found|"
    r"report|reports|reported|argue|argues|observe|observes|present|presents)\b",
    re.IGNORECASE,
)
NO_SPACE_CITE_RE = re.compile(r"[A-Za-z0-9\.,;:]\\cite[tp]?\{")
EMDASH_RE = re.compile(r"(?<!-)---(?!-)|—")

HYPHEN_PAIRS = [
    ("pre-training", "pretraining"),
    ("pre-trained", "pretrained"),
    ("fine-tuning", "finetuning"),
    ("fine-tuned", "finetuned"),
    ("end-to-end", "end to end"),
    ("real-time", "real time"),
    ("zero-shot", "zero shot"),
    ("few-shot", "few shot"),
    ("open-source", "open source"),
]


def strip_tex_comment(line: str) -> str:
    """Remove unescaped LaTeX % comments from a single line."""
    out = []
    i = 0
    while i < len(line):
        if line[i] == "%" and (i == 0 or line[i - 1] != "\\"):
            break
        out.append(line[i])
        i += 1
    return "".join(out)


def snippet(text: str, start: int, end: int, radius: int = 32) -> str:
    s = max(0, start - radius)
    e = min(len(text), end + radius)
    return " ".join(text[s:e].strip().split())


def collect_tex_files(main_tex: Path) -> List[Path]:
    """Recursively collect main.tex and all local \\input / \\include files."""
    seen: List[Path] = []
    visited = set()

    def walk(path: Path) -> None:
        resolved = path.resolve()
        if resolved in visited or not resolved.is_file():
            return
        visited.add(resolved)
        seen.append(resolved)
        try:
            content = resolved.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return
        for raw_line in content.splitlines():
            clean = strip_tex_comment(raw_line)
            for m in re.finditer(r"\\(?:input|include)\{([^}]+)\}", clean):
                target = m.group(1).strip()
                cand = resolved.parent / target
                if cand.suffix == "":
                    cand = cand.with_suffix(".tex")
                if cand.is_file():
                    walk(cand)

    walk(main_tex)
    return seen


def find_bib_files(tex_files: List[Path], main_dir: Path, explicit_bibs: List[str]) -> List[Path]:
    if explicit_bibs:
        return [Path(b).resolve() for b in explicit_bibs if Path(b).is_file()]
    bibs: List[Path] = []
    seen = set()
    for tf in tex_files:
        text = tf.read_text(encoding="utf-8", errors="replace")
        for line in text.splitlines():
            clean = strip_tex_comment(line)
            for m in re.finditer(r"\\(?:bibliography|addbibresource)\{([^}]+)\}", clean):
                for item in m.group(1).split(","):
                    name = item.strip()
                    if not name:
                        continue
                    cand = main_dir / name
                    if cand.suffix != ".bib":
                        cand = cand.with_suffix(".bib")
                    if cand.is_file() and cand.resolve() not in seen:
                        seen.add(cand.resolve())
                        bibs.append(cand.resolve())
    return bibs


def audit_tex(tex_files: List[Path], main_dir: Path) -> Tuple[List[Finding], set, Dict[str, int]]:
    findings: List[Finding] = []
    cited_keys: set = set()
    stats: Dict[str, int] = defaultdict(int)

    all_clean_text_parts: List[str] = []
    sections_order: List[Tuple[str, str, int]] = []
    emdash_hits: List[Tuple[str, int, str]] = []
    labels_defined: Dict[str, Tuple[str, int, str]] = {}
    refs_used: set = set()
    comment_lines_count = 0

    for tf in tex_files:
        rel = str(tf.relative_to(main_dir)) if tf.is_relative_to(main_dir) else tf.name
        raw_lines = tf.read_text(encoding="utf-8", errors="replace").splitlines()
        in_document = (tf != tex_files[0])
        in_verbatim = False
        in_abstract = False
        abstract_words = 0
        current_section: Optional[Tuple[str, int, int]] = None  # (title, line, subsec_count)

        for idx, raw_line in enumerate(raw_lines, start=1):
            if r"\begin{document}" in raw_line:
                in_document = True
            if r"\end{document}" in raw_line:
                in_document = False
                continue

            if raw_line.lstrip().startswith("%") and in_document:
                comment_lines_count += 1

            clean = strip_tex_comment(raw_line)
            if not in_document:
                if r"\commentstrue" in clean:
                    findings.append(
                        Finding("WARN", "SUB.3", "Submission", rel, idx, r"\commentstrue",
                                "Author comments flag \\commentstrue is still enabled; switch to \\commentsfalse before submission.")
                    )
                continue

            if re.search(r"\\begin\{(verbatim|lstlisting|minted|algorithm|algorithmic)\}", clean):
                in_verbatim = True
            if re.search(r"\\end\{(verbatim|lstlisting|minted|algorithm|algorithmic)\}", clean):
                in_verbatim = False
                continue
            if in_verbatim:
                continue

            all_clean_text_parts.append(clean)

            # Abstract tracking (S.3)
            if r"\begin{abstract}" in clean:
                in_abstract = True
                continue
            if r"\end{abstract}" in clean:
                in_abstract = False
                if abstract_words > 230:
                    findings.append(
                        Finding("WARN", "S.3", "Structure", rel, idx, r"\end{abstract}",
                                f"Abstract has ~{abstract_words} words (likely >18 single-col lines); ZLab recommends <=18 lines.")
                    )
                else:
                    findings.append(
                        Finding("PASS", "S.3", "Structure", rel, idx, r"\begin{abstract}",
                                f"Abstract length looks concise (~{abstract_words} words).")
                    )
                continue
            if in_abstract:
                abstract_words += len(re.findall(r"\b\w+\b", clean))

            # Sections & subsections (S.8, S.12)
            sec_m = re.search(r"\\section\*?\{([^}]+)\}", clean)
            if sec_m:
                if current_section and current_section[2] == 1:
                    findings.append(
                        Finding("WARN", "S.12", "Structure", rel, current_section[1],
                                f"\\section{{{current_section[0]}}}",
                                f"Section '{current_section[0]}' contains only ONE \\subsection; merge or add another subsection.")
                    )
                sec_title = sec_m.group(1).strip()
                current_section = (sec_title, idx, 0)
                sections_order.append((sec_title, rel, idx))
                if re.search(r"supplementary\s+material", sec_title, re.IGNORECASE):
                    findings.append(
                        Finding("WARN", "AP.8", "Appendix", rel, idx, sec_title,
                                "Title uses 'Supplementary Material(s)'; ZLab recommends 'Appendix'.")
                    )

            sub_m = re.search(r"\\subsection\*?\{([^}]+)\}", clean)
            if sub_m and current_section:
                current_section = (current_section[0], current_section[1], current_section[2] + 1)

            ssub_m = re.search(r"\\subsubsection\*?\{([^}]+)\}", clean)
            if ssub_m:
                findings.append(
                    Finding("FAIL", "S.12", "Structure", rel, idx, ssub_m.group(0),
                            "\\subsubsection detected; ZLab forbids subsubsections (use \\paragraph{} instead).")
                )

            # Language checks (L.2, L.5, L.6, L.8, L.10)
            for m in CONTRACTION_RE.finditer(clean):
                findings.append(
                    Finding("FAIL", "L.8", "Language", rel, idx, snippet(clean, m.start(), m.end()),
                            f"Contraction '{m.group(0)}' found; expand in formal academic prose.")
                )
            for m in BAD_EG_IE_RE.finditer(clean):
                findings.append(
                    Finding("FAIL", "L.10", "Language", rel, idx, snippet(clean, m.start(), m.end()),
                            f"Malformed '{m.group(0).strip()}'; use 'e.g.,' or 'i.e.,' with both periods and trailing comma.")
                )
            for m in UNSUPPORTED_BELIEF_RE.finditer(clean):
                # Check whether a citation exists in the same sentence, not merely elsewhere on the line
                sent_start = clean.rfind(".", 0, m.start()) + 1
                sent_end_dot = clean.find(".", m.end())
                sent_text = clean[sent_start : (sent_end_dot + 1 if sent_end_dot != -1 else len(clean))]
                if r"\cite" not in sent_text:
                    findings.append(
                        Finding("FAIL", "L.5", "Language", rel, idx, snippet(clean, m.start(), m.end()),
                                f"Claim '{m.group(0)}' lacks a citation in the same sentence; cite or rephrase.")
                    )
            for m in SELF_PRAISE_RE.finditer(clean):
                findings.append(
                    Finding("WARN", "L.2", "Language", rel, idx, snippet(clean, m.start(), m.end()),
                            f"Subjective self-praise word '{m.group(0)}'; prefer factual phrasing.")
                )
            for m in AI_CLICHE_RE.finditer(clean):
                findings.append(
                    Finding("WARN", "L.6", "Language", rel, idx, snippet(clean, m.start(), m.end()),
                            f"AI-cliche phrase '{m.group(0)}'; replace with plain, concrete wording.")
                )

            # Em-dashes (F.2)
            for m in EMDASH_RE.finditer(clean):
                emdash_hits.append((rel, idx, snippet(clean, m.start(), m.end())))

            # Over-bolding (F.3)
            for m in re.finditer(r"\\textbf\{([^}]+)\}", clean):
                if len(m.group(1).split()) >= 8 and r"\paragraph" not in clean:
                    findings.append(
                        Finding("WARN", "F.3", "Formatting", rel, idx, snippet(clean, m.start(), m.end()),
                                "Long bolded span (>=8 words); bold sparingly to preserve visual emphasis.")
                    )

            # Citations (C.5, C.8, collect keys)
            for m in NO_SPACE_CITE_RE.finditer(clean):
                findings.append(
                    Finding("FAIL", "C.8", "Citations", rel, idx, snippet(clean, m.start(), m.end()),
                            "Missing space before \\cite* command.")
                )
            for m in CITET_SUBJECT_RE.finditer(clean):
                findings.append(
                    Finding("WARN", "C.5", "Citations", rel, idx, snippet(clean, m.start(), m.end()),
                            "\\citep used before a verb (appears grammatical subject); likely should be \\citet.")
                )
            for m in re.finditer(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}", clean):
                for key in m.group(1).split(","):
                    k = key.strip()
                    if k:
                        cited_keys.add(k)

            # Vertical rules in tables (Figure Guide)
            tab_m = re.search(r"\\begin\{tabular\*?\}(?:\{[^}]*\})?\{([^}]+)\}", clean)
            if tab_m and "|" in tab_m.group(1):
                findings.append(
                    Finding("FAIL", "FIG-TAB", "Figures & Tables", rel, idx, tab_m.group(0),
                            "Vertical rule '|' detected in tabular column spec; ZLab/MAE standard forbids vertical lines.")
                )

            # \includegraphics path & format check
            for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", clean):
                img_ref = m.group(1).strip()
                stats["figures_included"] += 1
                cand = main_dir / img_ref
                exists = cand.is_file() or any(
                    (main_dir / f"{img_ref}{ext}").is_file() for ext in (".pdf", ".png", ".jpg", ".jpeg", ".eps")
                )
                if not exists:
                    findings.append(
                        Finding("FAIL", "FIG-PATH", "Figures & Tables", rel, idx, m.group(0),
                                f"Included figure file not found on disk: {img_ref}")
                    )
                elif cand.suffix.lower() in (".png", ".jpg", ".jpeg"):
                    findings.append(
                        Finding("INFO", "FIG-VEC", "Figures & Tables", rel, idx, m.group(0),
                                f"Raster image ({cand.suffix.lower()}); confirm it is a photo/sample or Track-B diagram (plots must be vector PDF).")
                    )

            # Labels & refs for figures/tables
            for m in re.finditer(r"\\label\{((?:fig|tab|table|figure)[^}]*)\}", clean, re.IGNORECASE):
                labels_defined[m.group(1)] = (rel, idx, m.group(0))
            for m in re.finditer(r"\\(?:c|C|auto|eq|page)?ref\{([^}]+)\}", clean):
                for rkey in m.group(1).split(","):
                    refs_used.add(rkey.strip())

            # Leftover TODO / FIXME (SUB.3)
            todo_m = re.search(r"\b(TODO|FIXME|TBD|XXX)\b", clean)
            if todo_m:
                findings.append(
                    Finding("FAIL", "SUB.3", "Submission", rel, idx, snippet(clean, todo_m.start(), todo_m.end()),
                            f"Leftover placeholder '{todo_m.group(1)}' in manuscript body.")
                )

        if current_section and current_section[2] == 1:
            findings.append(
                Finding("WARN", "S.12", "Structure", rel, current_section[1],
                        f"\\section{{{current_section[0]}}}",
                        f"Section '{current_section[0]}' contains only ONE \\subsection; merge or add another subsection.")
            )

    # Related Work position check (S.8)
    sec_names_lower = [s[0].lower() for s in sections_order]
    for i, name in enumerate(sec_names_lower):
        if "related work" in name and i == 1 and len(sections_order) >= 4:
            findings.append(
                Finding("INFO", "S.8", "Structure", sections_order[i][1], sections_order[i][2],
                        f"\\section{{{sections_order[i][0]}}}",
                        "Related Work appears right after Introduction; ZLab recommends moving it before Conclusion unless strictly prerequisite.")
            )

    # Em-dash summary (F.2)
    if len(emdash_hits) > 3:
        for rel, ln, snip in emdash_hits:
            findings.append(
                Finding("WARN", "F.2", "Formatting", rel, ln, snip,
                        f"Em-dash found ({len(emdash_hits)} total in manuscript); ZLab warns against frequent em-dashes (especially AI-generated ones).")
            )

    # Hyphenation consistency (F.1)
    joined_all = "\n".join(all_clean_text_parts)
    for form_a, form_b in HYPHEN_PAIRS:
        ca = len(re.findall(rf"\b{re.escape(form_a)}\b", joined_all, re.IGNORECASE))
        cb = len(re.findall(rf"\b{re.escape(form_b)}\b", joined_all, re.IGNORECASE))
        if ca > 0 and cb > 0:
            findings.append(
                Finding("WARN", "F.1", "Formatting", "(whole paper)", 0, f"{form_a} vs {form_b}",
                        f"Inconsistent spelling: '{form_a}' ({ca}x) vs '{form_b}' ({cb}x). Standardize across the paper.")
            )

    # Unreferenced figure/table labels
    for lbl, (rel, ln, raw) in labels_defined.items():
        if lbl not in refs_used:
            findings.append(
                Finding("FAIL", "FIG-REF", "Figures & Tables", rel, ln, raw,
                        f"Label '{lbl}' is never referenced in body text; every figure/table must be cited at least once.")
            )

    if comment_lines_count > 10:
        findings.append(
            Finding("INFO", "SUB.3", "Submission", "(whole paper)", 0, "% comments",
                    f"{comment_lines_count} commented-out lines inside document body; strip sensitive/draft comments before arXiv source upload.")
        )

    stats["cited_keys"] = len(cited_keys)
    return findings, cited_keys, stats


def parse_bib_entries(bib_path: Path) -> List[Dict[str, str]]:
    text = bib_path.read_text(encoding="utf-8", errors="replace")
    entries: List[Dict[str, str]] = []
    pattern = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.IGNORECASE)
    matches = list(pattern.finditer(text))
    for i, m in enumerate(matches):
        etype = m.group(1).lower()
        if etype in ("comment", "preamble", "string"):
            continue
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[start:end]
        line_no = text.count("\n", 0, start) + 1
        entry: Dict[str, str] = {
            "type": etype,
            "key": m.group(2).strip(),
            "line": str(line_no),
            "raw": block,
        }
        for field in ("title", "booktitle", "journal", "year", "pages", "volume", "number", "eprint"):
            fm = re.search(rf"\b{field}\s*=\s*(?:\{{((?:[^{{}}]|\{{[^{{}}]*\}})*)\}}|\"([^\"]*)\"|(\d+))", block, re.IGNORECASE)
            if fm:
                entry[field] = (fm.group(1) or fm.group(2) or fm.group(3) or "").strip()
        entries.append(entry)
    return entries


def audit_bib(bib_files: List[Path], cited_keys: set) -> Tuple[List[Finding], Dict[str, int]]:
    findings: List[Finding] = []
    stats = {"bib_entries": 0, "arxiv_entries": 0}
    if not bib_files:
        findings.append(
            Finding("INFO", "C.6", "Citations", "(no .bib)", 0, "\\bibliography",
                    "No .bib file detected; pass --bib explicitly if bibliography lives elsewhere.")
        )
        return findings, stats

    seen_keys: Dict[str, Tuple[str, int]] = {}
    seen_titles: Dict[str, Tuple[str, str, int]] = {}

    for bf in bib_files:
        entries = parse_bib_entries(bf)
        stats["bib_entries"] += len(entries)
        for e in entries:
            key = e["key"]
            ln = int(e["line"])
            # Duplicate key (C.7)
            if key in seen_keys:
                findings.append(
                    Finding("FAIL", "C.7", "Citations", bf.name, ln, key,
                            f"Duplicate BibTeX key '{key}' (also in {seen_keys[key][0]}:{seen_keys[key][1]}).")
                )
            else:
                seen_keys[key] = (bf.name, ln)

            # Duplicate normalized title (C.7)
            norm_title = re.sub(r"[^a-z0-9]+", "", e.get("title", "").lower())
            if len(norm_title) >= 15:
                if norm_title in seen_titles:
                    prev_key, prev_file, prev_ln = seen_titles[norm_title]
                    findings.append(
                        Finding("FAIL", "C.7", "Citations", bf.name, ln, e.get("title", key)[:60],
                                f"Possible duplicate paper title: '{key}' matches '{prev_key}' ({prev_file}:{prev_ln}).")
                    )
                else:
                    seen_titles[norm_title] = (key, bf.name, ln)

            # Only enforce strict style checks on actually cited entries (or all if no cites parsed)
            is_cited = (not cited_keys) or (key in cited_keys)
            if not is_cited:
                continue

            # Conference entries carrying pages/volume or verbose proceedings titles (C.6)
            if e["type"] == "inproceedings":
                extra = [f for f in ("pages", "volume", "number") if e.get(f)]
                if extra:
                    findings.append(
                        Finding("WARN", "C.6", "Citations", bf.name, ln, key,
                                f"Conference entry '{key}' includes {', '.join(extra)}; ZLab strips pages/volume/number for clean references.")
                    )
                bt = e.get("booktitle", "")
                if len(bt) > 25 and re.search(r"proceedings|conference|international", bt, re.IGNORECASE):
                    findings.append(
                        Finding("WARN", "C.6", "Citations", bf.name, ln, bt[:60],
                                f"Verbose booktitle in '{key}'; ZLab recommends 4-letter conference acronym (e.g., CVPR, ICML, NeurIPS, ICLR).")
                    )

            # arXiv entries requiring Phase 5 publication upgrade check (C.6)
            venue_str = f"{e.get('journal', '')} {e.get('booktitle', '')} {e.get('eprint', '')}".lower()
            if "arxiv" in venue_str or "corr" in venue_str:
                stats["arxiv_entries"] += 1
                findings.append(
                    Finding("INFO", "C.6", "Citations", bf.name, ln, key,
                            f"arXiv entry '{key}' ({e.get('year', '?')}): verify in Phase 5 whether it has been formally published.")
                )

    # Missing cite definitions
    for ck in sorted(cited_keys):
        if ck not in seen_keys:
            findings.append(
                Finding("FAIL", "C.2", "Citations", "(tex vs bib)", 0, ck,
                        f"Citation key '{ck}' used in .tex but not found in any loaded .bib file.")
            )

    if stats["bib_entries"] < 40:
        findings.append(
            Finding("INFO", "C.3", "Citations", "(bibliography)", 0, "total references",
                    f"Only {stats['bib_entries']} total bib entries found (ZLab reference benchmark: 60+ typical, 90+ in mainstream ML/CV).")
        )

    return findings, stats


def render_markdown(tex_path: Path, findings: List[Finding], stats: Dict[str, int]) -> str:
    counts = Counter(f.severity for f in findings)
    lines = [
        "# Phase 2: Deterministic LaTeX & BibTeX Audit Report",
        "",
        "> **Disclaimer**: Automated deterministic checks can produce false positives or miss context-dependent issues. Verify every finding before editing.",
        "",
        f"- **Target**: `{tex_path}`",
        f"- **Summary**: 🔴 FAIL: **{counts['FAIL']}** | 🟡 WARN: **{counts['WARN']}** | 🟢 PASS: **{counts['PASS']}** | 🔵 INFO: **{counts['INFO']}**",
        f"- **Stats**: Cited keys: `{stats.get('cited_keys', 0)}` | Bib entries: `{stats.get('bib_entries', 0)}` | arXiv entries to verify: `{stats.get('arxiv_entries', 0)}` | Included figures: `{stats.get('figures_included', 0)}`",
        "",
    ]

    by_cat: Dict[str, List[Finding]] = defaultdict(list)
    for f in findings:
        by_cat[f.category].append(f)

    severity_rank = {"FAIL": 0, "WARN": 1, "INFO": 2, "PASS": 3}
    for cat in sorted(by_cat.keys()):
        lines.append(f"## {cat}")
        lines.append("")
        ordered = sorted(by_cat[cat], key=lambda x: (severity_rank.get(x.severity, 9), x.rule, x.file, x.line))
        for f in ordered:
            badge = SEVERITY_BADGE.get(f.severity, f.severity)
            loc = f"`{f.file}` (L{f.line})" if f.line else f"`{f.file}`"
            lines.append(f"- {badge} **[{f.rule}]** {loc} — Search: `\"{f.search}\"` — {f.message}")
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="CCF Paper Forge Phase 2 Deterministic LaTeX & BibTeX Auditor")
    parser.add_argument("--tex", required=True, help="Path to main .tex file")
    parser.add_argument("--bib", action="append", default=[], help="Optional explicit .bib path(s)")
    parser.add_argument("--out", default="phase2_results.md", help="Output Markdown report path")
    parser.add_argument("--json", dest="json_out", default=None, help="Optional JSON report path")
    args = parser.parse_args()

    main_tex = Path(args.tex).resolve()
    if not main_tex.is_file():
        print(f"ERROR: TeX file not found: {main_tex}", file=sys.stderr)
        return 2

    tex_files = collect_tex_files(main_tex)
    bib_files = find_bib_files(tex_files, main_tex.parent, args.bib)

    tex_findings, cited_keys, tex_stats = audit_tex(tex_files, main_tex.parent)
    bib_findings, bib_stats = audit_bib(bib_files, cited_keys)

    all_findings = tex_findings + bib_findings
    merged_stats = {**tex_stats, **bib_stats}

    md = render_markdown(main_tex, all_findings, merged_stats)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(md, encoding="utf-8")

    if args.json_out:
        jpath = Path(args.json_out)
        jpath.parent.mkdir(parents=True, exist_ok=True)
        jpath.write_text(
            json.dumps(
                {"stats": merged_stats, "findings": [asdict(f) for f in all_findings]},
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    counts = Counter(f.severity for f in all_findings)
    print(
        f"[OK] Audited {len(tex_files)} .tex file(s) & {len(bib_files)} .bib file(s) -> {out_path.resolve()} "
        f"(FAIL={counts['FAIL']}, WARN={counts['WARN']}, INFO={counts['INFO']}, PASS={counts['PASS']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
