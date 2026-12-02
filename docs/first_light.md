# First light, focus and scanning

This page takes the assembled instrument to its first spectrum, through the four focus and alignment steps, and on to scanning. It describes what to do and what to expect to see. The code to do it is yours to write: there is a list of the pieces at the end.

Everything runs from the PC over two USB cables: the camera, and the scan controller from the previous build.

## A. The camera on its own

Do this before the camera goes on the instrument ([assembly.md](assembly.md), step 8).

1. Wrap one turn of PTFE tape round the thread of the 16 mm lens and screw it into the camera board's lens holder.
2. Plug the camera into the PC. It is a standard USB camera, so the Windows Camera app shows its picture with no driver. Choose 1280 × 800.
3. **Focus at infinity.** Point it out of a window at something at least 50 m away and turn the lens until it is as sharp as it gets. The spectrograph feeds this lens parallel light, which is what light from far away is. This sets the camera for the whole life of the instrument, so take a minute over it. The tolerance is about a twentieth of a turn.
4. Note which way up the board is when the picture is upright. The long side of the picture has to end up horizontal on the instrument.

Things to know about this camera for later:

- It offers two video formats. **YUY2** is uncompressed and gives 10 frames per second at full size. **MJPG** is compressed and gives up to 100. Compression damages faint spectra, so use YUY2 for measurements.
- The video is 8-bit: 256 grey levels.
- Turn **auto exposure off** and set exposure and gain yourself. An exposure that changes by itself makes frames impossible to compare.
- From Python, OpenCV's `VideoCapture` reads it. The properties to look up are the frame size, the FOURCC (to choose YUY2), auto exposure, exposure and gain. On Windows the exposure value is a power of two: −5 means 1/32 s.

## B. First spectrum

With the instrument assembled as far as step 8 of the assembly page (no scan head, no port plug, lid resting loosely on top):

1. Put a lamp or a sheet of white paper lit by the halogen lamp in front of the **port**, the round hole at the end of the scan chamber. With the mirror out, the instrument looks straight out through it.
2. Start with a long exposure and some gain.

You should see the whole picture light up, brightest somewhere in the middle and fading toward the left and right edges. Left to right is wavelength, with 507 nm at one edge and 961 nm at the other. Top to bottom is position along the slit. The spectrum fills the sensor in both directions, so there are no edges to see. It fades at the blue end because the filter cuts in and a halogen lamp is weak there, and at the infrared end because the sensor is.

Move a hand in front of the port: the picture should darken. Hold a pen horizontally in front of the port at arm's length: a soft dark horizontal streak should appear.

If the picture is an even grey that does not change when you cover the port, room light is getting in from above. Seat the lid.

If the picture is black:

- Lengthen the exposure and raise the gain. The signal is faint compared with an ordinary camera picture.
- Is the cartridge in the wide slot, with the film's rainbows left and right?
- Look into the port with a torch: you should see the objective, and nothing in front of it.
- Lift the lid for a moment. The picture should go grey with room light. If it stays black, the camera is not delivering frames.

## C. Focus and alignment

Four adjustments, in this order. Each one is judged on the screen.

### C1. Collimator focus (the 25 mm lens)

**Light:** a fluorescent lamp (the CFL bulb) in front of the port. Its spectrum is a set of sharp lines. The brightest are green at 546 nm and red at 611 nm.

**On screen:** bright vertical stripes.

**Do:** take the lid off, turn the collimator's head a little with a fingertip, put the lid back, look. Work in eighths of a turn. The stripes get narrower, then wider again. Leave it where they are narrowest. A well-focused line is about 11 pixels wide, which is the image of the slit itself.

Shade the instrument or dim the room while the lid is off.

### C2. Camera clocking (the camera plate)

**Light:** halogen on white paper in front of the port, with a dark thread or a strip of tape stretched **horizontally** across the paper.

**On screen:** the lit picture with a thin dark streak running across it from left to right.

**Do:** with the two plate screws just loose, turn the plate until the streak stays on the same pixel row from the left edge of the picture to the right. Tighten the screws. The spectrum now runs exactly along the pixel rows.

### C3. Slit clocking (the slit disc)

**Light:** the fluorescent lamp again.

**On screen:** the vertical stripes. Each one is slightly curved, like a bracket. That curve is normal (it is the "smile", 4 to 8 pixels at the ends) and is corrected later in software.

**Do:** loosen the slit clamp a quarter turn. Turn the disc with a fingertip in the recess in front of it until the stripes stand upright: the top and the bottom of each stripe should be the same distance off to the side of its middle. Tighten the clamp gently.

### C4. Objective focus (the 12 mm lens)

**Light:** halogen on a sheet of paper printed with **horizontal** black and white bars about 5 mm thick, 1 m in front of the port.

