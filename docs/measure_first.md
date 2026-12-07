# Measure first

Most dimensions in [`parameters.py`](../parameters.py) come from vendor drawings or from your calipers. A few are estimates. The design has adjustment for all of them, but two are worth ten minutes with calipers before a long print, and one more is a quick stock check.

## 1. Back focus of the 25 mm lens (the important one)

The collimator has to sit with its focus exactly on the slit. The design assumes the focus is **9 mm** behind the rear end of the lens barrel, from your "about 9 mm". It works from about **8 to 11 mm**. At 7 mm the lens has run out of travel and at 12 mm it touches the grating wall, and a little travel has to be left over on each side for finding focus and for the slit foil sitting deeper or shallower than estimated.

If the 25 mm lens is still inside a built scan head, read "What to have on the bench" in [assembly.md](assembly.md#what-to-have-on-the-bench) before you take it out.

How to measure it:

1. Work at a table near a bright window, with the room otherwise dim. Lay the 25 mm lens on the edge of a book so that it cannot move, with its front (the 17 mm head) toward the window and its threaded end pointing into the room.
2. Slide a white card along the table behind the lens until the view outside (something at least 10 m away) is sharp on the card.
3. Measure the gap between the card and the rear end of the threaded barrel without disturbing either: cut a strip of card that just fits the gap and measure the strip with the calipers. Calipers held against the lens get in the way of the picture and push the lens.
4. Do it three to five times and take the mean.

This method is good to about half a millimetre. So if you read between 8.5 and 10.5 mm, print as is. If you read anything else, set `COLL_BFL` in `parameters.py` to what you measured and rebuild (see [tools/README.md](../tools/README.md)): four parts change, the base, the core block, the lid and the slit clamp.

**Measure the thread again too**, from the rear end of the barrel to the shoulder of the 17 mm head. The design takes it as 9.0 mm. Going inward, the lens is stopped both by the end of the thread in the block and by its shoulder meeting the block. A longer thread costs nothing. A shorter one takes travel away: each 0.1 mm that the thread is shorter than 9.0 mm raises the low end of both ranges above by 0.1 mm. With an 8.6 mm thread, for example, print as is for a reading of 8.9 to 10.5 mm. If your reading then falls outside, set `COLL_THREAD_LEN` as well as `COLL_BFL` and rebuild.

## 2. The camera board

The camera plate assumes the Arducam listing's numbers:

- **Mounting holes 34 mm apart** (centre to centre) in a square, and an M2 screw passes through them.
- **The board is 38 mm square.** A low rim on the plate surrounds it with 0.3 mm to spare.
- **Nothing on the lens side of the board is taller than 3 mm**, apart from the lens holder itself. The board sits on standoffs 3 mm high, 6.5 mm across, at the four holes.
- **The largest picture size the camera offers is 1280 × 800.** Plug it into the PC and look in the Windows Camera app's settings. That confirms the sensor is the OV9281 the design is sized for. The listing's own specification table also names a larger sensor (OV2311, 1600 × 1200). If your camera offers that size, nothing printed changes, because the pixels are the same 3 µm. The middle 1280 × 800 of the picture then behaves exactly as described here. Treat the pixels outside it with caution: they are dimmer, the extra columns at the blue end lie below the filter's edge and stay dark, and those at the red end start at 961 nm, beyond the 958 nm limit for second-order light: do not use them ([first_light.md](first_light.md), item E3).

If the hole spacing or the board size is different, change `CAM_HOLE_PITCH` or `CAM_BOARD` and rebuild: only the camera plate changes. If something on the board is taller than 3 mm, raise `CAM_STANDOFF_H`: that moves the camera wall as well, so the base and the lid change too.

## 3. Stock check

- **11 M3 heat-set inserts** and **4 M2 inserts**. The previous build used 6 and 8. One more of each is worth having, for the practice holes in the fit coupon.
- **12 M3 × 8 screws**, 2 M3 washers and 1 M3 nut. If the mirror clamp was never put on the motor's shaft, one more M3 × 8 and one more M3 nut for its pinch screw.
- **For the hall sensor:** a bare A3144, which is the three-legged part itself with no circuit board, three thin stranded wires, heat-shrink tube about 1.5 mm across, and one small cable tie 2.5 mm wide. The sensor needs no board in this build: the three wires are soldered to its legs, and it lies in a pocket on the printed hall arm ([assembly.md, section 3](assembly.md#3-hall-sensor)). Nothing about it has to be measured.
- **For the controller:** the ESP32 board, the TMC2209 driver module and the 12 V supply of the previous build, a breadboard (and a second one if the ESP32 board is the wide kind, with its two rows of pins 25.4 mm apart), jumper wires, two 10 kΩ resistors, one 1 kΩ resistor and one 100 µF 25 V electrolytic capacitor ([assembly.md, section 9](assembly.md#9-controller-on-a-breadboard)). The previous build's parts list has the small parts as owned but not checked, so look for them now. With the previous build's controller board in place of the breadboard, look for a 3-pin JST XH plug with its wires, for J4.

## 4. When the slit arrives

**Never let anything touch the slit foil**: no fingertip, no depth rod, no cloth, no canned air. Hold the disc by its rim.

Look at the disc from the edge and at a slant from both faces, and find **which face the slit foil is nearer to**. That face goes toward the objective. Nothing needs changing for this, it only decides which way round the disc goes in. How deep the foil sits below that face does not have to be measured, and should not be. The estimate is 0.6 mm (`SLIT_FOIL_DEPTH`). Any depth from 0 to 1.25 mm is within the focus range, and with the nearer face toward the objective it cannot be deeper than that, because 1.25 mm is the middle of the disc.

## Already confirmed

For the record, these came from your calipers on 2026-12-01 and are in `parameters.py` marked `[measured]`:

| What | Value |
|---|---|
| Camera's lens holder: height above the board | about 9 mm |
| Camera's lens holder: width | about 13 mm |
| 25 mm lens: length of thread | about 9 mm (item 1 above asks for it once more, to a tenth) |
| 25 mm lens: back focus | about 9 mm (item 1 above pins it down) |
| The 16 mm lens fits the camera's holder | yes |
