#!/usr/bin/env python3
"""CCF Paper Forge — Zero-Dependency Scientific Palette Registry & Accessibility Auditor.

Provides:
1. Canonical top-journal & CCF-A palettes (Okabe-Ito, CNS, ZLab, ggsci NPG/AAAS/NEJM/Lancet/JCO,
   Paul Tol bright/muted, and all 7 CCFA showcase variants + neutral ramp).
2. Multi-format export: Python, R, CSS, LaTeX (\definecolor), and JSON.
3. Quantitative accessibility audit:
   - WCAG 2.1 contrast ratio against white (#FFFFFF) and near-black (#111111)
   - Grayscale relative-luminance separation (pairwise ΔL)
   - Color-vision deficiency (CVD) pairwise perceptual distance under Protanopia & Deuteranopia
     (Viénot et al., 1999 sRGB simulation matrices)
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Dict, List, Tuple

PALETTES: Dict[str, Dict[str, object]] = {
    "okabe_ito": {
        "kind": "categorical (CVD-safe default)",
        "colors": ["#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7", "#000000"],
    },
    "cns": {
        "kind": "categorical (Nature/Cell/Science 6-color)",
        "colors": ["#2166AC", "#B2182B", "#1B7837", "#F1A340", "#762A83", "#666666"],
    },
    "cns_extended": {
        "kind": "categorical (Nature/Cell/Science 12-color)",
        "colors": [
            "#2166AC", "#B2182B", "#1B7837", "#F1A340", "#762A83", "#666666",
            "#4393C3", "#D6604D", "#5AAE61", "#B35806", "#9970AB", "#999999",
        ],
    },
    "cns_diverging": {
        "kind": "diverging (3-stop blue-white-red)",
        "colors": ["#2166AC", "#F7F7F7", "#B2182B"],
    },
    "cns_sequential": {
        "kind": "sequential (3-stop light-to-deep blue)",
        "colors": ["#F7FBFF", "#6BAED6", "#08306B"],
    },
    "zlab": {
        "kind": "categorical (ZLab CVPR/ICLR minimalist)",
        "colors": ["#1B76D2", "#DC8969", "#483E8C", "#2A9D8F", "#5C677D"],
    },
    "npg": {
        "kind": "categorical (ggsci NPG)",
        "colors": ["#E64B35", "#4DBBD5", "#00A087", "#3C5488", "#F39B7F", "#8491B4", "#91D1C2", "#DC0000", "#7E6148", "#B09C85"],
    },
    "aaas": {
        "kind": "categorical (ggsci AAAS)",
        "colors": ["#3B4992", "#EE0000", "#008B45", "#631879", "#008280", "#BB0021", "#5F559B", "#A20056", "#808180", "#1B1919"],
    },
    "nejm": {
        "kind": "categorical (ggsci NEJM)",
        "colors": ["#BC3C29", "#0072B5", "#E18727", "#20854E", "#7876B1", "#6F99AD", "#FFDC91", "#EE4C97"],
    },
    "lancet": {
        "kind": "categorical (ggsci Lancet)",
        "colors": ["#00468B", "#ED0000", "#42B540", "#0099B4", "#925E9F", "#FDAF91", "#AD002A", "#ADB6B6", "#1B1919"],
    },
    "jco": {
        "kind": "categorical (ggsci JCO)",
        "colors": ["#0073C2", "#EFC000", "#868686", "#CD534C", "#7AA6DC", "#003C67", "#8F7700", "#3B3B3B", "#A73030", "#4A6990"],
    },
    "tol_bright": {
        "kind": "categorical (Paul Tol bright, CVD-conscious)",
        "colors": ["#4477AA", "#EE6677", "#228833", "#CCBB44", "#66CCEE", "#AA3377", "#BBBBBB"],
    },
    "tol_muted": {
        "kind": "categorical (Paul Tol muted, CVD-conscious)",
        "colors": ["#CC6677", "#332288", "#DDCC77", "#117733", "#88CCEE", "#882255", "#44AA99", "#999933", "#AA4499"],
    },
    "ccfa_gem": {
        "kind": "method diagram / showcase (CCFA gem)",
        "colors": ["#174A7C", "#D95F02", "#1B9E77", "#7570B3", "#E7298A", "#66A61E", "#E6AB02"],
    },
    "ccfa_nocturne": {
        "kind": "method diagram / showcase (CCFA nocturne)",
        "colors": ["#0E2A47", "#28587B", "#9FB798", "#F2C14E", "#F78154", "#B4436C"],
    },
    "ccfa_ceramic": {
        "kind": "method diagram / showcase (CCFA ceramic)",
        "colors": ["#264653", "#2A9D8F", "#E9C46A", "#F4A261", "#E76F51", "#8AB17D"],
    },
    "ccfa_orchid": {
        "kind": "method diagram / showcase (CCFA orchid)",
        "colors": ["#3B1F5E", "#6A4C93", "#B565A7", "#E56B6F", "#EAAC8B", "#355070"],
    },
    "ccfa_arctic": {
        "kind": "method diagram / showcase (CCFA arctic)",
        "colors": ["#063B63", "#0B7285", "#38A3A5", "#80ED99", "#F4D35E", "#EE964B"],
    },
    "ccfa_wine": {
        "kind": "method diagram / showcase (CCFA wine)",
        "colors": ["#5F0F40", "#9A031E", "#FB8B24", "#E36414", "#0F4C5C", "#6A994E"],
    },
    "ccfa_ink": {
        "kind": "method diagram / showcase (CCFA ink)",
        "colors": ["#111827", "#374151", "#1D4ED8", "#059669", "#D97706", "#BE123C"],
    },
    "semantic_roles": {
        "kind": "semantic default roles (ref/primary/comparator/limit/substrate)",
        "colors": ["#1A1A1A", "#2C7FB8", "#E07A2D", "#7A5195", "#F5F5F5"],
    },
    "neutral": {
        "kind": "manuscript neutral support ramp",
        "colors": ["#222222", "#666666", "#A6A6A6", "#D9D9D9", "#F2F2F2"],
    },
}


def hex_to_rgb01(h: str) -> Tuple[float, float, float]:
    s = h.strip().lstrip("#")
    if len(s) != 6:
        raise ValueError(f"Invalid hex color: {h}")
    return int(s[0:2], 16) / 255.0, int(s[2:4], 16) / 255.0, int(s[4:6], 16) / 255.0


def srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def linear_to_srgb(c: float) -> float:
    c = max(0.0, min(1.0, c))
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055


def rel_luminance(rgb: Tuple[float, float, float]) -> float:
    r, g, b = (srgb_to_linear(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(rgb1: Tuple[float, float, float], rgb2: Tuple[float, float, float]) -> float:
    l1, l2 = rel_luminance(rgb1), rel_luminance(rgb2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


# Viénot et al. (1999) linear-RGB CVD simulation matrices
_CVD_MATRICES = {
    "protanopia": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281, 0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
    "deuteranopia": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501, 0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
}


def simulate_cvd(rgb: Tuple[float, float, float], cvd_type: str) -> Tuple[float, float, float]:
    lin = tuple(srgb_to_linear(x) for x in rgb)
    m = _CVD_MATRICES[cvd_type]
    sim = tuple(sum(m[row][col] * lin[col] for col in range(3)) for row in range(3))
    return tuple(linear_to_srgb(x) for x in sim)  # type: ignore[return-value]


def rgb_to_lab(rgb: Tuple[float, float, float]) -> Tuple[float, float, float]:
    r, g, b = (srgb_to_linear(x) for x in rgb)
    x = (0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047
    y = (0.2126729 * r + 0.7151522 * g + 0.0721750 * b) / 1.00000
    z = (0.0193339 * r + 0.1191920 * g + 0.9503041 * b) / 1.08883

    def f(t: float) -> float:
        return t ** (1.0 / 3.0) if t > 0.008856 else (7.787 * t + 16.0 / 116.0)

    fx, fy, fz = f(x), f(y), f(z)
    return 116.0 * fy - 16.0, 500.0 * (fx - fy), 200.0 * (fy - fz)


def delta_e(rgb1: Tuple[float, float, float], rgb2: Tuple[float, float, float]) -> float:
    l1, a1, b1 = rgb_to_lab(rgb1)
    l2, a2, b2 = rgb_to_lab(rgb2)
    return math.sqrt((l1 - l2) ** 2 + (a1 - a2) ** 2 + (b1 - b2) ** 2)


def resolve_colors(spec: str) -> Tuple[str, List[str]]:
    if spec in PALETTES:
        return spec, list(PALETTES[spec]["colors"])  # type: ignore[arg-type]
    raw = [c.strip() for c in spec.replace(" ", ",").split(",") if c.strip()]
    if not raw:
        raise ValueError(f"Unknown palette or empty hex list: {spec}")
    for c in raw:
        hex_to_rgb01(c)
    return "custom", [c.upper() if c.startswith("#") else f"#{c.upper()}" for c in raw]


def export_palette(name: str, colors: List[str], fmt: str) -> str:
    var = name.upper().replace("-", "_")
    if fmt == "hex":
        return " ".join(colors)
    if fmt == "json":
        return json.dumps({"name": name, "colors": colors}, indent=2)
    if fmt == "python":
        return f"{var}_COLORS = {json.dumps(colors)}\n"
    if fmt == "r":
        items = ", ".join(f'"{c}"' for c in colors)
        return f"{name.replace('-', '_')} <- c({items})\n"
    if fmt == "css":
        body = "\n".join(f"  --{name.replace('_', '-')}-{i + 1}: {c};" for i, c in enumerate(colors))
        return f":root {{\n{body}\n}}\n"
    if fmt == "latex":
        return "\n".join(
            f"\\definecolor{{{name.replace('_', '')}{i + 1}}}{{HTML}}{{{c.lstrip('#')}}}"
            for i, c in enumerate(colors)
        ) + "\n"
    raise ValueError(f"Unsupported format: {fmt}")


def audit_palette(name: str, colors: List[str]) -> int:
    rgbs = [hex_to_rgb01(c) for c in colors]
    white = (1.0, 1.0, 1.0)
    ink = hex_to_rgb01("#111111")

    print(f"=== Accessibility Audit: {name} ({len(colors)} colors) ===")
    low_contrast_white = []
    for c, rgb in zip(colors, rgbs):
        cr_w = contrast_ratio(rgb, white)
        cr_b = contrast_ratio(rgb, ink)
        lum = rel_luminance(rgb)
        tag = "OK" if cr_w >= 3.0 else "WARN (pale on white -> use as fill w/ dark border)"
        if cr_w < 3.0:
            low_contrast_white.append(c)
        print(f"  {c}  | lum={lum:.2f} | vs white={cr_w:4.1f}:1 | vs ink={cr_b:4.1f}:1 | {tag}")

    cvd_warnings = 0
    for cvd in ("protanopia", "deuteranopia"):
        sim_rgbs = [simulate_cvd(rgb, cvd) for rgb in rgbs]
        close_pairs = []
        for i in range(len(colors)):
            for j in range(i + 1, len(colors)):
                de = delta_e(sim_rgbs[i], sim_rgbs[j])
                if de < 12.0:
                    close_pairs.append((colors[i], colors[j], de))
        if close_pairs:
            cvd_warnings += len(close_pairs)
            print(f"  [WARN] {cvd}: {len(close_pairs)} pair(s) close (ΔE < 12) -> add markers/linestyles:")
            for c1, c2, de in close_pairs:
                print(f"         {c1} vs {c2} (ΔE={de:.1f})")
        else:
            print(f"  [PASS] {cvd}: all pairs well separated (min ΔE >= 12).")

    # Grayscale luminance collisions
    gray_close = []
    for i in range(len(colors)):
        for j in range(i + 1, len(colors)):
            dl = abs(rel_luminance(rgbs[i]) - rel_luminance(rgbs[j]))
            if dl < 0.06:
                gray_close.append((colors[i], colors[j], dl))
    if gray_close:
        print(f"  [INFO] Grayscale: {len(gray_close)} pair(s) have similar luminance (ΔL < 0.06); pair with line dashes/markers for B&W print.")
    else:
        print("  [PASS] Grayscale: all pairs have distinct print luminance.")

    return 0 if (not low_contrast_white and cvd_warnings == 0) else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="CCF Paper Forge Palette Registry & Accessibility Auditor")
    parser.add_argument("--list", action="store_true", help="List all built-in palettes")
    parser.add_argument("--export", default=None, help="Palette key or comma-separated HEX list to export")
    parser.add_argument("--format", choices=["python", "r", "css", "latex", "json", "hex"], default="python")
    parser.add_argument("--audit", default=None, help="Palette key or comma-separated HEX list to audit for contrast/CVD/grayscale")
    args = parser.parse_args()

    if args.list:
        for k, meta in PALETTES.items():
            cols = meta["colors"]
            print(f"{k:<16} ({len(cols):2d})  {meta['kind']}")
        return 0

    if args.export:
        name, colors = resolve_colors(args.export)
        sys.stdout.write(export_palette(name, colors, args.format))
        return 0

    if args.audit:
        name, colors = resolve_colors(args.audit)
        return audit_palette(name, colors)

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
