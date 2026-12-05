# How it works

This page follows the light through the instrument one part at a time. For each part it says what the part does, why this particular one was chosen, and which number in the specification it sets. The formulas are simple enough to check on a calculator.

![Top view of the light path from the optical model](../optics/results/layout_500.png)

## The idea in four sentences

A normal camera records two directions of space and no spectrum. This instrument gives up one direction of space to make room for the spectrum: a narrow slit lets through a single line of the scene, and a grating spreads every point of that line into its colours. One camera frame is therefore a picture with position along the line on one axis and wavelength on the other. A mirror in front then moves the line across the scene, one step per frame, and the stack of frames is the full data cube.

## The parts, in the order the light meets them

### 1. Scan mirror

A flat mirror on a small stepper motor, sitting at 45° in front of the first lens. Light from the scene comes in through the window in the front of the instrument, and the mirror turns it 90° into the lens.

Turning the mirror by an angle swings the view by twice that angle. The motor is driven at 32 microsteps, so one microstep turns the mirror 0.056° and the view 0.1125°. Scanning moves two microsteps per line, 0.225°, which is just under the thickness of one line (0.24°, see the slit below). A full scan of ±20° is 179 lines: every second position from −178 to +178.

The mirror, its clamp, the motor and the magnet come from the previous build unchanged, and so do the controller's circuit and its firmware. The hall sensor that finds the mirror's starting angle is a bare one of the same type, with three wires soldered to it.

### 2. Objective lens (12 mm)

This lens makes a small, upside-down image of the scene on the slit. It is focused for a scene 1 m away.

Why the 12 mm lens and not the 16 mm one: the light has to leave this lens heading nearly straight down the axis, because the camera lens further along is only so big. The 12 mm lens (Commonlands CIL122) sends its light out within 6° of the axis. The 16 mm lens sends it out at up to 17°, and a quarter of the light from the ends of the line would miss the camera lens. The model shows this in [throughput_500.png](../optics/results/throughput_500.png). Many spectrographs add a "field lens" at the slit to fix this. Choosing the right objective makes that extra part unnecessary.

### 3. Slit (50 µm wide, 10 mm long)

A thin metal foil with a very narrow gap, placed exactly where the objective forms its image. Only the part of the image that falls on the gap gets through. That is the one line of the scene the instrument sees at any moment.

The slit width sets two things at once:

- **How thick the line is.** 50 µm seen through a 12 mm lens is an angle of 0.05 / 12 = 4.2 milliradians, or 0.24°. At 1 m that is a line 4.2 mm thick.
- **How sharp the spectrum is**, because the camera ends up taking a picture of the slit in each colour (see step 8). A narrower slit gives a sharper spectrum and a thinner line, and less light in proportion.

Only the middle 3.85 mm of the slit's length is used. That is what fits on the sensor, and it gives a line 18.2° long: 320 mm at 1 m.

Just in front of the slit the printed block has a small rectangular window, 3.0 by 5.6 mm, called the field mask. It stops the rest of the objective's image from getting into the spectrograph and bouncing around.

### 4. Collimator lens (25 mm)

This lens sits one focal length (25 mm) behind the slit, so the light from each point of the slit leaves it as a parallel beam. A grating bends light by an amount that depends on the angle it arrives at, so every ray of one colour from one point has to arrive at the same angle. Parallel light does that.

Between this lens and the camera lens the light is parallel, and that has a useful side effect: parts in this stretch can be a little off in position without blurring anything. All the joints between printed parts are placed here.

### 5. Long-pass filter (495 nm)

A yellow glass disc that blocks blue light and passes everything from about 495 nm upward. It is there because a grating makes more than one spectrum. The "second order" spectrum is spread twice as far as the first, so second-order light of wavelength λ lands exactly where first-order light of 2λ lands. Without the filter, blue at 430 nm would land on top of the near infrared at 860 nm and the two could not be told apart. The filter's edge is not perfectly sharp: it passes about half the light at 495 nm and still about 5% at 485 nm. The second order of 485 nm lands where 970 nm would be, and that is just past the end of the sensor (961 nm). The edge of an individual filter may sit up to 6 nm either side of 495 nm, so the safe habit is not to use the last 10 columns at the red end: see item E3 of [first_light.md](first_light.md).

### 6. Grating (500 lines per mm)

A sheet of clear film with 500 fine grooves per millimetre, running up and down, parallel to the slit. It bends each colour sideways by a different angle:

```
sin(angle) = wavelength / groove spacing
```

The groove spacing is 1 / 500 mm = 2000 nm. So:

| Wavelength | Angle |
|---|---|
| 507 nm | 14.7° |
| 740 nm | 21.7° |
| 961 nm | 28.7° |

The camera looks back along the 21.7° direction, which is why the instrument has a bend in it. That angle is printed into the base, so it is right without any adjustment.

