# Cookie, Sourdough & Fondant CNC Stamp Depth Reference

Bench-tested metal stamp geometry, dough release settings, and post-bake crust branding temperatures for home bakers and commercial bakeries.

Interactive browser calculator (zero signup): [Cookie & Sourdough Stamp Depth Calculator](https://veltandforge.com/tools/cookie-and-sourdough-stamp-depth-calculator)

![Cookie, Sourdough & Fondant Stamp Depth Reference Chart](../charts/cookie-sourdough-stamp-depth-chart.png)

## 1. Why Shallow Stamps Stick or Blur in the Oven

Most frustrating cookie-stamp results come from geometry, not the baker's hands:

- **Shallow relief (`< 2.0 mm`)**: Shallow 3D-printed PLA cutters and cast souvenir stamps push the flat background plate straight into soft butter dough, trapping suction pockets that pull letters off when you lift.
- **Vertical 90-degree walls**: Straight vertical sidewalls grip chilled butter dough and rolled fondant like a plunger. CNC milling with **`>= 2.8 mm` relief depth** and **`10-15 deg` flared draft bevels** lets the face release cleanly when lifted straight up.
- **Fine hairline text (`< 0.50 mm`)**: Thin serifs fill with butter fat during the first three minutes in a hot oven. Keep cookie strokes at `0.65 mm` recommended (`0.50 mm` floor) and enclosed gaps at `>= 1.05 mm`.

## 2. Verified Bakery Benchmark Table

Machine-readable dataset: [`data/bakery_cookie_sourdough_specs.csv`](../data/bakery_cookie_sourdough_specs.csv) | [`JSON`](../data/bakery_cookie_sourdough_specs.json)

| Medium | Method | Recommended Relief | Draft Wall | Min Stroke (Rec / Floor) | Min Gap | Recommended Alloy | Key Bench Protocol |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Butter Shortbread / Sugar Cookie** | Cold Press | `3.0 mm` (`2.8-3.2 mm`) | `12-15 deg` | `0.65 mm` / `0.50 mm` | `1.05 mm` | `304` Stainless Steel | Zero baking powder; roll `7-9 mm`; chill slab `20-30 min @ 4 C`; dust flour/cocoa; freeze stamped cutouts `10-15 min` before baking. |
| **Artisan Sourdough Boule** | Hot Brand (Post-Bake) | `2.9 mm` (`2.8-3.0 mm`) | `12-15 deg` | `0.70 mm` / `0.55 mm` | `1.15 mm` | `304` Stainless Steel | Do not stamp raw 75%+ hydration dough (oven spring erases it). Brush loose banneton rice flour off baked crust; heat `220-260 C` (`430-500 F`), tap oiled foil, press `1-2s`. |
| **Fondant / Gum Paste / Chocolate** | Cold Press | `2.8 mm` (press `1.2-1.8 mm`) | `10-12 deg` | `0.50 mm` / `0.40 mm` | `0.80 mm` | Lead-Free `H65` Brass or `304` Steel | Roll fondant `3-5 mm`; light cornstarch dust; for tempered chocolate coins, chill brass block dry 15 min for 15-25 crisp coins per chill. |
| **Brioche / Basque Cheesecake / Castella** | Hot Brand | `2.8 mm` | `12-15 deg` | `0.60 mm` / `0.50 mm` | `1.00 mm` | `304` Stainless Steel | Lower temp than wood: `175-210 C` on Castella/cheesecake (`0.5-1.5s`), `190-230 C` on un-seeded brioche (`1-2s`); tap lightly oiled foil every 10-15 buns. |

## 3. 304 Stainless Steel vs. Lead-Free H65 Brass in the Kitchen

- **304 Stainless Steel** (see [Custom 304 Stainless Steel Cookie Stamp specs](https://veltandforge.com/products/custom-304-stainless-steel-cookie-stamp) and [Bakery Bread & Burger Branding Iron specs](https://veltandforge.com/products/custom-bakery-bread-and-burger-branding-iron)): Non-porous, ignores butter acids and lemon zest, handles commercial dishwashers without tarnishing, and holds steady over `220-260 C` open gas burners when paired with an insulated curved stove handle.
- **Lead-Free H65 Brass** (`39 ppm` Pb mill assay / CTB extractable lead `< 0.03 ug/ml`): Transfers cold faster for tempered chocolate medallions and clear cocktail ice, though wood handles and brass faces should be hand-washed and dried immediately rather than run through alkaline dishwasher detergent.

## 4. Home Gas Stove Sourdough Setup (No Electric Iron Required)

Home sourdough bakers in 110V, 230V, and 240V countries do not need a high-wattage electric iron just to brand weekend loaves:

1. Brush all dry banneton rice flour off the baked loaf crust (loose flour chars gray and blocks heat transfer).
2. Warm a `12 mm` solid `304` steel head (`50 mm` or `63.5 mm`) on an angled curved gas-stove rod over a medium kitchen burner for `3-5 min` until it reaches `220-260 C` (never heat metal red-hot).
3. Test once on the loaf heel or a slice of toast, tap lightly on oiled foil, then press straight onto the crust dome for `1.5-2.5 sec` without rocking.

## 5. Free Embeddable Calculator for Baking Tutorials

Bloggers and baking educators can embed the zero-signup calculator or this 1600px chart directly under `CC BY 4.0`. See [`docs/embed-widgets.md`](./embed-widgets.md) for copy-paste HTML snippets.
