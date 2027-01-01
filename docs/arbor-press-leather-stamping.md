# Arbor Press Leather Stamping & Anti-Halo Brass Die Reference

Practical press tonnage, veg-tan casing moisture, and `12 mm` dead-flat CNC brass die specs for leatherworkers moving from mallets to quiet apartment arbor presses.

Interactive browser calculator (zero signup): [Arbor Press Leather Stamp Calculator](https://veltandforge.com/tools/arbor-press-leather-stamp-calculator)

![Arbor Press Tonnage & Leather Stamp Reference Chart](../charts/arbor-press-tonnage-leather-chart.png)

## 1. Stopping the Rectangular Halo Border

That bruised square outline around a maker's mark happens for two mechanical reasons:

1. **Thin brass plates (`4-6 mm`) flex under load**: When a 1-ton press ram concentrates force at the center of a thin plate, the outer corners curl downward into damp veg-tan leather. A **`12 mm` dead-flat solid brass block** stays rigid across the full face without needing a welded shank.
2. **Shallow relief (`< 2.0 mm`) bottoms out on cased leather**: On `8-10 oz` Hermann Oak or Wickett & Craig skirting, deep impressions sink `1.2-1.8 mm` into the hide. Milling **`>= 2.8 mm` relief depth** with `10-15 deg` beveled sidewalls keeps the flat base plate clear of the leather surface even under heavy clamp loads.

## 2. Press Force by Leather Weight

Machine-readable dataset: [`data/leather_arbor_press_specs.csv`](../data/leather_arbor_press_specs.csv) | [`JSON`](../data/leather_arbor_press_specs.json)

| Leather Category | Typical Weight | Thickness | Target Face Pressure | Cold Veg-Tan Press? | Workshop Setup |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Wallet / Watch Strap Veg-Tan** | `3-5 oz` | `1.2-2.0 mm` | `900 PSI` | Yes | Place firm cardstock or flat steel plate beneath thin pockets so impressions do not telegraph through. |
| **Belt / Bag Veg-Tan** | `6-8 oz` | `2.4-3.2 mm` | `1,150 PSI` | Yes | Standard 1-ton Harbor Freight or Dake arbor press handles up to ~`50 mm` open logos cleanly in one pull. |
| **Sheath / Holster Veg-Tan** | `8-10 oz` | `3.2-4.0 mm` | `1,400 PSI` | Yes | Case until damp color returns near natural tan; step up to a 2-ton press or multi-zone flat steel spreader plate for large bold crests. |
| **Saddle Skirting** | `10-12 oz` | `4.0-4.8 mm` | `1,650 PSI` | Yes | Always pair a `12 mm` dead-flat brass back with a rigid steel anvil plate (`>= 6 mm`) so the press table slot never dips. |
| **Chrome-Tan / Oil-Tan / Bridle** | `4-8 oz` | `1.6-3.2 mm` | `650 PSI` | No (Heat Required) | Cold marks bounce back within hours. Heat the brass die to `110-140 C` (`230-285 F`) for `1.5-3s` dry (or `105-125 C` with hot foil). |

## 3. Stroke Width & Gap Minimums for Leather Dies

Check your exact SVG/PNG before cutting metal using the free [Minimum Font Size & Stroke Width Checker](https://veltandforge.com/tools/minimum-font-size-and-stroke-width-stamp-checker) or preview it live in [Velt & Forge 2.5D Studio](https://veltandforge.com/studio/?medium=leather).

- **Cased veg-tan leather (cold press)**: `0.45-0.50 mm` recommended stroke (`0.35 mm` CNC floor), `>= 0.80 mm` enclosed counter/gap so damp fibers do not bridge across small `e`, `a`, or `o` loops.
- **Pebbled chrome-tan / Horween pull-up / foil stamping**: `0.55 mm` recommended stroke (`0.45 mm` floor), `>= 0.90 mm` gaps so foil does not web between tight serifs.

## 4. One Die Across Press, Mallet, and Electric Heater

Removing a fixed welded handle lets one `12 mm` brass block cover every station on the bench:
- Remove the striker rod (`M8` or `1/4-20` open thread) to leave a **dead-flat back** for an arbor press or C-clamp.
- Thread onto a local `110V` or `230V/240V` PID soldering/branding iron (`M8`, `M6`, `M5`, `1/4-20`, or `3/8-16`) for hot-stamping oil-tanned bridle leather and wood boxes.
- Print a true-to-scale paper outline first with the [Printable 1:1 Stamp Size Template Generator](https://veltandforge.com/tools/printable-stamp-size-template-generator) to verify stitch-line clearance on narrow `1.5"` belts and watch straps.