A good share of the light goes straight through the grating unbent (the "zero order"). It enters the camera lens 21.7° off its axis and lands 6.2 mm to the side of the sensor's centre. The sensor is only 1.9 mm wide either side of centre, so the zero order misses it.

### 7. Camera lens (16 mm)

This lens does the reverse of the collimator: it takes parallel beams and brings each to a point on the sensor. Where the point lands depends on the angle the beam came in at, so each colour gets its own position. The 16 mm lens (Commonlands CIL161) screws straight into the camera board's own lens holder, so no printed part has to hold it to the sensor.

Its opening (7.8 mm across) is also the narrowest point of the whole light path, so it decides how much light gets through. Seen from the slit, it accepts an f/3.2 cone.

How far apart the colours land:

```
spread on the sensor = camera focal length / (groove spacing × cos(angle))
                     = 15.6 mm / (2000 nm × cos 21.7°)
                     = 8.4 µm per nm
```

The pixels are 3 µm, so one pixel is 3 / 8.4 = **0.36 nm**, and 1280 pixels cover 454 nm: 507 to 961 nm.

### 8. Sensor

An OV9281: 1280 × 800 pixels of 3 µm, monochrome, global shutter, on a USB camera board (Arducam B0332). Monochrome matters: a colour sensor has a filter pattern on its pixels that would get in the way.

The collimator and camera lens together form an image of the slit on the sensor, one image for each colour, side by side. The image is smaller than the slit by the ratio of the two focal lengths, 15.6 / 25 = 0.62, and slightly stretched sideways by the grating:

```
width of the slit's image = 50 µm × 0.62 / cos 21.7° ≈ 34 µm ≈ 11 pixels
spectral resolution       = 34 µm / 8.4 µm per nm    ≈ 4 nm
```

So two colours closer than about 4 nm blur into one. The pixels sample the spectrum 11 times finer than that, which means neighbouring pixels can be added together to cut noise without losing anything.

## What one camera frame looks like

![Wavelength against pixel column, and the curve of a spectral line](../optics/results/spectrum_map_500.png)

- **Left to right** is wavelength, 507 nm at one edge and 961 nm at the other (which edge depends on which way up the camera is mounted).
- **Top to bottom** is position along the line of sight: 800 rows cover 18.2°.

Under a lamp with a smooth spectrum the whole frame is lit, brightest in the middle of the wavelength range and fading toward both ends. Under a fluorescent tube it shows bright vertical lines, one for each emission line of the tube. Those lines are how the wavelength scale gets calibrated.

Two small distortions are built into any simple spectrograph, and the model predicts how big they are here:

- **Smile.** A spectral line is slightly curved, like a bracket. Its ends are 4 to 9 pixels (1.5 to 3 nm) away from where its middle is. The right-hand plot above shows the curve.
- **Keystone.** The picture along the slit is very slightly longer at both ends of the spectrum than in its middle, by about 3 pixels at each end of the line.

Both are fixed and repeatable, so they are measured once with a lamp and corrected in software.

## From frames to a data cube

1. Home the mirror, then move it to the start of the scan.
2. Take a frame. That is one line of the scene, with a spectrum for every point along it.
3. Step the mirror two microsteps, let the frame that was being exposed during the step go by, and take the next one.
4. After 179 frames, stack them. The result has three axes: scan line, position along the slit, wavelength.

The detail the instrument can really resolve is coarser than the pixel counts suggest, because of the slit:

| Axis | Raw samples | Resolved elements |
|---|---|---|
| Across the scan | 179 lines | 179 (0.225° steps of a 0.24° thick line) |
| Along the slit | 800 pixels of 0.023° | about 80 if averaged to match the line thickness |
| Wavelength | 1280 pixels of 0.36 nm | about 110 bands of 4 nm |

## How much light there is

Not much: a spectrograph throws most of the light away on purpose. The slit keeps a 0.24° sliver of the scene, and the grating then spreads that over 1280 pixels. [`optics/light_budget.py`](../optics/light_budget.py) estimates 10 to 30 electrons per pixel in a 30 ms exposure for a matte grey surface lit by a bare 50 W halogen bulb at half a metre. Added up over the block of pixels that one resolved point covers (11 by 10 pixels), that is 1000 to 4000 electrons, which is a usable signal.

In practice this means: use a bright halogen lamp close to the scene, expect exposures of 30 to 200 ms per line, and add pixels together. Halogen is the right kind of lamp because its spectrum is smooth and reaches into the infrared. White LEDs stop at about 700 nm.

## Where the numbers come from

Most numbers on this page are computed by [`optics/model.py`](../optics/model.py) from the values in [`parameters.py`](../parameters.py), and written to [`optics/results/summary_500.json`](../optics/results/summary_500.json). The filter figures come from [`optics/margins.py`](../optics/margins.py) and the light figures from [`optics/light_budget.py`](../optics/light_budget.py). The reasoning behind the choices is in [design_notes.md](design_notes.md).
