# Option: a glass grating

The instrument is built around the 500 lines/mm grating film, and it works with it. A bought glass grating is the one upgrade that gives more light. It is blazed: its grooves are shaped to send most of the light into the one spectrum the camera looks at. And it is flat, which film is not.

This page is the whole change: what to buy, what to print, how the glass goes into its cartridge with nothing touching its grooves, and what is different afterwards. It was written on 19 December 2026. The cartridge has passed the checks of the model, but nobody has printed it yet: read [What has not been tried](#what-has-not-been-tried) before you rely on it.

## What it takes

**Buy one part.**

| Part | Price | Notes |
|---|---|---|
| [Thorlabs GT25-03](https://www.thorlabs.com/item/GT25-03) visible transmission grating: 300 grooves/mm, 17.5° groove angle, 25 × 25 mm, 3 mm thick | $135.99 | Price read from Thorlabs' site on 2026-12-19, in stock that day |

**Print three parts**, each in place of one of the ten of [PRINT_LIST.md](../cad/PRINT_LIST.md):

| In place of | Print | How |
|---|---|---|
| `base.stl` | [`base_300.stl`](../cad/stl/base_300.stl) | As the base: floor on the bed, 0.2 mm layers, 3 walls, 15% infill, no supports |
| `lid.stl` | [`lid_300.stl`](../cad/stl/lid_300.stl) | As the lid: top face on the bed, 0.2 mm layers |
| `grating_cartridge_film.stl` | [`grating_cartridge_glass25.stl`](../cad/stl/grating_cartridge_glass25.stl) | Pocket up, 0.2 mm layers, 3 walls, no supports, **no brim** |

**From the drawer:** ten M3 heat-set inserts for the new base, and a rubber blower, the kind sold for camera lenses, if you have one.

Every other part stays as it is: the core block with its lenses and the slit, the filter, the camera and its plate, the scan head, the controller. The base and the lid change because a grating with fewer lines bends the light less. The camera has to sit at 13.0° where the film needs 21.7°, and that angle is printed into the base. A base and its lid belong together.

## What changes

| | 500 lines/mm film | GT25-03 glass |
|---|---|---|
| Angle of the camera arm | 21.7° | 13.0° |
| One pixel | 0.36 nm | 0.62 nm |
| Resolution, from the slit alone | 4.0 nm | 6.7 nm |
| What reaches the sensor | 507 to 961 nm | 348 to 1141 nm |
| What can be used | 507 to 958 nm | 495 to 958 nm |
| Columns that carry it | nearly all of the 1280 | about 740 in the middle |
| Smile, the curve of a spectral line, at the two ends of the spectrum | 4.1 and 8.6 pixels | 2.3 and 4.7 pixels |
| Share of the light in the spectrum that is used | about 20%, a guess | 74% at 520 nm, 60% at 700 nm, 36% at 950 nm |

The last row for the glass is read off the plot on Thorlabs' page. With it, [`optics/light_budget.py`](../optics/light_budget.py) expects three to six times more signal in each pixel than with the film, for the same lamp and exposure. Part of that, a factor of 1.7, is simply that each pixel now collects a wider band.

| Electrons per pixel in 30 ms | 520 nm | 600 nm | 700 nm | 800 nm | 900 nm | 950 nm |
|---|---|---|---|---|---|---|
| 500 lines/mm film ([`light_budget.json`](../optics/results/light_budget.json)) | 11 | 24 | 32 | 25 | 12 | 8 |
| GT25-03 ([`light_budget_300.json`](../optics/results/light_budget_300.json)) | 68 | 139 | 158 | 104 | 40 | 24 |

Both rows are estimates, good to a factor of two or three, for a bare 50 W halogen bulb at half a metre. The film's 20% is a guess, so the ratio between the rows is no better than that.

Three things to keep in mind once the glass is in:

- **Only the middle of the sensor carries the spectrum.** About 230 columns at the blue end see nothing, because the filter blocks light below 495 nm. About 300 columns at the red end lie beyond 958 nm and get second-order light as well. The rule of every other page stays: do not use the columns beyond 958 nm. With the film that limit sat at the very edge of the sensor. Now it is on it.
- **The dark columns at the blue end are useful.** Light that the grating does not bend, the zero order, enters the camera lens 13.0° off its axis and comes to a focus 3.6 mm from the centre of the sensor, which is 1.7 mm outside its light-sensitive area, on the blue side. With the film it lands 6.2 mm out. If some of it scatters onto the sensor, the dark blue columns are where it shows first.
- **The scripts of the repository** take the grating from the environment variable `HSI_GRATING`. Set it to `300` ([tools/README.md](../tools/README.md) says how on Windows). The numbers of the optical model for this grating are in [`optics/results/summary_300.json`](../optics/results/summary_300.json), with the first guess for the wavelength of each column.

## Handling the glass

The grooves are a thin moulded layer on one face of the glass. They are soft, and they cannot be cleaned. Thorlabs' own rules, from the product page:

- Hold it **by its edges only**. Never touch either face, and never lay it down on its grooved face.
- **Never wipe it**, never breathe on it, and never use a solvent. Dust is blown off with clean, dry air and nothing else. A rubber blower does that. A can of compressed air can spit liquid, so keep such a can upright and try it away from the glass first.
- Wear thin gloves if you have them. Otherwise wash and dry your hands first.
- Leave it in its case until the cartridge is printed, tried and clean. Work low over a clean cloth.

In the cartridge nothing touches the grooved face, and only the part of the glass behind the round hole is used:

![The glass in its cartridge, seen from above, and a cut through the bottom of the pocket](img/glass_grating.png)

*Left: the glass in the pocket of the cartridge. Right: the cartridge in its slot, cut through the bottom of the pocket. The glass lies with its flat face on the floor of the pocket, and its grooved face ends below the rim, so the rim meets the wall of the slot and the glass does not.*

## Prepare the cartridge

1. Print it and look at the **spring**, the thin bar with the round tooth at its end. Press the tooth toward the tab with a toothpick. It should give about 1.5 mm and come back. If the bar is stuck to the frame along the bed, free it with a thin knife.
2. Scrape the ridge of the first layer off the outer edges. Look into the pocket for a strand or a blob on the floor or in the corners, and remove it: the glass has to lie flat.
3. Drop the empty cartridge into the wide slot of the new base, chamfered end down. It should fall in under its own weight, as section 6 of [assembly.md](assembly.md#6-filter-and-grating) says for the film cartridge.
4. Blow the dust off it.

## Which way round

Thorlabs marks two of the four ground edges of the glass with a pencilled arrow.

- **The arrow across an edge**, from one face to the other, shows the way the light has to pass through the glass. In the cartridge it points **up, out of the pocket**. Thorlabs' drawings have the light enter through the plain face and leave through the grooves, so the grooved face is then the one on top.
- **The arrow along an edge** shows the direction of the blaze. It lies **across the cartridge**, left to right. That puts the grooves upright. Which of the two ways across is right, Thorlabs' page does not say plainly for a grating that light passes through, so a look through the glass decides it:

1. Hold the glass by two opposite edges, with the face the first arrow points to toward your eye, and look through it at a small lamp across the room.
2. Turn it, like a steering wheel, until the rainbows lie to the left and right of the lamp. One of them is much brighter than the other.
3. Turn it half a turn if the bright one is on the left. The **bright rainbow has to be on your right**.

That is the way it goes into the pocket: the face toward your eye is the face that ends up on top, and your right is the side of the dimple on the cartridge's tab.

## Put the glass in

1. Lay the cartridge on the cloth, pocket up, with its tab pointing away from you. The dimple is at the far right.
2. Hold the glass by its left and right edges, grooved face up, turned as you found above. Tip its far edge down into the pocket and set that edge against the tooth of the spring.
3. Push the glass about a millimetre away from you, against the spring. Lower the near edge to the floor of the pocket. Your fingertips go into the two cut-outs in the side walls.
4. Let the spring bring the glass back until it stands against the bottom wall of the pocket.
5. Bring your eye level with the rim and look along it. The glass has to be below the rim all the way round. If it stands above the rim anywhere, take it out again: it lies on a strand in the pocket, or it is thicker than the 3.5 mm Thorlabs allows. Lay nothing across the pocket to check this.
6. Hold the cartridge by its tab, pocket toward your eye, tab up, and look through the round hole at the lamp once more. The bright rainbow is on the side of the dimple.

To take the glass out, hold it by its two side edges in the cut-outs, push it toward the tab against the spring, and lift the near edge first.

## Into the instrument

Follow [assembly.md](assembly.md) with these differences:

- **Section 1 and 2.** The base is `base_300`. Its ten M3 inserts go where the guide says. The guide's pictures show the base for the film: only the angle of the camera wall is different.
- **Section 6.** The filter goes in as described. Steps 2 to 4, the film, are replaced by this page. Drop the cartridge into the wide slot, chamfered end down, **with the pocket and the dimple facing the camera wall**. The dimple is then at the end of the tab nearer the front wall. Hold the cartridge by its tab, upright, and let it slide down without tilting it.
- **Section 11.** The lid is `lid_300`.
- **[first_light.md](first_light.md).** The spectrum fills the middle of the sensor only, as above. It is brighter, so start with a shorter exposure or less gain than the page suggests.

Once the cartridge is in, leave it in. The glass is safest there: under the lid nothing reaches it, and dust settles on it far more slowly than in the open.

## Why this grating

Thorlabs sells two 25 mm gratings of 300 lines/mm that fit. They differ in the wavelength their grooves are shaped for.

| | GT25-03, for the visible | GTI25-03, for the near infrared |
|---|---|---|
| Groove angle | 17.5° | 24.8° |
| Price on 2026-12-19 | $135.99 | $125.84 |
| Light in the spectrum at 520 nm | 74% | 40% |
| at 600 nm | 70% | 58% |
| at 700 nm | 60% | 64% |
| at 800 nm | 50% | 62% |
| at 900 nm | 39% | 56% |
| at 950 nm | 36% | 52% |

All figures are read off the plots on Thorlabs' pages, to about three points. The two are equal near 680 nm. The GTI25-03 would give 1.4 times more light at 950 nm, where the sensor is weakest, and about half as much in the green.

The GT25-03 is the choice here for a second reason, which is a calculation and not a measurement. Light that a grating does not put into the spectrum that is used goes into the others. By the textbook formula for a blazed grating, the GT25-03 sends about 1% of the light of 490 nm into the second spectrum, and the GTI25-03 about 30%. Second-order light of 485 to 500 nm is exactly what lands on the red end of the sensor and sets the limit of the usable range. So the grating that is brighter at the red end is also the one that spoils it more.

Both fit the same cartridge. So does any other glass grating of 25 × 25 × 3 mm, but another number of lines needs another base and lid.

## How the cartridge was checked

Thorlabs allows 0.5 mm either way on the sides and on the thickness of the glass: 24.5 to 25.5 mm square and 2.5 to 3.5 mm thick. `cad/build.py` tries both ends of that range and stops with an error if one of these fails. The figures are in [`cad/build_report.json`](../cad/build_report.json) under `glass25_cartridge`.

| What | Smallest glass | Largest glass | Has to be |
|---|---|---|---|
| Room each side of the glass in the pocket | 0.7 mm | 0.2 mm | 0.15 mm or more |
| Grooved face below the rim | 1.1 mm | 0.1 mm | 0.1 mm or more |
| The glass lifts the tooth of the spring by | 0.4 mm | 1.4 mm | 0.3 mm or more |
| Largest strain in the spring | | 0.5% | 0.8% or less |
| Glass beyond the round hole, pushed to one side | 5.7 mm | | 1 mm or more |

With a glass of exactly 25.0 × 3.0 mm the grooved face is 0.6 mm below the rim and the tooth is lifted 0.9 mm. The outside of the cartridge is that of the film cartridge, and the build checks it against the base and the lid of both versions. [`tools/overhang_survey.py`](../tools/overhang_survey.py) finds no overhang but the chamfer at the bottom end, which the film cartridge has too.

The first drawing of this cartridge, in the files before 19 December 2026, had a pocket of 25.3 × 25.3 × 3.1 mm and nothing to hold the glass. A glass at the large end of Thorlabs' range would not have gone in, or would have stood above the rim with its grooves against the wall of the slot. Do not print that one. `grating_cartridge_glass13.stl`, for the 12.7 mm grating, is still that first drawing and is not recommended.

## What has not been tried

- **The cartridge has not been printed.** Whether the spring comes off the bed free, and whether it is too stiff or too soft in a given plastic, is not known. By the beam formula it presses on a 25.0 mm glass with 0.2 to 0.3 N, four to six times the weight of the glass, which is about 5 g. That figure moves with the plastic and with the width the printer gives the bar.
- **No real grating has been measured.** The cartridge is drawn for the limits Thorlabs states, not for a glass in hand.
- **Which face carries the grooves** is taken from Thorlabs' drawings and from the meaning of its arrow, not from a grating in hand. If the glass were laid in the other way up, the grooves would lie on the floor of the pocket. The part behind the round hole, the only part in use, would still touch nothing.
- **The direction of the blaze** is settled by the look through the glass, not by Thorlabs' arrow. From the drawing in Thorlabs' tutorial the arrow should point to the dimple's side as well. That has not been confirmed.
- **The efficiencies** are read off small plots, and the film's 20% is a guess.
- **Stray light from the zero order** and **the strength of the second order** with this grating are estimates. The limit of 958 nm is the one worked out for the film and has not been worked out again for the glass.
