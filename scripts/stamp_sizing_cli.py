#!/usr/bin/env python3
"""Zero-dependency CNC metal stamp engineering CLI (CC BY 4.0 · Velt & Forge).

Computes clear cocktail ice clearance, veg-tan leather arbor press tonnage,
and 1:1 printable millimeter SVG stamp templates from open workshop math.

Online interactive calculators:
  https://veltandforge.com/studio/
  https://veltandforge.com/tools/ice-cube-size-calculator
  https://veltandforge.com/tools/arbor-press-leather-stamp-calculator
  https://veltandforge.com/tools/printable-stamp-size-template-generator
"""
from __future__ import annotations

import argparse
import json
import math
import sys

ICE_STAMPS = [
    {"id": 38, "mm": 38.1, "inches": "1.5", "price_brass_usd": 69},
    {"id": 50, "mm": 50.8, "inches": "2.0", "price_brass_usd": 89},
    {"id": 63, "mm": 63.5, "inches": "2.5", "price_brass_usd": 109},
]
ICE_GLASS_GAP_MM = 8.0
ICE_EDGE_MARGIN_MM = 4.0

LEATHER_PSI = {
    "3-4oz": (900, 1100),
    "5-6oz": (1050, 1250),
    "7-9oz": (1200, 1450),
    "10-12oz": (1400, 1650),
}


def floor_mm(n: float) -> float:
    return math.floor(n * 10.0) / 10.0


def calc_ice_fit(glass_inner_mm: float, fmt: str = "cube", flat_diameter_mm: float = 0.0, material: str = "brass") -> dict:
    d = max(50.0, min(110.0, float(glass_inner_mm)))
    if fmt == "sphere":
        w = floor_mm(d - ICE_GLASS_GAP_MM)
        l = w
        flat = float(flat_diameter_mm) if 0 < flat_diameter_mm <= w else 0.0
    elif fmt == "block":
        w = floor_mm((d - ICE_GLASS_GAP_MM) / math.sqrt(3.25))
        l = floor_mm(w * 1.5)
        flat = w
    else:
        fmt = "cube"
        w = floor_mm((d - ICE_GLASS_GAP_MM) / math.sqrt(2.0))
        l = w
        flat = w

    chosen = None
    for st in reversed(ICE_STAMPS):
        if flat >= st["mm"] + ICE_EDGE_MARGIN_MM * 2.0:
            chosen = st
            break

    return {
        "glass_inner_mm": d,
        "format": fmt,
        "material": "steel" if material == "steel" else "brass",
        "ice_width_mm": w,
        "ice_length_mm": l,
        "flat_face_mm": flat,
        "recommended_stamp_mm": chosen["mm"] if chosen else None,
        "recommended_tier_in": chosen["inches"] if chosen else None,
        "max_artwork_mm": round(chosen["mm"] - ICE_EDGE_MARGIN_MM * 2.0, 1) if chosen else 0.0,
        "dwell_seconds": "4-5" if material == "steel" else "2-3",
        "interactive_tool": "https://veltandforge.com/tools/ice-cube-size-calculator",
    }


def calc_arbor_tonnage(width_mm: float, height_mm: float, leather_weight: str = "7-9oz", coverage_pct: float = 45.0) -> dict:
    w_in = max(0.3, float(width_mm) / 25.4)
    h_in = max(0.3, float(height_mm) / 25.4)
    cov = max(15.0, min(90.0, float(coverage_pct))) / 100.0
    psi_lo, psi_hi = LEATHER_PSI.get(leather_weight, LEATHER_PSI["7-9oz"])
    eff_area_sq_in = w_in * h_in * cov
    force_lo_lbf = round(eff_area_sq_in * psi_lo)
    force_hi_lbf = round(eff_area_sq_in * psi_hi)
    tons_hi = round(force_hi_lbf / 2000.0, 2)
    if tons_hi <= 0.85:
        press_rec = "1-ton bench arbor press (or steady mallet under 38 mm)"
    elif tons_hi <= 1.85:
        press_rec = "2-ton arbor press with dead-flat 12 mm brass die + steel spreader plate"
    else:
        press_rec = "3-ton arbor press or hydraulic shop press (avoid mallet strikes)"
    return {
        "width_mm": round(float(width_mm), 1),
        "height_mm": round(float(height_mm), 1),
        "leather_weight": leather_weight if leather_weight in LEATHER_PSI else "7-9oz",
        "coverage_pct": round(cov * 100.0, 1),
        "effective_area_sq_in": round(eff_area_sq_in, 3),
        "required_force_lbf_range": [force_lo_lbf, force_hi_lbf],
        "peak_tons": tons_hi,
        "recommended_press": press_rec,
        "interactive_tool": "https://veltandforge.com/tools/arbor-press-leather-stamp-calculator",
    }


