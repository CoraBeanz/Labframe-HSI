# First light, focus and scanning

This page takes the assembled instrument to its first spectrum, through the four focus and alignment steps, and on to scanning. It describes what to do and what to expect to see. The code to do it is yours to write: there is a list of the pieces at the end.

Everything runs from the PC over two USB cables: the camera, and the scan controller, which is the previous build's ESP32 and driver module on a breadboard ([assembly.md](assembly.md), section 9). For Python on the PC, `pip install opencv-python pyserial numpy` covers both.

## A. The camera on its own

Do this before the camera goes on the instrument ([assembly.md](assembly.md), step 7).

1. Wrap one turn of PTFE tape round the thread of the 16 mm lens and screw it into the camera board's lens holder.
2. Plug the camera into the PC. It is a standard USB camera, so the Windows Camera app shows its picture with no driver. Choose 1280 × 800.
3. **Focus at infinity.** Point it out of a window at something at least 50 m away and turn the lens until it is as sharp as it gets. The spectrograph feeds this lens parallel light, which is what light from far away is. This sets the camera for the whole life of the instrument, so take a minute over it. The tolerance is about a twentieth of a turn.
4. Note which way up the board is when the picture is upright. The long side of the picture has to end up horizontal on the instrument.

Things to know about this camera, from section B on:

- It offers two video formats. **YUY2** is uncompressed and gives 10 frames per second at full size. **MJPG** is compressed and gives up to 100. Compression damages faint spectra, so use YUY2 for measurements.
- The video is 8-bit: 256 grey levels.
- Turn **auto exposure off** and set exposure and gain yourself. An exposure that changes by itself makes frames impossible to compare.
- From Python, OpenCV's `VideoCapture` reads it. The properties to look up are the frame size, the FOURCC (to choose YUY2), auto exposure, exposure and gain. On Windows the exposure value is a power of two: −5 means 1/32 s.

## B. First spectrum

**Write item E1 first** (the list is at the end of this page): a few lines of Python that show the camera's live picture in YUY2, with auto exposure off and the exposure and gain set by you. Everything in sections B and C is judged on that picture. The Windows Camera app will do for a first look, but it chooses the exposure itself, so its picture cannot be compared from one minute to the next.

With the instrument assembled as far as step 7 of the assembly page (no scan head, no port plug, lid resting loosely on top):

1. Put a lamp or a sheet of white paper lit by the halogen lamp in front of the **port**, the round hole at the end of the scan chamber. With the mirror out, the instrument looks straight out through it.
2. Start with a long exposure, about a tenth of a second (−3 or −4 in OpenCV on Windows), and raise the gain until something shows.

You should see the whole picture light up, brightest somewhere in the middle and fading toward the left and right edges. Left to right is wavelength, with 507 nm at one edge and 961 nm at the other. Top to bottom is position along the slit. The spectrum fills the sensor in both directions, so there are no edges to see. It fades at the blue end because the filter cuts in and a halogen lamp is weak there, and at the infrared end because the sensor is.

Move a hand in front of the port: the picture should darken. Hold a pen horizontally in front of the port at arm's length: a soft dark horizontal streak should appear.

If the picture is an even grey that does not change when you cover the port, room light is getting in from above. Seat the lid.

If the picture is black:

- Lengthen the exposure and raise the gain. The signal is faint compared with an ordinary camera picture.
- Is the cartridge in the wide slot, with the film's rainbows left and right?
- Look into the port with a torch: you should see the objective, and nothing in front of it.
- Lift the lid for a moment. The picture should go grey with room light. If it stays black, the camera is not delivering frames.

## C. Focus and alignment

Four adjustments, in this order. Each one is judged on the screen. For C1 and C3 the lid has to come off while you turn something: shade the instrument or dim the room for that, and put the lid back to look.

### C1. Collimator focus (the 25 mm lens)

**Light:** a fluorescent lamp (the CFL bulb) in front of the port. Its spectrum is a set of sharp lines. The brightest are green at 546 nm and red at 611 nm.

**On screen:** bright vertical stripes.

**Do:** take the lid off, turn the collimator's head a little with a fingertip, put the lid back, look. Work in eighths of a turn. The stripes get narrower, then wider again. If they only get wider, you are turning the wrong way. Leave the lens where they are narrowest. A well-focused line is about 11 pixels wide, which is the image of the slit itself.

