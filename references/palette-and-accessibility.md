# Palette & Accessibility Specification

Core backbone from `ccf-visual-composer/references/palette-and-accessibility.md`, supplemented with journal guardrails from `academic-figure-skill`, `polish-sci-figures`, and Princeton ZLab `figure-guide`.

> **First Principle**: Color is **evidence encoding**, not decoration. Every chosen palette must survive color-vision deficiency (CVD), grayscale printing, single-column conference shrinkage, and projector compression.

---

## 1. Default Palette Policy (By Task & Data Type)

| Task / Encoding | Default Palette | Approved Alternatives |
| :--- | :--- | :--- |
| **Categorical quantitative evidence** | **`okabe_ito`** (Color Universal Design, CVD-safe) | `cns` (Nature/Cell/Science 6/12-color), `zlab` (CVPR/ICLR 3-color), `tol_bright`, `tol_muted`, `npg` |
| **Track B method / architecture diagrams** | **`ccfa_*` showcase variants** (2–4 chromatic roles + 8–15% tint fills) | `okabe_ito`, `zlab` |
| **Track A minimalist vector diagrams** | **`zlab`** (`#1b76d2`, `#dc8969`, `#483e8c`) + pure black `#111111` | `ccfa_ink`, `cns` (DyT dark-fill + white-text accent allowed) |
| **Sequential ordered data** (density, confidence, intensity) | Perceptually uniform **`batlow` / `lajolla` / `tokyo` / `oslo`** or Matplotlib `viridis` / `cividis` | `cns_seq` (`#F7FBFF → #6BAED6 → #08306B`) |
| **Diverging signed data** (log2FC, z-score, correlation, Δ-metric) | **`vik` / `roma` / `broc` / `cork`** or `cns_div` (`#2166AC ↔ #F7F7F7 ↔ #B2182B`) centered at true zero | Blue–orange diverging maps (avoid red–green heatmaps) |
| **Non-significant / background / secondary baselines** | Neutral manuscript grays (`#666666`, `#999999`, `#A6A6A6`, `alpha=0.25` below signal layers) | `neutral` support ramp |

---

## 2. Canonical HEX Palettes (Exportable via `scripts/palette_tool.py`)

### Core Qualitative & Journal Sets
- **`okabe_ito`** (CVD-safe default): `#E69F00` `#56B4E9` `#009E73` `#F0E442` `#0072B2` `#D55E00` `#CC79A7` `#000000`
- **`cns`** (Nature/Cell/Science restrained 6-color): `#2166AC` `#B2182B` `#1B7837` `#F1A340` `#762A83` `#666666`  
  *(Extended 12-color adds: `#4393C3` `#D6604D` `#5AAE61` `#B35806` `#9970AB` `#999999`)*
- **`zlab`** (CVPR/ICLR/NeurIPS minimalist): `#1B76D2` `#DC8969` `#483E8C` `#2A9D8F` `#5C677D`
- **`npg`** (ggsci Nature Publishing Group): `#E64B35` `#4DBBD5` `#00A087` `#3C5488` `#F39B7F` `#8491B4` `#91D1C2` `#DC0000` `#7E6148` `#B09C85`
- **`neutral`** (manuscript ink & substrate support): `#222222` `#666666` `#A6A6A6` `#D9D9D9` `#F2F2F2`

### Additional Journal & Accessible Sets (From `ccf-visual-composer`)
*(Journal names identify `ggsci` / Paul Tol names, not official venue mandates—always verify actual rendered colors at final size.)*

