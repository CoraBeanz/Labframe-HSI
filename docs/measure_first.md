# Measure first

Most dimensions in [`parameters.py`](../parameters.py) come from vendor drawings or from your calipers. A few are estimates. The design has adjustment for all of them, but two are worth ten minutes with calipers before a long print, and two more are quick stock checks.

## 1. Back focus of the 25 mm lens (the important one)

The collimator has to sit with its focus exactly on the slit. The design assumes the focus is **9 mm** behind the rear end of the lens barrel, from your "about 9 mm". It works from about **8 to 11 mm**. At 7 mm the lens has run out of thread and at 12 mm it touches the grating wall, and a little travel has to be left over on each side for finding focus and for the slit foil sitting deeper or shallower than estimated.

How to measure it:

1. Stand facing a bright window with a wall or a sheet of white paper behind the lens.
2. Hold the 25 mm lens with its front (the 17 mm head) toward the window and its threaded end toward the paper.
3. Move it until the view outside (something at least 10 m away) is sharp on the paper.
4. Measure the gap between the paper and the rear end of the threaded barrel. The depth rod of the calipers works, or cut a strip of card to the gap and measure the card.

The paper method is good to about half a millimetre. So if you read between 8.5 and 10.5 mm, print as is. If you read anything else, set `COLL_BFL` in `parameters.py` to what you measured and rebuild (see [tools/README.md](../tools/README.md)): the core block and the base both change.

## 2. The camera board

The camera plate assumes the Arducam listing's numbers:

- **Mounting holes 34 mm apart** (centre to centre) in a square, and an M2 screw passes through them.
- **The board is 38 mm square.** A low rim on the plate surrounds it with 0.3 mm to spare.
- **Nothing on the lens side of the board is taller than 3 mm**, apart from the lens holder itself. The board sits on standoffs 3 mm high, 6.5 mm across, at the four holes.
- **The largest picture size the camera offers is 1280 × 800.** Plug it into the PC and look in the Windows Camera app's settings. That confirms the sensor is the OV9281 the design is sized for. The listing's own specification table also names a larger sensor (OV2311, 1600 × 1200). If your camera offers that size, nothing printed changes, because the pixels are the same 3 µm. The middle 1280 × 800 of the picture then behaves exactly as described here. Treat the pixels outside it with caution: they are dimmer, and the extra columns reach past the 495 to 990 nm range that the filter keeps clean.

If the hole spacing or the board size is different, change `CAM_HOLE_PITCH` or `CAM_BOARD` and rebuild: only the camera plate changes. If something on the board is taller than 3 mm, raise `CAM_STANDOFF_H`: that moves the camera wall as well, so the base changes too.

## 3. Stock check

- **11 M3 heat-set inserts** and **4 M2 inserts**. The previous build used 6 and 8. One more of each is worth having, for the practice holes in the fit coupon.
- **11 M3 × 8 screws** and 2 M3 washers.

## 4. When the slit arrives

Look at the disc from the edge and from both faces, and find **which face the slit foil is nearer to**. That face goes toward the objective. Nothing needs changing for this, it only decides which way round the disc goes in. If you can measure how deep the foil sits below that face, note it as `SLIT_FOIL_DEPTH` for the record. The estimate is 0.6 mm. Any depth from 0 to 1.25 mm is within the focus range, and with the nearer face toward the objective it cannot be deeper than that, because 1.25 mm is the middle of the disc.

## Already confirmed

For the record, these came from your calipers on 2026-12-01 and are in `parameters.py` marked `[measured]`:

| What | Value |
|---|---|
| Camera's lens holder: height above the board | about 9 mm |
| Camera's lens holder: width | about 13 mm |
| 25 mm lens: length of thread | about 9 mm |
| 25 mm lens: back focus | about 9 mm (item 1 above pins it down) |
| The 16 mm lens fits the camera's holder | yes |
