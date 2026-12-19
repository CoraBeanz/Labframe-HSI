# Print list

This file is written by `cad/build.py`, so it always matches the STL files. Do not edit it by hand.

## One instrument

One instrument with the Thorlabs slit and the 500 lines/mm film takes 10 prints, one of each, in this order:

1. `fit_coupon.stl`, before anything else
2. `core_block.stl`, or `core_block_tight.stl` or `core_block_loose.stl` in its place, whichever the fit coupon picks
3. `slit_clamp.stl`
4. `base.stl`
5. `camera_plate.stl`
6. `grating_cartridge_film.stl`
7. `lid.stl`
8. `motor_plate.stl`
9. `hall_arm.stl`
10. `port_plug.stl`

If you printed the parts before 6 December 2026: two files are new since then, and nothing else changed. `hall_arm.stl` did not exist, and `motor_plate.stl` has one more hole, with a pocket for an M3 nut under it. Print these two. The hall sensor now sits on the arm, which is screwed to the motor plate, and no longer on the post inside the base. That takes one more M3 x 8 screw and one M3 nut.

`hall_arm.stl` changed once more in the evening of 6 December 2026. You can tell the two arms apart by the flange, the flat part with the screw hole: it is 3 mm thick on the first arm and 4 mm on this one. The trough for the three soldered joints is 8.1 mm wide where the first arm had 6.4 mm, and the tower's back is set forward under the cable tie, so that no wire stands out behind the arm. A first arm is still good if the three sleeved joints of your sensor measure 6.1 mm or less side by side. If they measure more, print the arm again. The motor plate is the same for both.