| Key | HEX Sequence | Best Use & Guardrail |
| :--- | :--- | :--- |
| `aaas` | `#3B4992` `#EE0000` `#008B45` `#631879` `#008280` `#BB0021` `#5F559B` `#A20056` `#808180` `#1B1919` | Saturated method comparisons; add markers/labels for similar dark hues. |
| `nejm` | `#BC3C29` `#0072B5` `#E18727` `#20854E` `#7876B1` `#6F99AD` `#FFDC91` `#EE4C97` | Warm/cool ablation & cohort contrast; outline pale yellow `#FFDC91`. |
| `lancet` | `#00468B` `#ED0000` `#42B540` `#0099B4` `#925E9F` `#FDAF91` `#AD002A` `#ADB6B6` `#1B1919` | Grouped response highlights; pair red/green with a second visual cue. |
| `jco` | `#0073C2` `#EFC000` `#868686` `#CD534C` `#7AA6DC` `#003C67` `#8F7700` `#3B3B3B` `#A73030` `#4A6990` | Blue/gold/red forest & benchmark plots; avoid adjacent thin blues. |
| `tol_bright` | `#4477AA` `#EE6677` `#228833` `#CCBB44` `#66CCEE` `#AA3377` `#BBBBBB` | Compact CVD-conscious curve/point set (Paul Tol). |
| `tol_muted` | `#CC6677` `#332288` `#DDCC77` `#117733` `#88CCEE` `#882255` `#44AA99` `#999933` `#AA4499` | High-category multi-panel comparisons; darken outlines on pale fills. |

### CCFA Showcase Variants (Primary Pool for Track B Method & Architecture Diagrams)

| Key | HEX Sequence | Visual Character |
| :--- | :--- | :--- |
| `ccfa_gem` | `#174A7C` `#D95F02` `#1B9E77` `#7570B3` `#E7298A` `#66A61E` `#E6AB02` | Clear blue/orange with green & violet accents; distinct branches. |
| `ccfa_nocturne` | `#0E2A47` `#28587B` `#9FB798` `#F2C14E` `#F78154` `#B4436C` | Deep blue, sage, amber, coral; strong hierarchy on light canvas. |
| `ccfa_ceramic` | `#264653` `#2A9D8F` `#E9C46A` `#F4A261` `#E76F51` `#8AB17D` | Teal, sand, terracotta; calm grouped modules & warm focal objects. |
| `ccfa_orchid` | `#3B1F5E` `#6A4C93` `#B565A7` `#E56B6F` `#EAAC8B` `#355070` | Plum, mauve, peach; contribution emphasis with subdued context. |
| `ccfa_arctic` | `#063B63` `#0B7285` `#38A3A5` `#80ED99` `#F4D35E` `#EE964B` | Blue/teal with lime & amber; spatial/temporal pipelines. |
| `ccfa_wine` | `#5F0F40` `#9A031E` `#FB8B24` `#E36414` `#0F4C5C` `#6A994E` | Burgundy, orange, dark teal; warm focal mechanism + cool support. |
| `ccfa_ink` | `#111827` `#374151` `#1D4ED8` `#059669` `#D97706` `#BE123C` | Dark ink neutrals with crisp blue/green/warm accents; restrained. |

**Track B Diagram Rule**: Assign roles explicitly (**dark ink**, **primary contribution**, **supporting branches**, **neutral context**, **8–15% tint group fills** over white). Use **2–4 chromatic roles** per architecture diagram—never dump every swatch onto one canvas—and embed **explicit HEX values** inside generation prompts instead of vague palette names.

---

## 3. Semantic Color & Data-Integrity Rules

1. **Optional Default Role Map** (when no project/template mapping exists):
   - Reference / target / ink: `#1A1A1A`
   - Primary method / hero result: `#2C7FB8` (or `#2166AC` / `#1B76D2`)
   - Comparator / ablation: `#E07A2D` (or `#DC8969`)
   - Limit / constraint / auxiliary family: `#7A5195` (or `#483E8C`)
   - Neutral substrate / container fill: `#F5F5F5`