def generate_1to1_svg(width_mm: float, height_mm: float, shape: str = "round", paper: str = "letter", label: str = "V & F") -> str:
    pw, ph = (210.0, 297.0) if paper.lower() == "a4" else (215.9, 279.4)
    w = max(12.0, min(100.0, float(width_mm)))
    h = w if shape in ("round", "square") else max(12.0, min(100.0, float(height_mm)))
    cx, cy = round(pw / 2.0, 2), 145.0
    if shape == "round":
        die = f'<circle cx="{cx}" cy="{cy}" r="{round(w / 2.0, 2)}" fill="#f7f2e8" stroke="#111" stroke-width="0.6"/>'
    else:
        die = f'<rect x="{round(cx - w / 2.0, 2)}" y="{round(cy - h / 2.0, 2)}" width="{round(w, 2)}" height="{round(h, 2)}" fill="#f7f2e8" stroke="#111" stroke-width="0.6"/>'
    return "\n".join([
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{pw}mm" height="{ph}mm" viewBox="0 0 {pw} {ph}">',
        f'  <rect x="0" y="0" width="{pw}" height="{ph}" fill="#ffffff"/>',
        '  <rect x="17" y="20" width="25.4" height="25.4" fill="none" stroke="#111" stroke-width="0.5"/>',
        '  <text x="29.7" y="34" text-anchor="middle" font-family="Arial,sans-serif" font-size="3">1.00 in</text>',
        f'  <rect x="{round(pw - 17 - 85.6, 2)}" y="20" width="85.6" height="53.98" rx="3.18" fill="none" stroke="#444" stroke-width="0.4" stroke-dasharray="2 1.5"/>',
        f'  <text x="{round(pw - 17 - 42.8, 2)}" y="48" text-anchor="middle" font-family="Arial,sans-serif" font-size="3">ISO Bank Card 85.6 x 53.98 mm</text>',
        f"  {die}",
        f'  <text x="{cx}" y="{round(cy + 1.5, 2)}" text-anchor="middle" font-family="Georgia,serif" font-size="4.2">{label}</text>',
        f'  <text x="{cx}" y="{round(cy + h / 2.0 + 7.0, 2)}" text-anchor="middle" font-family="Arial,sans-serif" font-size="3.2">{w:.1f} x {h:.1f} mm (Print 100% Actual Size)</text>',
        '</svg>',
    ])


def main() -> int:
    ap = argparse.ArgumentParser(description="CNC brass & 304 steel stamp sizing CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_ice = sub.add_parser("ice", help="Calculate clear ice cube & stamp clearance")
    p_ice.add_argument("--glass-mm", type=float, default=82.0)
    p_ice.add_argument("--format", choices=["cube", "sphere", "block"], default="cube")
    p_ice.add_argument("--flat-mm", type=float, default=0.0)
    p_ice.add_argument("--material", choices=["brass", "steel"], default="brass")

    p_arbor = sub.add_parser("arbor", help="Estimate veg-tan leather arbor press tonnage")
    p_arbor.add_argument("--width-mm", type=float, required=True)
    p_arbor.add_argument("--height-mm", type=float, required=True)
    p_arbor.add_argument("--weight", choices=list(LEATHER_PSI.keys()), default="7-9oz")
    p_arbor.add_argument("--coverage", type=float, default=45.0)

    p_svg = sub.add_parser("svg", help="Emit a true 1:1 millimeter SVG cutout sheet")
    p_svg.add_argument("--width-mm", type=float, default=50.8)
    p_svg.add_argument("--height-mm", type=float, default=50.8)
    p_svg.add_argument("--shape", choices=["round", "square", "rect"], default="round")
    p_svg.add_argument("--paper", choices=["letter", "a4"], default="letter")
    p_svg.add_argument("--label", default="V & F")

    args = ap.parse_args()
    if args.cmd == "ice":
        print(json.dumps(calc_ice_fit(args.glass_mm, args.format, args.flat_mm, args.material), indent=2))
    elif args.cmd == "arbor":
        print(json.dumps(calc_arbor_tonnage(args.width_mm, args.height_mm, args.weight, args.coverage), indent=2))
    elif args.cmd == "svg":
        print(generate_1to1_svg(args.width_mm, args.height_mm, args.shape, args.paper, args.label))
    return 0


if __name__ == "__main__":
    sys.exit(main())