The table below has them in the same order, with the settings for each. Every other file in `stl/` is an option and can be left alone: the rows marked optional, `base_300.stl` and `lid_300.stl` for a 300 lines/mm grating (see [With a glass grating](#with-a-glass-grating) below), and `reused/mirror_clamp.stl`. That one is the mirror clamp of the previous build, and it is needed only if the old clamp is missing or broken. It prints as the file lies, mirror pad face down, with 0.15 mm layers and 100% infill.

Do the two caliper checks of [docs/measure_first.md](../docs/measure_first.md) before the long prints. A reading outside its limits changes some of these parts, and the page says which. The fit coupon depends on none of them.

## All parts

Parts are listed in the order to print them. Sizes are as the part lies on the bed.

| # | Part | File | Needed | Size on the bed (mm) | Plastic (cm3) | How to print |
|---|------|------|--------|----------------------|---------------|--------------|
| 1 | fit coupon | [`stl/fit_coupon.stl`](stl/fit_coupon.stl) | print first | 28 x 54 x 8 | 9.0 | Print this before anything else, with the core block's settings (0.1 mm layers, 4 walls). It tells you which thread clearance your printer needs. |
| 2 | core block | [`stl/core_block.stl`](stl/core_block.stl) | yes | 32 x 34 x 32.1 | 25.4 | Front face (objective side) on the bed so both lens threads stand upright. 0.1 mm layers, 4 walls, 25% infill. Slow outer walls help the threads. Switch supports off: the roof of the slit slot is a 27 mm bridge that prints on its own, and supports inside the slot would stand on the face the slit seats on. This one has the middle thread of the fit coupon (two notches, 0.30 mm clearance). |
| 3 | slit clamp | [`stl/slit_clamp.stl`](stl/slit_clamp.stl) | yes | 14.8 x 7.8 x 10 | 0.7 | On its side, as oriented. 0.2 mm layers, 100% infill. |
| 4 | base | [`stl/base.stl`](stl/base.stl) | yes | 131.4 x 64.7 x 51 | 108.0 | Floor on the bed. 0.2 mm layers, 3 walls, 15% infill, no supports. |
| 5 | camera plate | [`stl/camera_plate.stl`](stl/camera_plate.stl) | yes | 45 x 60 x 7.6 | 8.3 | Flat face on the bed. 0.2 mm layers, 4 walls. |
| 6 | grating cartridge film | [`stl/grating_cartridge_film.stl`](stl/grating_cartridge_film.stl) | yes | 38 x 30 x 4 | 4.1 | Film recess up. 0.2 mm layers. |
| 7 | lid | [`stl/lid.stl`](stl/lid.stl) | yes | 94.2 x 59.8 x 19.8 | 13.1 | Top face on the bed (upside down). 0.2 mm layers. |
| 8 | motor plate | [`stl/motor_plate.stl`](stl/motor_plate.stl) | yes | 33.6 x 40.4 x 4 | 4.0 | Top face on the bed, so the screw-head pockets and the nut pocket face up. 0.2 mm layers, 4 walls. |
| 9 | hall arm | [`stl/hall_arm.stl`](stl/hall_arm.stl) | yes | 18.8 x 51.6 x 16.7 | 2.4 | On its back, as oriented: the long flat face with the groove on the bed. 0.2 mm layers, 4 walls, no supports. The groove and the two narrow strips under the cable tie are short bridges that print on their own. |
| 10 | port plug | [`stl/port_plug.stl`](stl/port_plug.stl) | yes | 26 x 26 x 4.6 | 1.0 | Flange on the bed. 0.2 mm layers. |
| 11 | core block tight | [`stl/core_block_tight.stl`](stl/core_block_tight.stl) | optional | 32 x 34 x 32.1 | 25.4 | In place of core_block.stl if the coupon's first thread (one notch, 0.20 mm clearance) fits best. |
| 12 | core block loose | [`stl/core_block_loose.stl`](stl/core_block_loose.stl) | optional | 32 x 34 x 32.1 | 25.3 | In place of core_block.stl if the coupon's third thread (three notches, 0.40 mm clearance) fits best. |
| 13 | blade slit disc | [`stl/blade_slit_disc.stl`](stl/blade_slit_disc.stl) | optional | 25.3 x 25.3 x 2.5 | 1.1 | Only for a first look before the real slit arrives. Blade recess up. 0.1 mm layers, 100% infill. |
| 14 | grating cartridge glass25 | [`stl/grating_cartridge_glass25.stl`](stl/grating_cartridge_glass25.stl) | optional | 38 x 30 x 4 | 1.7 | In place of grating_cartridge_film.stl for a 25 mm square glass grating (Thorlabs GT25-03 or GTI25-03), together with base_300.stl and lid_300.stl. Pocket up. 0.2 mm layers, 3 walls, no supports. The thin bar with the round tooth is a spring: it has to come off the bed free, so no brim on this part. |
| 15 | grating cartridge glass13 | [`stl/grating_cartridge_glass13.stl`](stl/grating_cartridge_glass13.stl) | optional | 38 x 30 x 4 | 3.9 | Not recommended. It is the first drawing, for a 12.7 mm square glass grating of exactly 12.7 x 12.7 x 3.0 mm. Thorlabs allows 0.5 mm either way, which this pocket does not, and nothing holds the glass in it. Use the 25 mm grating and its cartridge. Pocket up. |

The parts that are always needed add up to about 176 cm3 if they were solid, so the whole instrument takes about 220 g of filament at most.

Every STL is already turned the way it prints. No part needs supports: the only overhangs are short bridges (the longest is 27 mm, the roof of the slit slot in the core block), 45 degree faces (the two seat ramps in the slit slot, the lead-ins of the threads and the teardrop-shaped holes) and the tops of round holes.

## With a glass grating

For the Thorlabs GT25-03 (or GTI25-03), a 25 mm square glass grating of 300 lines/mm, three prints change and every other part is the same:

| In place of | Print |
|---|---|
| `base.stl` | `base_300.stl` |
| `lid.stl` | `lid_300.stl` |
| `grating_cartridge_film.stl` | `grating_cartridge_glass25.stl` |

The camera arm stands at 13.0 degrees for 300 lines/mm, where the film needs 21.7, and the arm is printed into the base. A base and its lid belong together. The new base takes ten M3 inserts again. [docs/glass_grating.md](../docs/glass_grating.md) has the whole change: what to buy, how the glass goes into its cartridge and which way round.
