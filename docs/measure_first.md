# Measure first

Most dimensions in [`parameters.py`](../parameters.py) come from vendor drawings or from your calipers. A few are estimates. The design has adjustment for all of them, but three are worth ten minutes with calipers before a long print, and one more is a quick stock check.

## 1. Back focus of the 25 mm lens (the important one)

The collimator has to sit with its focus exactly on the slit. The design assumes the focus is **9 mm** behind the rear end of the lens barrel, from your "about 9 mm". It works from about **8 to 11 mm**. At 7 mm the lens has run out of travel and at 12 mm it touches the grating wall, and a little travel has to be left over on each side for finding focus and for the slit foil sitting deeper or shallower than estimated.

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

## 3. The hall sensor's board

**If the old head is still wired to its controller, take the sensor off the controller first**, as [section 3 of the assembly page](assembly.md#3-hall-sensor) says under "Take the sensor off the controller before you touch it": the 12 V off, the USB cable out, then the sensor's plug. While it is plugged in, its joints carry the 5 V of the USB port, and a caliper jaw laid across them is a short.

The base has a shelf that the old hall sensor and its breakout board slide onto ([assembly.md, section 3](assembly.md#3-hall-sensor)). The shelf is drawn for the board of the previous build:

- **12.4 mm long**, from the edge beside the sensor's tip to the opposite edge, where the cable leaves. Up to 12.8 mm fits: the board is lowered into a gap of 13.1 mm.
- **14.0 mm wide**, measured along the row of the sensor's three leads. It goes between two ribs 15.2 mm apart.
- **The cable is soldered flat to the board, with no pin header.** There are 7.2 mm of room under the board. A pin header does not fit there: take it off and solder the three wires to the pads.
- **0.8 to 1.0 mm between the back of the sensor and the board**, if the two are already soldered together and out of the old housing. While the sensor still sits in the old housing there is nothing to measure: the old wall fills that gap, and it is 0.8 mm thick there.
- **The sensor in the middle of the board's width**, and the row of its three lead holes 4.6 mm from the board's edge beside the sensor's tip.

If your board is a little longer or wider, file its edges back where there is no copper. Otherwise change the first two numbers of `HALL_BOARD` in `parameters.py`, which are the board's length and width (the third is its thickness), and rebuild: the base changes. For a longer board the shelf ends earlier, and for a wider one its two ribs stand further apart. A board up to 13.3 mm long and 17.6 mm wide can be given room that way. Beyond that the build stops and says so. A longer board would leave too little of the shelf under the sensor: shorten it at the end the cable leaves from. A wider one would put a rib into the back wall: file back the two edges at the ends of the row of leads. The base takes the sensor to sit in the middle of the board's width. Up to 0.6 mm off the middle needs nothing. Beyond that, give `HALL_BOARD` a width of twice the distance from the middle lead to the board's farther edge, so that both ribs clear the board (17.6 mm at most, as before). If the lead holes are not 4.6 mm from the edge beside the sensor's tip, set `HALL_BOARD_LEAD` as well, to that distance less 2.2 mm. The build stops with a message if less than 2 mm of the board would then lie under the shelf, and its own checks fail if the board would run into the base.

The numbers in section 3 of the assembly page are those of the 12.4 mm board. After a rebuild for a longer one, the gap the board is lowered through is the board's length plus 0.65 mm, and the piece slides a little less far onto the shelf: 2.2 mm for a 13.3 mm board, where the page says about 3 mm.

## 4. Stock check

- **11 M3 heat-set inserts** and **4 M2 inserts**. The previous build used 6 and 8. One more of each is worth having, for the practice holes in the fit coupon.
- **11 M3 × 8 screws** and 2 M3 washers. If the mirror clamp was never put on the motor's shaft, one more M3 × 8 and an M3 nut for its pinch screw.

## 5. When the slit arrives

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
