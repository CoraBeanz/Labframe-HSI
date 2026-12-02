# Parts: what to order and what you already have

## To order

One part has to be bought.

| Part | Qty | Price | Why |
|---|---|---|---|
| [Thorlabs S50LK](https://www.thorlabs.com/thorproduct.cfm?partnumber=S50LK) slit, 50 µm wide, 10 mm long, in a 1 inch disc | 1 | $130.24 | The slit sets both the spectral resolution and the thickness of the line of sight. A made slit is the same width along its whole length, which two pieces of blade set by hand are not. The 10 mm length is needed: the instrument uses 3.8 mm of it, and the shorter 3 mm slits would cut the view down. |

Price read from Thorlabs' site on 2026-12-01.

While it ships, the printed `blade_slit_disc` takes two pieces of snap-off blade glued a feeler gauge (0.05 mm) apart. It is the same size as the real slit and puts the blade edges in the same plane, so everything can be assembled, focused and tried with it.

## Worth having, all optional

| Part | About | When you would want it |
|---|---|---|
| PTFE thread tape (plumber's tape) | $2 | One turn on each lens thread takes up play and holds focus. Recommended. |
| M3 × 8 socket-head screws | $8 for an assortment | The build needs 11. The previous build only used a couple, so check your stock. |
| 1/4"-20 hex nut | under $1 | To stand the instrument on a camera tripod. It drops into a pocket under the core block. |
| M12 × 0.5 tap | $10 to $15 | Only if your printer cannot make a clean lens thread: print the tight block and run the tap through. |
| Black flocking paper or matte black paint | $5 to $10 | If stray light shows up in the dark parts of the spectrum. |
| [Thorlabs GT13-03](https://www.thorlabs.com/thorproduct.cfm?partnumber=GT13-03) (12.7 mm square) or [GTI25-03](https://www.thorlabs.com/thorproduct.cfm?partnumber=GTI25-03) (25 mm square) 300 lines/mm glass grating | $97.23 or $125.84 | A later upgrade for more light. It needs the `_300` base and lid and a glass cartridge. Compare their efficiency curves on Thorlabs' pages before choosing. Not needed for the first build. |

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
| A3144 hall sensor on its small breakout board | Mirror homing | Its leads pass through the wall of the old housing, so either that wall is cut away or the sensor is unsoldered from the board and soldered back. See [assembly.md, section 3](assembly.md#3-hall-sensor). |
| Scan controller board (ESP32-DevKitC, TMC2209) and the 12 V supply | Mirror controller | Firmware unchanged. Plugs into the PC by USB. |
| Halogen work light, CFL bulb, neon tester, white PTFE sheet | Light and calibration | |

Not used in this build: the galvo kit, the two uxcell M12 holders, the Jetson and its camera.

## Fasteners

| What | Qty | Where |
|---|---|---|
| M3 heat-set insert, 6 mm long (5.0 mm knurl) | 11 | Core block top (1), pad under the block (2), motor plate posts (3), lid posts (3), camera wall (2) |
| M2 heat-set insert, 4 mm long (3.0 mm knurl) | 4 | Camera plate standoffs |
| M3 × 8 socket-head screw | 11 | Core block hold-downs (2), slit clamp (1), motor plate (3), lid (3), camera plate (2) |
| M3 washer | 2 | Under the two camera plate screws |
| M2 × 5 screw | 8 | Camera board (4), motor to its plate (4, the ones already on the motor) |
| M6 or 1/4"-20 screw | 2 | Through the base's two ears into the table. The slots are 6.6 mm wide and 50 mm apart, so they fit both 25 mm and 1 inch hole grids. There is room for a washer up to 16 mm across. |

The fit coupon has one practice hole for each size of insert. To use them, have one more M3 and one more M2 insert than the table says.

Longer screws also work in three places: M3 × 10 or × 12 for the core block hold-downs, M3 × 10 for the slit clamp and the motor plate. Do not use anything longer than M3 × 10 in the slit clamp: its hole is only 6.5 mm deep.

## Consumables and tools

- Soldering iron, for the heat-set inserts. A long, thin tip helps: two of the inserts sit 41 mm down inside the base.
- 2.5 mm hex key with a long arm (the core block's hold-down screws sit 28 mm down their holes), and a 1.5 mm key for M2.
- Calipers.
- Kapton tape for the grating film and for tidying the hall sensor cable.
- A drop of CA glue or hot glue for the hall sensor board. Side cutters to free the sensor from the old housing, or a strip of 1 mm card if you unsolder it instead.
- A 4 mm drill, only if a hold-down screw of the core block will not start.
- For the optional blade slit only: a snap-off blade, CA glue and a 0.05 mm feeler gauge.