If you lose your place, go back to the rough position of assembly step 4.1 (a gap between the block and the lens's shoulder of your measured back focus minus 7 mm) and start again. The sharpest point is within about two turns of it.

### C2. Camera clocking (the camera plate)

**Light:** halogen on white paper about 1 m in front of the port. Stick a strip of dark tape 15 to 20 mm wide **horizontally** across the paper, at a height that puts it near the middle of the picture. A dark thread also works, but its streak is fainter.

**On screen:** the lit picture with a dark band running across it from left to right. Its edges are soft, because the objective is only roughly focused so far.

**Do:** with the two plate screws just loose, turn the plate until one edge of the band stays on the same pixel row from the left edge of the picture to the right. Within 2 or 3 rows is enough: one resolved point of the picture is about 10 rows tall. Tighten the screws. The spectrum now runs along the pixel rows.

### C3. Slit clocking (the slit disc)

**Light:** the fluorescent lamp again.

**On screen:** the vertical stripes. Each one is slightly curved, like a bracket. That curve is normal (it is the "smile", 4 to 9 pixels at the two ends of the spectrum) and is corrected later in software.

**Do:** take the lid off and loosen the slit clamp a quarter turn. Turn the disc with a fingertip in the recess in front of it, put the lid back and look, until the stripes stand upright: the top and the bottom of each stripe should be the same distance off to the side of its middle. Within 2 or 3 pixels is enough, because the wavelength scale is fitted row by row later (item E8) and takes up what is left. Tighten the clamp gently.

### C4. Objective focus (the 12 mm lens)

**Light:** halogen on a sheet of paper printed with **horizontal** black and white bars about 5 mm thick, 1 m in front of the port.

**On screen:** the picture is cut into light and dark horizontal bands by the bars.

**Do:** reach into the scan chamber and turn the objective, by the part of its head that stands out of the partition, until the edges between light and dark are as crisp as they get. The lid can stay on for this. The tolerance is about a sixth of a turn. Focused at 1 m, the picture stays within that tolerance from about 0.65 m to about 2.2 m. Nearer than that, or at a far wall, it softens gradually: at 0.5 m and at infinity the blur is about as wide as the slit, which makes the picture as coarse along the line as it already is across it. If most of your scene is at another distance, focus the objective there instead.

Then finish the assembly: the controller if it is not built yet, the scan head with the port plug, and the lid (steps 9 to 12).

## D. The scan mirror

The controller's circuit and its firmware are those of the previous build, unchanged: an ESP32 and a TMC2209 driver module, on a breadboard here ([assembly.md](assembly.md), section 9) or on the previous build's controller board if you have one. The firmware talks over the ESP32's USB serial port in plain text, so a PC can drive it just as the Jetson was meant to. According to the previous repository it has so far only been run against a simulated rig, so expect to find a thing or two on the real motor. Three files in the old repository describe it:

- [`firmware/README.md`](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/firmware/README.md): the wiring, the first power-up, flashing and the first run.
- [`firmware/PROTOCOL.md`](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/firmware/PROTOCOL.md): every command and every reply.
- [`firmware/tools/mirrorctl.py`](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/firmware/tools/mirrorctl.py): a small client in Python. It is a good pattern for your own code, and handy for the checks below: `python mirrorctl.py -p COM5 STATUS`.

### D1. Before the first power-up

The six steps are for a controller that has never driven this motor, or when you are not sure that it has. If it has, skip the steps, but read the rule and the notes after them: those hold on every day.

You need a multimeter and a small screwdriver. Follow the steps in the order given here. The old `firmware/README.md` has more on each of them under "Before the first power-up", "Build and flash" and "First run", but in another order and without the step that connects the motor. Where the two differ, keep to this page.

1. **Start with the motor unconnected and the 12 V off.** The motor must not be connected to the controller until its current has been turned down in step 3. If it is connected already, disconnect it as the rule below this list says.
2. **Flash the firmware** with PlatformIO, over the USB cable alone: `pio run -e esp32dev -t upload` in the old repository's `firmware` folder. If PlatformIO does not find the board, D2 below says how to find its port and which USB driver it needs: add `--upload-port COM5` to the command, with the name of your port. If the upload stops at `Connecting...`, hold the ESP32's BOOT button until it starts.
3. **Turn the motor current down.** The driver module leaves the factory set for over four times the current this motor takes. First settle where the meter's black probe goes. Take GND at the breadboard's ground rail, never at the module's own GND pin: that pin is right beside the module's 12 V pin, and a probe that slips there shorts the supply. A jumper wire pushed into the rail, with the meter's black probe clipped or held to its other end, leaves a hand free for the next step. On the previous build's controller board, take GND at pin 3 of J5. J5 is the three-pin header printed `JETSON: MOVING TRIG GND`, at the edge of the board opposite the 12 V socket, and pin 3 is its pin furthest from the USB end: a female jumper wire pushed onto that pin does the same job. The `-` screw of J2 is the same point, but it sits beside the 12 V screw. Then, with the USB cable in and the motor still **unconnected**, switch the 12 V on. Measure the voltage between the module's potentiometer (the metal of its adjusting screw) and that GND point, and turn the potentiometer in small steps until it reads about **0.28 V**. The old pages call this voltage VREF.
4. **Check that the motor stays off while the board starts.** Hold the ESP32's EN button down, which keeps it in reset, and measure the driver module's EN pin against the same GND point. Look at the module from its potentiometer side with the potentiometer at the top: EN is the top pin of the left row, on a breadboard and on the controller board alike. If the names printed on your module stand otherwise, go by the names. The pin across from EN, printed VS or VM, carries the 12 V, so make sure of the row before the probe goes down. On a breadboard, touch the probe to the lead of the 10 kΩ resistor where it sits in the EN pin's row, not to the pin itself: that keeps it well away from the 12 V. It should read 3.3 V. If it reads near 0 V, the resistor that holds the driver off is missing or not connected (the 10 kΩ from EN to 3.3 V on a breadboard, R1 on the controller board), or, on a breadboard, an extra pin of the module sits in a hole of the EN pin's row ([assembly.md](assembly.md), section 9, step 2): find that before you go on. Switch the 12 V off, wait ten seconds (on the controller board, until the green MOTOR PWR LED is dark) and pull the USB cable before you take the module out or move a resistor. On the controller board, EN is pin 1 of the driver's socket (U2). The board's print marks it, but the mark lies under the module.
5. **Connect the motor.** Switch the 12 V off, wait as the rule below says, and pull the USB cable as well. Connect the motor, one coil to A2 and A1 and the other to B1 and B2, and the hall sensor's three wires if they are not on the breadboard yet. Section 9 of [assembly.md](assembly.md) has the table, and how to find the two coils. On the controller board, the motor plugs into J3 and the hall sensor into J4. Then switch the 12 V on and plug the USB cable back in.
6. **First run.** Send the commands from PlatformIO's serial monitor (`pio device monitor -e esp32dev`, in the same folder) or with `mirrorctl.py`, one program at a time (D2). `STATUS` should show `drv=ok`. The ESP32 checks the driver once when it starts, so if it shows `drv=noresp`, the ESP32 started before the 12 V was on: send `REBOOT`, or press the EN button, and give the board a second or two. On the bench, with nothing on the shaft, first stick a flag of tape about 30 mm long on the shaft to see the step: its tip moves 1 mm. Then send `ENABLE` (the motor holds its position), `MOVE rel=32` (the mirror turns one full step, 1.8°), `MOVE rel=-32` and `DISABLE` (the motor goes slack). The firmware answers `EV MOVED` whether or not the shaft has turned, so look at the flag, or at the mirror through the scan window if the motor is on the instrument. Take the flag off again afterwards.

**Never connect or disconnect the motor while the 12 V is on.** The voltage spike can kill the driver. That holds for every later time too, and for a motor lead that slips out of the breadboard just the same. Switch the 12 V off, wait until the supply has drained, and only then touch the motor's leads. A breadboard has no light to show it: give it ten seconds. On the controller board the green MOTOR PWR LED shows it: wait until it is dark.

On later days the order of USB and 12 V is not critical. If the USB cable went in first, `STATUS` shows `drv=noresp` until a `REBOOT`, and `ENABLE` checks the driver again in any case.

If `EV FAULT code=drv_reset` comes about half a second after every `ENABLE`, the controller carries firmware from before the old repository's last fix. Fetch its `main` branch and flash again.

The assembly page has the wiring of the controller and the test that finds the magnet's working face (section 9), and the hall sensor (section 3). The [old manual](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/docs/manual/README.md) has more background on all of it in its chapter "Mirror electronics", and on gluing the magnet and the mirror under "Stepper, magnet and mirror".

### D2. The port on Windows

- The controller shows up as a COM port: look under "Ports (COM & LPT)" in Device Manager. If nothing appears when you plug it in, install the USB driver for the chip on your ESP32 board: CP210x on a genuine DevKitC, CH340 or CH9102 on many clones.
- 921600 baud.
- Keep DTR and RTS released, or the board can reset every time the port is opened. `serial.Serial("COM5", 921600)` opens the port with both switched on. Do it the way `mirrorctl.py` does: make an empty `serial.Serial()`, set `port`, `baudrate`, `dtr = False` and `rts = False`, and only then call `open()`.
- Read whole lines and decode them with `errors="replace"`. Skip every line that does not start with `OK`, `ERR` or `EV`: after a reset the board first prints some start-up text at another speed, which arrives as garbage.
- Only one program can hold the port at a time. Close the PlatformIO monitor before you start `mirrorctl.py` or your own program.

### D3. The commands

One command per line. Every command gets one reply at once, a line that starts with `OK` or `ERR`. Things that happen later arrive as lines of their own that start with `EV`.

| Send | Reply at once | Later |
|---|---|---|
| `STATUS` | `OK STATUS state=... pos=... homed=... hall=... drv=...` | |
| `ENABLE` | `OK ENABLE drv=ok` | |
| `HOME` | `OK HOME` | Several `EV HALL ...` lines while it searches, then `EV HOMED ...`. That takes from 3 to about 25 seconds, depending on how wide a stretch of the turn the sensor sees the magnet over. If homing fails, the last line is `EV HOME_FAILED reason=...` instead |
| `MOVE pos=<n>` | `OK MOVE pos=<n>` | `EV MOVED pos=<n> ...` when the mirror has arrived and settled: a few milliseconds for one scan step |
| `STOP` | `OK STOP` | `EV STOPPED ...` when the mirror has braked to a halt. The motor stays on |
| `DISABLE` | `OK DISABLE` | The motor goes slack at once. If the mirror was moving, `EV STOPPED ...` follows |
| `CFG` | `OK CFG` and every setting | |
| `CFG <name>=<value>` | `OK CFG` and the setting changed | It is lost at the next restart unless `SAVE` follows |
| `SAVE` | `OK SAVE` | |
| `REBOOT` | `OK REBOOT` | The board restarts and sends `EV BOOT ...` |

What a first client has to get right:

- **`ENABLE`, then `HOME`, after every power-up, reset or `DISABLE`.** Before `ENABLE`, both `HOME` and `MOVE` answer `ERR ... code=disabled`. After `ENABLE` but before a `HOME` that succeeded, `MOVE` is accepted, but positions are counted from wherever the mirror happened to stand, so a scan would cover the wrong angles. `STATUS` shows `homed=1` when it is safe to scan.
- **After `OK HOME`, keep reading until a line starts with `EV HOMED` or `EV HOME_FAILED`.** The line after `OK HOME` is not the end: the `EV HALL` lines come first. Let your program wait 75 seconds before it gives up, as `mirrorctl.py` does. The firmware itself gives up after 60 and says so with `EV HOME_FAILED reason=timeout`. While it is homing, `MOVE`, a second `HOME`, `SAVE` and a `CFG` that changes a setting are refused with `ERR ... code=busy`. `STATUS` still answers.
- **After `OK MOVE`, keep reading until `EV MOVED`.**
- **Skip `EV HALL` lines that come outside of `HOME`.** The firmware sends one whenever the hall sensor changes, at any time. During a scan the magnet stays almost a quarter of a turn away from the sensor, so the magnet itself does not cause one. But a disturbance on the sensor's wire that lasts longer than the firmware's filter of 0.2 ms can cause such a line anywhere in the turn. So one can arrive in the middle of a scan. It means nothing there.
- **To stop the mirror at any moment, send `DISABLE`.** It cuts the motor current at once, also in the middle of `HOME`. `STOP` brakes the mirror to a halt and leaves the motor on. After `DISABLE` the mirror has to be enabled and homed again.
- **Stop on `EV FAULT` and on `EV BOOT`.** The first means the driver reported a problem and the motor is off. The second means the board has restarted. Either way, start again with `ENABLE` and `HOME`.

`mirrorctl.py` shows how to read the replies. Its `readline()` skips the lines that are not part of the protocol, and its `wait_for()` reads until the event it was asked for, or an `EV FAULT`, arrives. It does not stop on `EV BOOT`: it prints a note and waits on. Your own loop should stop there.

If `HOME` ends in `EV HOME_FAILED reason=not_found`, the sensor never saw the magnet. Send `DISABLE`, turn the mirror by its edges through the scan window, and watch `STATUS`: it should show `hall=1` with the magnet over the sensor and `hall=0` everywhere else. If it never shows 1, check the sensor's three wires first, then the gap between the magnet and the sensor, and last whether the magnet is in the right way up (the sensor answers to one pole only). For the last two the scan head comes out of the base, as one piece with its hall arm: three screws, after the lid. Steps 7 and 8 of section 10 of [assembly.md](assembly.md) check both on the bench. If homing works on some tries and fails on others, put a 100 nF capacitor between the sensor's red and black wires at the breadboard. The breakout board of the previous build had that capacitor right at the sensor's legs, and the bare sensor has none, so at the breadboard it may do less. The old controller board also had a place, left empty, for 1 nF from the sensor's output line to ground against motor noise: try that as well, between GPIO 33 and the ground rail. Whether either is ever needed is not known.

### D4. Numbers for this instrument

Positions are in microsteps at 32 microsteps per step. **One microstep swings the view by 0.1125°.** `HOME` finds the magnet with the hall sensor and then parks at position 0. Position 0 is the mirror at 45°: the instrument looks straight out of the scan window, give or take up to about 10° until the view is centred as described below.

| | Microsteps |
|---|---|
| Full scan range, ±20° of view | −178 to +178 |
| One line (0.225° of view, just under one slit width) | 2 |
| Lines in a full scan | 179 (every second position, both ends included) |
| Hall sensor to position 0 | 1767, which is 99.4° of the mirror. The firmware has to be given it once: `CFG home_pos=-1767`, then `SAVE` |

**Set `home_pos` before the first `HOME`.** The firmware was written for the old head, where the magnet met the sensor 40° before the working position, and its own `home_pos` is −711. In this instrument the sensor sits on the hall arm, and the magnet meets it 99.4° before the working position. So send `CFG home_pos=-1767` and then `SAVE`, once. Step 8 of section 10 of [assembly.md](assembly.md) does this on the bench. `CFG` on its own shows whether it has been done.

**Check the direction once.** The scan chamber is laid out the same way round as the old head, so the firmware counts positions the right way. What has not been tried is the firmware on the real motor, so which way the motor turns for a positive step is not known. After the first `HOME`, look in through the scan window: the mirror should sit at 45°, facing half toward the window and half toward the objective. If it shows the window its back instead, about 160° away from that, send `CFG dir_inv=1` (or `dir_inv=0` if `CFG` on its own shows that it was already 1), then `SAVE`, and `HOME` again. If it has stopped about 60° or about 140° away, `home_pos` is still −711: set it as above, and `HOME` again. The mirror has room to turn a full circle, so nothing is harmed by trying.

**Centre the view once.** Where position 0 ends up depends on where the sensor sits in its pocket, on how the hall arm sits on the motor plate and on how the sensor switches, so expect it to be off straight ahead by up to about 10° of view, which is about 90 positions either way. To trim it, stand something dark and narrow (a strip of tape on white paper, upright) straight in front of the middle of the scan window, about 1 m away. Step the mirror across the whole scan range, from −178 to +178, and note the position P at which the picture is darkest. Then set `home_pos` to its present value minus P, and send `SAVE` and `HOME`. `CFG` on its own shows the present value, which is −1767 after the step above. If the strip shows at position +12 the first time, that is `CFG home_pos=-1779`. A second trim starts from the value the first one set, not from −1767. Trim again whenever the hall arm has been off the motor plate.

**Without the hall sensor.** The mirror also runs with no hall arm on the head, and then the camera does the homing. Without the arm, cover the notch in the motor plate's back edge with dark tape, so that no light comes into the scan chamber there. The firmware accepts `MOVE` after `ENABLE` without a `HOME`, and counts positions from wherever the mirror stood. Step the mirror with `MOVE rel=<n>` while your program watches the picture, find the two positions at which the view enters and leaves the scan window, move to the middle between them, and send `ZERO`: that position is now 0, as it is after `HOME`. Positions run only from −3200 to +3200, half a turn each way from where the mirror stood at power-up. Search one way and then the other, and if a `MOVE` answers `ERR ... code=range`, send `ZERO` where the mirror stands and go on from there. It takes light, a program of your own and a search over up to a full turn, and it has to be done again after every power-up, reset or `DISABLE`. The edges of the window are out of focus, so the middle is a softer mark than the magnet: about half a degree is an estimate, not a measurement. `STATUS` goes on showing `homed=0`.

Two more things from the old `firmware/README.md` ("Calibration") that matter once you assemble data cubes: the angles of the microsteps are not perfectly even (off by up to a few percent of a full step, in a pattern that repeats every 128 microsteps), and the mirror needs about 3 ms to come to rest after a step, which the firmware waits for before it sends `EV MOVED`.

**The motor current drops when the mirror stands still.** Once the mirror has stood for 0.44 s, the firmware eases the current down to half (the setting `ihold`, 50%). Its own `SCAN` command keeps the full current between lines, so that the mirror cannot shift as the current changes. A scan made of single moves, as in item E6, does not get that. Whether the half current moves the mirror by anything that shows is not known. To rule it out when a line takes longer than about 0.4 s, send `CFG ihold=100` before the scan and `CFG ihold=50` after it. The motor then runs as warm as it does in the old build's scans.

## E. What to write yourself

Roughly in this order. Each piece is small, and each one shows you something new on the screen.

1. **Grab a frame** with fixed exposure and gain, and show it live. Sections B and C use this.
2. **Dark frame.** Cover the window, average a few frames, and subtract that from everything after.
3. **Wavelength scale.** Take a frame of the fluorescent lamp, add up the middle rows into one curve, and find the pixel positions of its peaks. Fit a curve through (pixel, known wavelength). The optical model gives a first guess to find the lines with: in [`optics/results/summary_500.json`](../optics/results/summary_500.json), `pixel_to_nm_cubic` is the wavelength as a cubic in pixels counted from the centre column. The sign of the pixel count depends on which way up the camera is.

   Once your own scale is fitted, look where the red end of it falls. Beyond a certain wavelength the columns also receive second-order light: blue-green light of half the wavelength, which the yellow filter does not fully stop. For a filter whose edge sits at exactly 495 nm that limit is 970 nm, which by design is 9 nm, about 25 columns, beyond the red edge of the sensor. The edge of an individual filter may sit up to 6 nm either side of 495 nm, and that moves the limit by twice as much: anywhere from 958 to 982 nm. So the safe rule for any filter is **not to use the columns beyond 958 nm**. In a build that comes out as drawn those are the last 10 columns or so. You can look for second-order light directly: light the white paper with an LED lamp alone. A white LED gives out almost no infrared, so whatever shows in the columns beyond about 800 nm in that frame is second-order or stray light.
4. **One line of the scene as spectra.** Average blocks of pixels: about 10 rows by 11 columns is one resolved point.
5. **Move the mirror** from Python over the serial port: open the port as in D2, then enable, home and move, reading the replies as in D3.
6. **Scan.** For each of the 179 positions from −178 to +178 in steps of 2: move, wait for `EV MOVED`, read and **throw away the frame that was on its way**, keep the next one and store it. The camera runs freely and nothing ties it to the mirror, so the first frame to arrive after a move began its exposure before the mirror got there, and a capture program may be holding older frames in a queue as well. To find out how many frames to throw away, put something recognisable in the scene, make one large move (from −178 to +178), and count the frames until the picture has changed completely. The stack of kept frames is the data cube.
7. **White reference.** Scan a white PTFE sheet under the same light and divide by it. That turns raw counts into reflectance and removes the lamp's colour and the sensor's sensitivity curve in one step.
8. **Smile.** The same lamp line lands on a slightly different column in each row. Fit the wavelength scale per row, or per block of rows.

The previous repository has a complete calibration package (`calibration/`) built for its own camera. It is a useful reference for steps 3, 7 and 8.

## How much light to expect

See the last section of [how_it_works.md](how_it_works.md). In short: use the halogen lamp close to the scene, expect exposures of 30 to 200 ms per line, and add pixels together. At 100 ms per line, with one frame thrown away after every mirror step, a full scan of 179 lines takes about 40 seconds. With two thrown away it takes about a minute.
