# True 1:1 Browser Print Sizing for Custom CNC Stamp Templates

Interactive generator: [Printable 1:1 Stamp Size Template Generator](https://veltandforge.com/tools/printable-stamp-size-template-generator) (US Letter & A4, zero signup).

## Why Screen Mockups Mislead Buyers

A 50 mm circle on a laptop display is almost never 50 mm physically because CSS pixels map to device-independent pixels (`96 CSS px = 25.4 mm` in spec), not real monitor pitch. Even after exporting a sheet, desktop print dialogs quietly enable "Fit to printable area" or "Scale to fit", shrinking a 50.8 mm template down to ~47.5 mm (a 5% to 7% error). On a 2-inch cocktail cube or a Richardson 112 hat patch, 3 mm is the difference between a balanced mark and a die that hangs over a beveled edge or stitch line.

## Exact 1:1 Millimeter SVG Coordinate Mapping

Our browser generator writes standalone SVGs where `1 SVG user unit = 1.000 mm` physically:

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="215.9mm" height="279.4mm" viewBox="0 0 215.9 279.4">
```

- **US Letter**: `215.9 mm x 279.4 mm`
- **A4**: `210.0 mm x 297.0 mm`
- **Safe margin**: `12 mm` inner frame keeps every cutout well inside non-printable laser/inkjet roller margins so the printer driver has no reason to auto-shrink the page.

## Three Built-In Physical Scale Checks

Because users rarely remember to inspect print-driver scaling before reaching for scissors, every generated sheet prints three independent verification targets on Row 1:

1. **1.00-inch calibration square (`25.4 x 25.4 mm`)**: Quick vernier caliper or metal ruler check.
2. **Dual 50 mm and 2.00-inch (`50.8 mm`) ruler bars**: Long enough to reveal a 2% scale error immediately by eye.
3. **ISO/IEC 7810 ID-1 bank card outline (`85.6 x 53.98 mm`, `3.18 mm` corner radius)**: Anyone without a ruler on their desk can drop a debit or credit card onto the rectangle; if the card overhangs the dashed border, "Actual Size / 100%" was turned off.

## Usable Safe Artwork Zone & Single-Line Text Floor

Before cutting metal, subtract edge margins (`safeInsetMM` per side) from the outer die width:

- **Clear ice**: `4.0 mm` inset per side, `>= 2.0 mm` uppercase letter height, `>= 0.50 mm` stroke width.
- **Veg-tan leather & hat patches**: `3.0 mm` inset per side, `>= 1.5 mm` uppercase letter height, `>= 0.50 mm` stroke width.
- **Hardwood, brioche buns & sourdough**: `3.5 mm` inset per side, `>= 2.2 mm` uppercase letter height, `>= 0.55 mm` stroke width (`>= 0.90 mm` enclosed gap).

Machine-readable table: [`data/printable_template_1to1_specs.csv`](../data/printable_template_1to1_specs.csv) ([JSON](../data/printable_template_1to1_specs.json)).

Next step once your paper cutout fits your glass, wallet, or loaf: check exact fine lines at [Live 2.5D Custom Stamp Studio](https://veltandforge.com/studio/).