2. **Global Entity–Color Lock**: Bind each entity ID (model, baseline, ablation, cohort) to one fixed color across **all panels, main text, appendix, tables, and slides**. Panel reordering must never reassign colors. Secondary baselines may use neutral gray.
3. **Saturated Accent Area Budget**: Reserve vivid red (`#B2182B` / `#D55E00` / `#BE123C`) for small focal highlights, thresholds, or the single strongest emphasis—avoid giant saturated red blocks that look alarmist in print.
4. **Strict Redundant Encoding**: Never rely on red vs. green (or hue alone) for critical distinctions. Pair color with **line styles** (solid primary ~1.5–2.2 pt, dashed/dash-dot comparator), **distinct marker shapes**, **direct labels**, or **panel ordering**.
5. **Heatmap & Scale Discipline**:
   - Comparable heatmaps must share explicit `vmin`/`vmax`, unit, transformation, and true center.
   - Never let a narrow observed range collapse into an unreadable single-color block; explicitly declare any quantile clipping or centering rule.
   - Missing (`NaN`) cells must carry a distinct missing-data color/hatch, never the color of `0`. Reject invalid values rather than silently clipping.
   - Never interpolate a qualitative categorical palette into a quantitative heatmap.

---

## 4. Banned Default Palettes (Release Failure)

Reject these raw defaults in final publication figures (supplemented from `academic-figure-skill`):
- `jet`, `rainbow`, `hsv`, `gist_rainbow` (non-monotonic luminance, severe CVD distortion)
- Matplotlib `tab10`, `tab20`; Seaborn default `deep`, `muted`, `pastel`, `bright`, `dark`, `colorblind`
- `ggplot2` default `hue_pal()`, Excel default theme, raw ColorBrewer `Set1`/`Set2`/`Set3`/`Paired` without contrast/luminance curation
- Low-contrast pastels on thin lines or text; colored text on saturated backgrounds

---

## 5. Accessibility, Typography & Export Gate

Harmonized across `ccf-visual-composer`, `polish-sci-figures`, and ZLab `figure-guide`:

- **Font Family**: Default to **Arial / Helvetica** sans-serif across every visible object (axes, ticks, legends, colorbars, annotations, mathtext). Switch globally to **Times New Roman** only when required by the venue or user; never mix font families or accept silent font fallback. *(Set `mathtext.rm/it/bf` to match the chosen font.)*
- **CJK Support**: Pair with an installed CJK sans (`Noto Sans CJK SC` / `Microsoft YaHei` / `Source Han Sans SC`) or CJK serif (`Noto Serif CJK SC` / `SimSun`) matching the Latin style; verify zero missing-glyph boxes.
- **Scientific Notation**: Use true Unicode/live sub/superscripts (`IC₅₀`, `log₂`, `10⁻⁴`, `×`, `−`, `±`), italicize only statistic symbols (*P*, *n*, *r*, *t*, *F*), keep numbers and units upright with spacing (`AUC = 0.84`, `P < 0.001`).
- **Vector & Live Text**: Embed TrueType fonts (`pdf.fonttype = 42`, `ps.fonttype = 42`) and keep SVG text live (`svg.fonttype = "none"`, continuous phrases). Do not call an SVG editable if it wraps a raster heatmap/PNG.
- **Monochrome & CVD Audit**: Run `scripts/palette_tool.py --audit <palette>` before locking colors, and visually inspect the compiled figure at **100% print width** in both grayscale and CVD simulation.

---

## 6. Quick CLI Commands (`scripts/palette_tool.py`)

```bash
# List all built-in palettes
python3 scripts/palette_tool.py --list

# Export a palette for Python, R, CSS, LaTeX, or JSON
python3 scripts/palette_tool.py --export ccfa_ceramic --format python
python3 scripts/palette_tool.py --export okabe_ito --format latex

# Audit a built-in palette or custom HEX list for WCAG contrast, grayscale & CVD safety
python3 scripts/palette_tool.py --audit okabe_ito
python3 scripts/palette_tool.py --audit "#1B76D2,#DC8969,#483E8C,#666666"
```