**On screen:** the picture is cut into light and dark horizontal bands by the bars.

**Do:** reach into the scan chamber and turn the objective until the edges between light and dark are as crisp as they get. The tolerance is about a sixth of a turn. Focused at 1 m, the picture stays within that tolerance from about 0.65 m to about 2.2 m. Nearer than that, or at a far wall, it softens gradually: at 0.5 m and at infinity the blur is about as wide as the slit, which makes the picture as coarse along the line as it already is across it. If most of your scene is at another distance, focus the objective there instead.

Then finish the assembly: scan head, port plug and lid (steps 10 to 12).

## D. The scan mirror

The controller and its firmware are those of the previous build, unchanged. The firmware talks over the ESP32's USB serial port in plain text, so a PC can drive it just as the Jetson was meant to. According to the previous repository it has so far only been run against a simulated rig, so expect to find a thing or two on the real motor. Its full description is [`firmware/PROTOCOL.md`](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/firmware/PROTOCOL.md) in the old repository, and [`firmware/tools/mirrorctl.py`](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/firmware/tools/mirrorctl.py) there is a client for it.

The essentials:

- 921600 baud. Keep DTR and RTS released when opening the port, or the board resets.
- One command per line, one reply per command: `ENABLE`, `HOME`, `MOVE pos=<n>`, `STATUS`, `DISABLE`. A reply starts with `OK` or `ERR` and comes at once. When a move or a homing run has finished, a second line follows, an event that starts with `EV`: `EV MOVED` or `EV HOMED`.
- Positions are in microsteps at 32 microsteps per step. **One microstep swings the view by 0.1125°.**
- `HOME` finds the magnet with the hall sensor and then parks at position 0. Position 0 is the mirror at 45°: the instrument looks straight out of the scan window.

Numbers for this instrument:

| | Microsteps |
|---|---|
| Full scan range, ±20° of view | −178 to +178 |
| One line (0.225° of view, just under one slit width) | 2 |
| Lines in a full scan | 179 (every second position, both ends included) |
| Hall sensor to position 0 | 711, which is the firmware's default `home_pos` of −711 |

**Check the direction once.** The scan chamber is laid out the same way round as the old head, so the firmware's numbers apply as they are. What has not been tried is the firmware on the real motor, so which way the motor turns for a positive step is not known. After the first `HOME`, look in through the scan window: the mirror should sit at 45°, facing half toward the window and half toward the objective. If it has stopped about 80° away from that, send `CFG dir_inv=1` (or `dir_inv=0` if it was already 1), then `SAVE`, and `HOME` again. The mirror has room to turn a full circle, so nothing is harmed by trying.

## E. What to write yourself

Roughly in this order. Each piece is small, and each one shows you something new on the screen.

1. **Grab a frame** with fixed exposure and gain, and show it.
2. **Dark frame.** Cover the window, average a few frames, and subtract that from everything after.
3. **Wavelength scale.** Take a frame of the fluorescent lamp, add up the middle rows into one curve, and find the pixel positions of its peaks. Fit a curve through (pixel, known wavelength). The optical model gives a first guess to find the lines with: in [`optics/results/summary_500.json`](../optics/results/summary_500.json), `pixel_to_nm_cubic` is the wavelength as a cubic in pixels counted from the centre column. The sign of the pixel count depends on which way up the camera is. Once your own scale is fitted, look where 970 nm falls. By design it is 9 nm, about 25 columns, beyond the red edge of the sensor. If your spectrum sits further toward the red and 970 nm is on the sensor, do not use the columns beyond it: they also receive second-order light, blue-green light of half the wavelength that the yellow filter does not fully stop.
4. **One line of the scene as spectra.** Average blocks of pixels: about 10 rows by 11 columns is one resolved point.
5. **Move the mirror** from Python over the serial port: enable, home, move, read the replies.
6. **Scan.** For each of the 179 positions from −178 to +178 in steps of 2: move, wait for the `EV MOVED` event (it comes after the `OK MOVE` reply, once the mirror has settled), grab a frame, store it. The stack is the data cube.
7. **White reference.** Scan a white PTFE sheet under the same light and divide by it. That turns raw counts into reflectance and removes the lamp's colour and the sensor's sensitivity curve in one step.
8. **Smile.** The same lamp line lands on a slightly different column in each row. Fit the wavelength scale per row, or per block of rows.

The previous repository has a complete calibration package (`calibration/`) built for its own camera. It is a useful reference for steps 3, 7 and 8.

## How much light to expect

See the last section of [how_it_works.md](how_it_works.md). In short: use the halogen lamp close to the scene, expect exposures of 30 to 200 ms per line, and add pixels together. With 100 ms per line a full scan takes about 20 seconds.
