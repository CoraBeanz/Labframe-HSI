# Parts: what to order and what you already have

## To order

One part has to be bought.

| Part | Qty | Price | Why |
|---|---|---|---|
| [Thorlabs S50LK](https://www.thorlabs.com/thorproduct.cfm?partnumber=S50LK) slit, 50 µm wide, 10 mm long, in a 1 inch disc | 1 | $130.24 | The slit sets both the spectral resolution and the thickness of the line of sight. A made slit is the same width along its whole length, which two pieces of blade set by hand are not. The 10 mm length is needed: the instrument uses 3.85 mm of it, and the shorter 3 mm slits would cut the view down. |

Price read from Thorlabs' site on 2026-12-01.

While it ships, the printed `blade_slit_disc` takes two pieces of snap-off blade glued a feeler gauge (0.05 mm) apart. It is the same size as the real slit and puts the blade edges in the same plane, so everything can be assembled, focused and tried with it. How to make it is in [assembly.md, section 4](assembly.md#4-core-block).

Every build also needs **PTFE thread tape** (plumber's tape, about $2): one turn goes on each lens thread. Buy a roll if there is none in the house.

## Worth having, all optional

| Part | About | When you would want it |
|---|---|---|
| M3 × 8 socket-head screws | $8 for an assortment | The build needs 12. The previous build only used a couple, so check your stock. |
| 1/4"-20 hex nut | under $1 | To stand the instrument on a camera tripod. It drops into a pocket under the core block. |
| M12 × 0.5 tap | $10 to $15 | Only if your printer cannot make a clean lens thread: print the tight block and run the tap through. |
| Black flocking paper or matte black paint | $5 to $10 | If stray light shows up in the dark parts of the spectrum. |
| [Thorlabs GT25-03](https://www.thorlabs.com/item/GT25-03) glass grating, 300 lines/mm, 25 × 25 mm | $135.99 (read on 2026-12-19) | For three to six times more light. It needs `base_300`, `lid_300` and `grating_cartridge_glass25` in place of the base, the lid and the film cartridge, and ten more M3 inserts. [glass_grating.md](glass_grating.md) has the whole change, and why this grating and not the GTI25-03 ($125.84). Not needed for the first build. |

## Already owned, from the previous build

| Part | Used here as | Notes |
|---|---|---|
| Arducam B0332 USB camera (OV9281, board UC-844) | Sensor | Its own M12 lens holder stays on. |
| Commonlands CIL122 lens, 12 mm f/2 (15 mm head, about 20 mm long) | Objective | |
| Arducam LN016 lens, 25 mm f/2 (17 mm head, 21 mm long) | Collimator | Threaded end toward the slit. |
| Commonlands CIL161 lens, 16 mm f/2 (14 mm head, 16 mm long) | Camera lens | In the B0332's holder. |
| Edmund 54-652 long-pass filter, GG-495, 12.5 mm | Order-sorting filter | |
| 500 lines/mm grating film | Grating | A piece about 15 × 15 mm. |
| NEMA 8 stepper (StepperOnline 8HS11-0204S) with the printed mirror clamp, the 20 × 20 × 3 mm mirror and the 5 mm magnet | Scan mirror | Used exactly as it is. The clamp's STL is in [`cad/stl/reused/`](../cad/stl/reused/) in case it needs reprinting. |
| A3144 hall sensor: one bare part from the pack the previous build bought | Mirror homing | No circuit board. Three wires are soldered to its legs by hand, and it is glued into a pocket on the printed hall arm, which is screwed to the motor plate. A sensor already built into the old housing stays there. See [assembly.md, section 3](assembly.md#3-hall-sensor). |
| ESP32 board (ESP32-DevKitC), TMC2209 driver module (BIGTREETECH V1.3) and the 12 V supply with its screw-terminal adapter | Mirror controller | Wired on a breadboard, so no board has to be ordered ([assembly.md, section 9](assembly.md#9-controller-on-a-breadboard)). The previous build's own controller board works as well, if you have it. Firmware unchanged. Plugs into the PC by USB. |
| A breadboard (and a second one if the ESP32 board is the wide kind, with its two rows of pins 25.4 mm apart: it then sits across the two), jumper wires, two 10 kΩ resistors, one 1 kΩ resistor, one 100 µF 25 V electrolytic capacitor | The controller's small parts | The previous build's parts list has them as owned but not checked. Look before you start. |
| Halogen work light, CFL bulb, white PTFE sheet | Light and calibration | |
| Neon tester | Not used by any step here | Its lines between 585 and 725 nm can add points to the wavelength scale later. |

Not used in this build: the galvo kit, the two uxcell M12 holders, the Jetson and its camera.

## Fasteners

| What | Qty | Where |
|---|---|---|
| M3 heat-set insert, 6 mm long (5.0 mm knurl) | 11 | Core block top (1), pad under the block (2), motor plate posts (3), lid posts (3), camera wall (2) |
| M2 heat-set insert, 4 mm long (3.0 mm knurl) | 4 | Camera plate standoffs |
| M3 × 8 socket-head screw | 12 | Core block hold-downs (2), slit clamp (1), motor plate (3), hall arm (1), lid (3), camera plate (2) |
| M3 nut | 1 | In its pocket in the underside of the motor plate, for the hall arm's screw |
| M3 washer | 2 | Under the two camera plate screws |
| M2 × 5 screw | 8 | Camera board (4), motor to its plate (4, the ones already on the motor) |
| M6 or 1/4"-20 screw | 2 | Through the base's two ears into the table. The slots are 6.6 mm wide and 50 mm apart, so they fit both 25 mm and 1 inch hole grids. There is room for a washer up to 16 mm across. |

The fit coupon has one practice hole for each size of insert. To use them, have one more M3 and one more M2 insert than the table says.

The mirror clamp's pinch screw, an M3 × 8 in an M3 nut, comes with the clamp from the previous build. If the clamp was never put on the shaft, count one more M3 × 8 and one more M3 nut.

Longer screws also work in three places: M3 × 10 or × 12 for the core block hold-downs, M3 × 10 for the slit clamp and the motor plate. Do not use anything longer than M3 × 10 in the slit clamp: its hole is only 6.5 mm deep. The hall arm takes an M3 × 8 and nothing longer: a longer screw comes out further under the motor plate, close to where the corner of the mirror passes.

## Consumables and tools

- PTFE thread tape, for every lens thread.
- Soldering iron, for the heat-set inserts. A long, thin tip helps: two of the inserts sit 41 mm down inside the base. A flat piece of metal to press on each insert while it cools.
- 2.5 mm hex key with a long arm (the core block's hold-down screws sit 28 mm down their holes), and a 1.5 mm key for M2.
- Calipers.
- A sharp knife, for paring raised spots and scraping a tight fit, and a piece of fine sandpaper.
- Kapton tape, for the grating film and for the hall sensor on its arm.
- For the hall sensor: thin stranded wire in three colours (about half a metre of each), heat-shrink tube about 1.5 mm across, one small cable tie 2.5 mm wide, CA glue of the gel kind or a hot-glue gun, solder and an iron with a fine tip, flat-nosed pliers, side cutters, a wire stripper, tweezers and a magnifier.
- For the controller: a few header pins or short pieces of solid wire, to solder to the ends of stranded wires so that they stay in the breadboard. With the previous build's controller board in place of the breadboard: a 3-pin JST XH plug with its wires, for J4. The old head's own plug stays on its hall cable.
- A multimeter: to test the hall sensor's three wires for a short before they touch the controller ([assembly.md](assembly.md), section 3), to find the motor's two coils (section 9), and for the scan controller's first power-up ([first_light.md](first_light.md), section D1). With it, a small screwdriver for the driver's potentiometer. On the previous build's controller board, also a female jumper wire to hold the meter's ground probe.
- Two strips of card 0.5 mm thick, to set the mirror clamp's height on the shaft ([assembly.md](assembly.md), section 10).
- A fine file, only if the motor's screws have to be shortened.
- A glass scorer and eye protection, only if the mirror is still part of its sheet ([assembly.md](assembly.md), section 10).
- A torch, to look into the port.
- A marker pen, and for focus and alignment white paper, dark tape and a sheet printed with black bars 5 mm thick ([first_light.md](first_light.md), section C).
- A 4 mm drill, only if a hold-down screw of the core block will not start.
- For the optional blade slit only: a 9 mm snap-off blade, CA glue, a 0.05 mm feeler gauge, a vice or two pairs of flat-nosed pliers to break the blade pieces off square, and eye protection.
