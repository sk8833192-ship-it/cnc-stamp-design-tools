# CNC Brass & 304 Stainless Stamp Engineering Reference & Free Tools

Open bench specs, `14` machine-readable CSV/JSON tolerance datasets, `10` watermark-free `1600 px` PNG/SVG reference charts (`CC BY 4.0`), a zero-dependency Python sizing CLI, and `8` zero-signup browser calculators maintained by [Velt & Forge](https://veltandforge.com/) for bakers, patisseries, bartenders, leatherworkers, and woodworkers preparing custom CNC metal stamps.

Live GitHub Pages portal: [sk8833192-ship-it.github.io/cnc-stamp-design-tools](https://sk8833192-ship-it.github.io/cnc-stamp-design-tools/)

## 8 Free Browser Calculators & Live Studio (Zero Signup / No Email Gate)

- **[Live 2.5D Custom Stamp Studio](https://veltandforge.com/studio/)**: Drop in any PNG/SVG or type a monogram to preview real impression relief across Clear Ice, Cookie/Sourdough Dough, Veg-Tan Leather, and Hardwood with live `0.35 mm` minimum stroke checks.
- **[Cookie & Sourdough Stamp Depth Calculator](https://veltandforge.com/tools/cookie-and-sourdough-stamp-depth-calculator)** *(Embeddable `?embed=1`)*: Match relief depth (`>= 2.8 mm`), `12-15 deg` anti-stick draft bevels, chill timing, and post-bake sourdough crust temperatures (`220-260 C`) for `304` stainless steel and brass stamps.
- **[Arbor Press Leather Stamp Calculator](https://veltandforge.com/tools/arbor-press-leather-stamp-calculator)** *(Embeddable `?embed=1`)*: Estimate 1-ton vs. 2-ton arbor press tonnage across `3-12 oz` veg-tan leather and prevent rectangular background halo marks.
- **[Printable 1:1 Stamp Size Template Generator](https://veltandforge.com/tools/printable-stamp-size-template-generator)**: Export true-to-scale 1:1 millimeter SVG paper cutouts (`25 mm` to `100 mm` circles, squares, rectangles) with built-in 1-inch square, 50 mm ruler, and ISO bank-card scale checks.
- **[Minimum Font Size & Stroke Width Stamp Checker](https://veltandforge.com/tools/minimum-font-size-and-stroke-width-stamp-checker)** *(Embeddable `?embed=1`)*: Check minimum line width, enclosed gap clearance, and cap height across 9 real stamping substrates (ice, hardwood, pine/cork, veg-tan, chrome-tan, kraft cardboard, soap/clay, wax, and bakery dough).
- **[Branding Iron Temperature & Wattage Calculator](https://veltandforge.com/tools/branding-iron-temperature-and-wattage-calculator)** *(Embeddable `?embed=1`)*: Target temperatures, dwell seconds, and `110V / 230V-240V` heater wattage across 11 surfaces (walnut, maple, oak, pine, cork, brioche, sourdough, veg-tan, and oil-tanned leather).
- **[Clear Ice Cube & Cocktail Glass Fit Calculator](https://veltandforge.com/tools/ice-cube-size-calculator)** *(Embeddable `?embed=1`)*: Match stamp diameter to cube face clearance and rocks-glass inner diameter so room-temp metal stamps cleanly without cracking cube edges.
- **[Wedding Monogram Ice Stamp Builder](https://veltandforge.com/tools/wedding-monogram-generator)**: Generate CNC-safe monogram SVGs on classic frames in under 30 seconds.
- **[Custom Brand Stamp ROI & Event Calculator](https://veltandforge.com/tools/custom-brand-stamp-roi-and-event-pricing-calculator)**: Compare per-impression costs for cocktail bars, weddings, bakeries, and hospitality programs.

## Zero-Dependency Python CLI (`scripts/stamp_sizing_cli.py`)

Run sizing math or generate a true 1:1 millimeter SVG cutout locally with standard-library Python 3:

```bash
python3 scripts/stamp_sizing_cli.py ice --glass-mm 92 --format cube --material steel
python3 scripts/stamp_sizing_cli.py arbor --width-mm 50.8 --height-mm 50.8 --weight 10-12oz --coverage 50
python3 scripts/stamp_sizing_cli.py svg --width-mm 50.8 --shape round --paper a4 --label "VF" > template_50mm_a4.svg
python3 -m unittest discover -s scripts
```

## Open Bench Reference Charts (`1600 px`, Watermark-Free, CC BY 4.0)

All charts live in [`charts/`](./charts/) in both `1600 px` PNG and scalable SVG formats. Bloggers and educators can embed or republish them with a credit link back to `veltandforge.com` (ready HTML snippets in [`docs/embed-widgets.md`](./docs/embed-widgets.md)).

| Reference Chart | High-Res Files | Paired Free Calculator |
| :--- | :--- | :--- |
| **Cookie, Sourdough & Fondant Stamp Depth** | [PNG](./charts/cookie-sourdough-stamp-depth-chart.png) · [SVG](./charts/cookie-sourdough-stamp-depth-chart.svg) | [Bakery Depth Calculator](https://veltandforge.com/tools/cookie-and-sourdough-stamp-depth-calculator) |
| **Arbor Press Tonnage & Leather Weight** | [PNG](./charts/arbor-press-tonnage-leather-chart.png) · [SVG](./charts/arbor-press-tonnage-leather-chart.svg) | [Arbor Press Calculator](https://veltandforge.com/tools/arbor-press-leather-stamp-calculator) |
| **Branding Iron Temperature & Wattage** | [PNG](./charts/branding-iron-temperature-wattage-chart.png) · [SVG](./charts/branding-iron-temperature-wattage-chart.svg) | [Temp & Wattage Calculator](https://veltandforge.com/tools/branding-iron-temperature-and-wattage-calculator) |
| **9-Material Min Font & Stroke Bleed** | [PNG](./charts/minimum-font-stroke-bleed-chart.png) · [SVG](./charts/minimum-font-stroke-bleed-chart.svg) | [Font & Stroke Checker](https://veltandforge.com/tools/minimum-font-size-and-stroke-width-stamp-checker) |
| **Clear Ice Cube & Rocks Glass Fit** | [PNG](./charts/clear-ice-glass-fit-chart.png) · [SVG](./charts/clear-ice-glass-fit-chart.svg) | [Ice Cube Size Calculator](https://veltandforge.com/tools/ice-cube-size-calculator) |

![Cookie, Sourdough & Fondant Stamp Depth Reference Chart](./charts/cookie-sourdough-stamp-depth-chart.png)

## Machine-Readable Datasets (`14` CSV/JSON Files) & Workshop Guides (`6` Docs)

- **Datasets (`data/`)**:
  - [`bakery_cookie_sourdough_specs.csv`](./data/bakery_cookie_sourdough_specs.csv) ([JSON](./data/bakery_cookie_sourdough_specs.json))
  - [`chocolate_fondant_pastry_specs.csv`](./data/chocolate_fondant_pastry_specs.csv) ([JSON](./data/chocolate_fondant_pastry_specs.json))
  - [`clear_ice_glass_clearance_specs.csv`](./data/clear_ice_glass_clearance_specs.csv) ([JSON](./data/clear_ice_glass_clearance_specs.json))
  - [`printable_template_1to1_specs.csv`](./data/printable_template_1to1_specs.csv) ([JSON](./data/printable_template_1to1_specs.json))
  - [`leather_arbor_press_specs.csv`](./data/leather_arbor_press_specs.csv) ([JSON](./data/leather_arbor_press_specs.json))
  - [`branding_temperature_dwell_specs.csv`](./data/branding_temperature_dwell_specs.csv) ([JSON](./data/branding_temperature_dwell_specs.json))
  - [`cnc_min_stroke_tolerances.csv`](./data/cnc_min_stroke_tolerances.csv) ([JSON](./data/cnc_min_stroke_tolerances.json))
- **Bench Reference Guides (`docs/`)**:
  - [`docs/bakery-cookie-sourdough-depth.md`](./docs/bakery-cookie-sourdough-depth.md)
  - [`docs/chocolate-fondant-pastry-stamping.md`](./docs/chocolate-fondant-pastry-stamping.md)
  - [`docs/arbor-press-leather-stamping.md`](./docs/arbor-press-leather-stamping.md)
  - [`docs/clear-ice-tempering-and-drainage.md`](./docs/clear-ice-tempering-and-drainage.md)
  - [`docs/printable-1to1-svg-calibration.md`](./docs/printable-1to1-svg-calibration.md)
  - [`docs/embed-widgets.md`](./docs/embed-widgets.md) (copy-paste `?embed=1` iframe widgets + chart HTML)

## Quick CNC Stamp Engineering Matrix

| Application | Recommended Alloy | Min Stroke (Rec / Floor) | Relief Depth | Practical Workshop Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Clear Cocktail Ice** | Lead-Free `H65` Brass (`39 ppm` / CTB `<0.03 ug/ml`) or `304` Steel | `0.50 mm` / `0.40 mm` | `>= 2.8 mm` | Keep metal at room temp (never freeze or flame); temper cube `60-90s` until glossy; blot dry before refreezing. |
| **Cookie Dough & Sourdough** | Food-Safe `304` Stainless Steel | `0.65-0.70 mm` / `0.50 mm` | `>= 2.8 mm` (`12-15 deg` draft) | Shortbread: zero baking powder + 25 min chill. Sourdough: post-bake brand `220-260 C` after brushing off rice flour. |
| **Chocolate & Rolled Fondant** | Lead-Free `H65` Brass or All-`304` Steel | `0.50 mm` / `0.40 mm` | `>= 2.8 mm` | Sunk cameo for tempered chocolate (`31-32 C` dark, blot cold metal dry); raised deboss for fondant gold-paint channels. |
| **Veg-Tan Leather (Arbor Press)** | `12 mm` Solid Lead-Free `H65` Brass | `0.45-0.50 mm` / `0.35 mm` | `>= 2.8 mm` (`10-15 deg` bevel) | Dead-flat back eliminates square halo marks; `900-1,650 PSI` across `3-12 oz` cased veg-tan. |
| **Hardwood & Cutting Boards** | `12 mm` Solid Lead-Free `H65` Brass | `0.55 mm` / `0.45 mm` | `>= 2.8 mm` | Brand bare 220-grit wood at `320-380 C` before oiling; open `M8/M6/M5/1/4-20/3/8-16` mounts fit 110V & 240V heaters worldwide. |

## Mount Thread Compatibility

Standard `12 mm` CNC stamp heads can run dead-flat on the back (for arbor presses, C-clamps, and heat-tape foil machines) or be tapped to match handles and electric heaters worldwide (`M8x1.25`, `M6`, `M5`, `1/4"-20`, `3/8"-16`), letting one handle or curved gas-stove rod drive multiple swap heads.

---

Maintained by **Velt & Forge Workshop** · [veltandforge.com](https://veltandforge.com/) · [Live 2.5D Studio](https://veltandforge.com/studio/) · [304 Cookie Stamps](https://veltandforge.com/products/custom-304-stainless-steel-cookie-stamp) · [Bakery Branding Irons](https://veltandforge.com/products/custom-bakery-bread-and-burger-branding-iron) · [Chocolate & Fondant Guide](https://veltandforge.com/guides/custom-chocolate-and-fondant-logo-stamps-for-patisseries-and-hotels) · [Workshop Specs & Policies](https://veltandforge.com/pages/about)
