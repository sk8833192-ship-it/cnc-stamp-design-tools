# Clear Cocktail Ice Sizing, Tempering & Meltwater Drainage Specs

Interactive calculator: [Clear Ice Cube & Cocktail Glass Fit Calculator](https://veltandforge.com/tools/ice-cube-size-calculator) (embeddable `?embed=1`).
Reference chart (`1600 px`, CC BY 4.0): [`charts/clear-ice-glass-fit-chart.png`](../charts/clear-ice-glass-fit-chart.png).

## Cube & Glass Clearance Geometry

Every calculation in our open dataset (`data/clear_ice_glass_clearance_specs.csv`) enforces two physical clearances:

- **Glass wall clearance (`8 mm` total / `4 mm` per opposing wall)**: Keeps a square clear cube from wedging inside tapered crystal walls when dropped or poured.
  - Cube face width: `floor((innerGlassDiameterMM - 8) / sqrt(2))`
  - Highball spear (`1:1.5` top cross-section): `width = floor((innerGlassDiameterMM - 8) / sqrt(3.25))`, `length = width * 1.5`
- **Frozen ice border (`4 mm` per side / `8 mm` total)**: Keeps room-temperature brass or 304 steel inside the flat top of the cube so meltwater does not wash out the rim.
  - A `38.1 mm` (`1.5"`) stamp needs at least a `46.1 mm` flat top.
  - A `50.8 mm` (`2.0"`) stamp needs at least a `58.8 mm` flat top (most nominal 2-inch home silicone molds freeze with beveled shoulders leaving only `44-46 mm` flat).
  - A `63.5 mm` (`2.5"`) stamp needs at least a `71.5 mm` flat top.

## Why Deep Relief (>= 2.8 mm) Stops Blurry Ice Impressions

Thin `1.5-2.0 mm` shallow stamps trap warm meltwater directly underneath the brass plate; the water pools inside closed letter loops (`O`, `A`, `B`, `R`) and blurs sharp corners in under two seconds. Deep rotary-CNC `>= 2.8 mm` relief channels with `10-15 deg` sloped walls give meltwater room to clear away from the raised design face.

## Room-Temperature Stamping Rules

- **Never freeze the brass head** (cold metal sticks to ice) and **never heat an ice stamp with a flame or torch** (instant thermal shock cracks clear blocks straight through).
- **Temper clear cubes 60-90 seconds** (up to 3-5 minutes out of a `-20 C` chest freezer) until dry white frost turns glossy.
- **Contact dwell**: `2-3 s` for `12 mm` Lead-Free H65 brass (Active Lot `39 ppm` Pb MTC, CTB `<0.03 ug/ml`), `4-5 s` for `12 mm` `304` stainless steel. Wipe dry on a clean bar towel between impressions, or rest the head in a shallow saucer of room-temp water during fast bar waves.

For high-volume bars stamping 100+ cubes per shift, compare handheld M8 heads against dead-flat countertop plates at [Velt & Forge Commercial Ice Plates](https://veltandforge.com/products/custom-brass-ice-branding-plate) or test artwork in [Live 2.5D Studio](https://veltandforge.com/studio/?medium=ice).
