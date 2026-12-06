# Assembly

From printed parts to an instrument that scans. This page is for one instrument with the bought slit (Thorlabs S50LK) and the 500 lines/mm grating film. Allow three evenings: one for the inserts and the hall sensor, whose glue cures overnight with the base open, one up to the first spectrum, and one for the controller and the scan head. If the magnet and the mirror are not glued to the clamp yet, their glue needs a night in the open as well. Build the controller while the printer runs, find the magnet's working face when you try the hall sensor in section 3, and glue both on the first evening ([section 10](#10-scan-head) says how). Otherwise allow a fourth evening.

> **This part of the page is being rewritten (6 December 2026).** The hall sensor no longer goes onto the post inside the base: by hand, nobody can glue it at the bottom of the scan chamber. It now sits on a printed arm, `hall_arm.stl`, which is screwed to the motor plate, so it is soldered, glued and tried on the bench, and the scan head goes into the base as one piece. Print `hall_arm.stl` and the new `motor_plate.stl` ([cad/PRINT_LIST.md](../cad/PRINT_LIST.md)). The base and the lid stay as they are. Sections 3, 9 and 10 below still describe the post, while the pictures of this page already show the arm. Until the text is rewritten, leave the hall sensor out of the base: sections 4 to 8 do not need it.

![Exploded view with every part named](../cad/renders/exploded.png)

## The build at a glance

| Step | What you do |
|---|---|
| [1. Print](#1-print) | The fit coupon first: it picks one of three core blocks. Then eight more parts |
| [2. Heat-set inserts](#2-heat-set-inserts) | Eleven M3 and four M2 go in with a soldering iron |
| [3. Hall sensor](#3-hall-sensor) | Solder three wires to the bare sensor, test it, glue it into its pocket in the scan chamber, cover its bare legs, and lead the wires out through the back wall |
| [4. Core block](#4-core-block) | On the bench: both lenses, the slit and its clamp go into the block |
| [5. Core block into the base](#5-core-block-into-the-base) | Down onto its pad, the objective coming down the slot in the partition. Two screws |
| [6. Filter and grating](#6-filter-and-grating) | Both drop into slots in the grating wall |
| [7. Camera](#7-camera) | Focus its lens at infinity, screw the board to its plate and the plate to the camera wall |
| [8. First light and alignment](#8-first-light-and-alignment) | The first spectrum, then four adjustments, on [first_light.md](first_light.md) |
| [9. Controller on a breadboard](#9-controller-on-a-breadboard) | The ESP32, the driver module and the 12 V supply. Try the hall sensor and find the magnet's working face |
| [10. Scan head](#10-scan-head) | Motor onto its plate, mirror clamp onto the shaft, the head into the scan chamber, then the port plug |
| [11. Lid](#11-lid) | Three screws |
| [12. Mounting and connecting](#12-mounting-and-connecting) | Onto the table, the wires to the controller, and on to scanning |

Making the hall sensor (the first half of step 3) and the controller (step 9) need no printed part, so both can be done while the printer runs.

## What to have on the bench

If the old scan head was built, the 25 mm lens, the 16 mm lens, the filter and the grating film are inside it, and the 12 mm lens is in the holder of its camera. Open the head before step 1 and take them out. Read the three points under "If the old scan head was built" in [section 10](#10-scan-head) first. They say how to switch the head off, take it off the arm and take its lid off safely. Leave the motor and the mirror on the lid for now, and stand a box over the whole lid so that no dust and no knock reaches the mirror. The magnet test of section 9 takes the mirror clamp off the motor, and section 10 takes the motor off the lid.

**Printed parts**, from [cad/PRINT_LIST.md](../cad/PRINT_LIST.md):

- [ ] Fit coupon
- [ ] Core block (the one the coupon picks) and slit clamp
- [ ] Base and lid, printed as a pair from the same set of files
- [ ] Camera plate
- [ ] Grating cartridge
- [ ] Motor plate
- [ ] Port plug

**Optics and camera:**

- [ ] Slit (Thorlabs S50LK). Hold it by its rim only
- [ ] 12 mm lens (objective), 25 mm lens (collimator) and 16 mm lens (camera lens)
- [ ] USB camera (Arducam B0332)
- [ ] Yellow long-pass filter, 12.5 mm
- [ ] Grating film, a piece about 15 × 15 mm

**For first light and the controller** ([first_light.md](first_light.md)):

- [ ] The halogen lamp and the CFL bulb
- [ ] White paper, dark tape, and a sheet printed with black bars 5 mm thick
- [ ] A PC with Python, PlatformIO and a copy of the [previous build's repository](https://github.com/CoraBeanz/linescan-hyperspectral-splatting), for its firmware

**Scan mirror and controller:**

- [ ] NEMA 8 motor with its four M2 × 5 screws
- [ ] Mirror clamp with the mirror and the magnet
- [ ] One bare A3144 hall sensor
- [ ] ESP32 board and its USB cable
- [ ] TMC2209 driver module (BIGTREETECH V1.3)
- [ ] 12 V supply with its screw-terminal adapter
- [ ] A breadboard and jumper wires, and a second breadboard if the ESP32 board has its two rows of pins 25.4 mm apart (section 9)
- [ ] With the old controller board in place of the breadboard: a 3-pin JST XH plug with its wires, for J4, and a female jumper wire
- [ ] Two 10 kΩ resistors, one 1 kΩ resistor and one 100 µF 25 V electrolytic capacitor

**Screws and inserts** (the full table is in [bom.md](bom.md#fasteners)):

- [ ] 11 M3 heat-set inserts and 4 M2 heat-set inserts, and one more of each for the practice holes of the fit coupon
- [ ] 11 M3 × 8 screws and 2 M3 washers. One more M3 × 8 and an M3 nut if the mirror clamp was never on the motor's shaft
- [ ] 4 M2 × 5 screws for the camera board
- [ ] 2 screws for the table, M6 or 1/4"-20

**For the hall sensor:**

- [ ] Thin stranded wire in three colours. The pictures use red, black and yellow
- [ ] Heat-shrink tube about 1.5 mm across
- [ ] Two small cable ties
- [ ] CA glue, the gel kind
- [ ] Nail varnish, to cover the sensor's bare legs. A second drop of the CA gel does it too
- [ ] A few header pins, or short pieces of solid wire, for the free ends of the wires

**Tools:**

- [ ] Soldering iron, with a long thin tip for the inserts and a fine one for the sensor, and solder
- [ ] A flat piece of metal, to press on each insert while it cools
- [ ] 2.5 mm hex key with a long arm, and a 1.5 mm key
- [ ] Flat-nosed pliers, side cutters, tweezers and a wire stripper
- [ ] Multimeter and a small screwdriver
- [ ] Calipers, a sharp knife, a magnifier and a marker pen
- [ ] PTFE thread tape and Kapton tape
- [ ] Two strips of card 0.5 mm thick, and a torch
- [ ] A glass scorer and eye protection, only if the mirror is still part of its sheet

## Names used on this page

| Name | What it is |
|---|---|
| Front wall | The long straight wall of the base with the rectangular **scan window** in it |
| Back wall | The opposite wall, with the two mounting ears at its foot |
| Scan chamber | The compartment at the window end. The mirror lives here |
| Partition | The wall between the scan chamber and the rest. It has a slot in it, open at the top, that the objective comes down |
| Pad | The raised platform just behind the partition, with two insert holes and a hexagonal pocket |
| Grating wall | The thick cross wall with two slots in its top |
| Camera wall | The angled end wall with the large teardrop-shaped opening |
| End wall | The short wall of the scan chamber opposite the partition |
| Port | The round hole in the end wall. A plug closes it at the end |
| Hall post | A small post low in the scan chamber, near the back wall. The hall sensor lies in a pocket in its top (section 3) |
| Wire hole | The small round hole low in the back wall of the scan chamber. The hall sensor's three wires leave through it |

![Cut top view with the parts and walls named](../cad/renders/section_top.png)

*The instrument cut at the height of the optical axis and seen from above, with the names used on this page. The pad lies under the core block and does not show. The coloured lines are light of three wavelengths on its way from the scene to the sensor.*

## 1. Print

Follow [cad/PRINT_LIST.md](../cad/PRINT_LIST.md). Black PETG or PLA, matte if you have it. Print the motor plate in PETG if you can: the motor runs warm, 1 to 2 W, and the previous build's notes expect PLA next to it to soften over time.

![The fit coupon from above, with its three threads and its notches](../cad/renders/fit_coupon.png)

*The fit coupon from above. The notches are cut into one long edge, above the thread they mark.*

1. **Print the fit coupon first.** It has three lens threads marked with one, two and three notches (0.2, 0.3 and 0.4 mm of clearance). Wrap one turn of PTFE tape round the thread of the 12 mm lens and of the 25 mm lens, as they will have in the block, and screw both into each thread. Either face of the coupon will do: all three threads have the same lead-in at both ends as the block has. Pick the thread both lenses turn in smoothly by hand with the least wobble:

   | Best thread | Print this core block |
   |---|---|
   | One notch | `core_block_tight.stl` |
   | Two notches | `core_block.stl` |
   | Three notches | `core_block_loose.stl` |

   If you are between two, take the looser one. A second turn of tape takes up the play.
2. The coupon also has an M3 insert hole, an M2 insert hole and an M3 clearance hole. Press an insert into each of the two insert holes to practise. An M3 screw should pass through the third.
3. Print the rest. The core block uses 0.1 mm layers, like the coupon (and the optional blade slit disc). Everything else uses 0.2 mm. Nothing needs supports. Make sure they are switched off for the core block in particular: supports inside its slit slot would stand on the face the slit seats on.

**Print the base and the lid from the same set of files.** The lid has a key that fits the slot in the base's partition. An earlier lid without the key would leave that slot open to light, and the new lid does not go down onto an earlier base.

After printing, check the core block:

- Both threads are clean. Run a lens in and out of each once.
- The slit slot is free of strings. The slot's wall on the **objective side** (the side with the finger recess in the top) is the face the slit seats on: it must be clean and flat. Pick off any blobs.
- The two small 45° ramps at the bottom of the slot, on the other wall, are whole.
- That other wall was a bridge when it printed, so a strand or two may hang from it. The nose of the slit clamp comes down just in front of it, in the middle of the slot, with 0.6 mm to spare. Cut off anything that hangs further into the slot than that.

## 2. Heat-set inserts

Eleven M3 and four M2. Set each one flush or slightly below the surface, never proud. Press a flat piece of metal on it while it cools.

![Where the fifteen inserts go](../cad/renders/step_inserts.png)

*The base from above with its ten M3 inserts: eight marked by coloured rings, and the two in the camera wall by arrows. The three small pictures show the outside of the camera wall, the top of the core block with the eleventh M3 insert, and the standoffs of the camera plate with the four M2.*

Start with the two in the pad. They are the awkward ones: they sit 41 mm down inside the base, one 4.5 mm from the front wall and the other 5.1 mm from the partition, and those are the two walls the core block is pushed against later. The second also has a post 5.5 mm behind it, the one that reaches the rim in the corner behind the partition. Use a long, thin tip. Lean the iron away from the front wall for the first, and away from the partition and that post for the second. Afterwards look at the two wall faces and at the post. If the iron has touched one of them, pare the raised spot flat with a knife before the block goes in.

| Part | Where | Qty |
|---|---|---|
| Base | The two round holes in the **pad** (not the hexagonal pocket). These two must end up 0.2 to 0.5 mm below the surface, because the core block sits on it | 2 × M3 |
| Base | The top of the three short posts in the corners of the **scan chamber**. They stop about 10 mm below the rim, and each insert sits 3.25 mm from two walls. If the iron touches a wall, pare the spot flat: the motor plate has 0.3 mm of room there | 3 × M3 |
| Base | The top of the three posts that reach the rim: one in the corner behind the partition at the back wall, one on the front wall just past the grating wall, one in the back corner of the camera wall | 3 × M3 |
| Base | The two holes in the outside face of the **camera wall**, left and right of the teardrop opening | 2 × M3 |
| Core block | The one small hole in the top face. The two larger holes are for screw heads | 1 × M3 |
| Camera plate | The four standoffs | 4 × M2 |

## 3. Hall sensor

> **Being rewritten.** This section still describes the post inside the base. See the note at the head of the page: the sensor now sits on the hall arm, and nothing is glued into the base.

**What it does.** A stepper motor does not know which way it points when it is switched on. The hall sensor gives the mirror a fixed mark to start from. A small magnet sits in the foot of the mirror clamp. Once in every turn it passes 1.2 mm above the sensor, and for as long as it is there the sensor pulls its output wire down from 3.3 V to 0 V. When the controller is told to `HOME`, it turns the mirror slowly, notes where the magnet arrives and where it leaves, and takes the middle as its mark. From that mark it is a fixed 40° of rotation (711 microsteps) to the working position, where the mirror stands at 45° and the instrument looks straight out of the scan window. So every scan starts from the same angle.

**No circuit board, and nothing to buy ready-soldered.** The sensor is an A3144: a black part 4 mm wide with three legs, from the pack the previous build bought. It is used bare. Three wires are soldered straight to its three legs, each joint gets a sleeve of heat-shrink, and the sensor lies in a pocket printed into the base. The previous build's manual gives the same way of doing without its breakout board. A sensor module on a little board of its own, as sold in electronics kits, does not fit the pocket. The one other part the sensor needs, a 10 kΩ resistor from its output to 3.3 V, sits on the breadboard with the controller (section 9).

If the old head was built, the sensor in it stays where it is, soldered to its board. Take a fresh one from the pack.

### Make it

![How to make the hall sensor: which leg is which, the bend, the wires and sleeves, and where it sits](img/hall_make.png)

*The four things to get right. In drawings 2 to 4 the sensor is seen from the side, with its printed face up. Drawing 4 looks from the back wall, which is cut away, so the partition is to the right.*

1. **Find leg 1.** Hold the sensor with its printed face toward you and its legs pointing down. Leg 1 is the left one: the supply, 5 V. Leg 2, in the middle, is ground. Leg 3, on the right, is the output. The pictures use a red wire for leg 1, black for leg 2 and yellow for leg 3. With other colours, write down which colour is on which leg before you go on.
2. **Bend the legs.** Grip all three legs in flat-nosed pliers right at the body, and bend them down together, away from the printed face, about 2 mm from the body. Anything from 1.5 to 3 mm fits. The pliers keep the bending force off the body.
3. **Cut the legs** so that 4 mm is left below the bend. Then spread the two outer legs a little, below the bend, until the three ends are about 2 mm apart. That makes room for three sleeves side by side.
4. **Cut three wires**, long enough to reach from the instrument to where the controller will stand, with some to spare. Half a metre is a comfortable length. Thin stranded wire is best, 1.3 mm across its insulation or less.
5. **Solder a wire to each leg.** Strip 3 mm. Slip a 6 mm piece of heat-shrink onto the wire first and push it a hand's width away from the end, so that the heat of soldering does not shrink it there. Lay the bare end along the leg, with the wire leading on downward, away from the bend, and solder it. Take the iron away as soon as the solder has flowed.
6. **Sleeve each joint.** Push the sleeve up over the joint as far as it goes, to about 0.5 mm below the bend, and shrink it with hot air or with the barrel of the iron held close. Each sleeve has to cover its joint, the bare end of the wire and the leg below the bend. Between the body and the bend the legs stay bare.

**Test it for a short before its wires ever touch the controller.** Look at the three legs with a magnifier where they are bare, between the body and the sleeves. Then set the multimeter to resistance and touch its two probes together: what it shows now is what a short looks like. Measure between each two of the three wires, at their free ends. On a sound sensor all three pairs read open or very high: most meters show OL, or a single 1 at the left, for open. A reading of a few ohms or less is a short: look for two legs that touch, and if you find none, cut the sleeves off and look for solder that has run from one leg to the next. A short between the 5 V leg and its neighbour would short the 5 V of the PC's USB port as soon as the controller is plugged in.

**Try it now if the controller is built.** The controller of section 9 needs no printed part either. If it is ready on its breadboard, solder the pins to the free ends of the wires first, as ["How the wires run outside"](#how-the-wires-run-outside) says: single pins still pass the wire hole. Then connect the sensor and go through ["Try the hall sensor"](#try-the-hall-sensor-and-find-the-magnets-working-face) there, with the sensor lying on the bench. Then you know that it works before it is glued in. If the controller is not built yet, or if it is the old controller board, whose plug goes on only when the wires are through the wall, carry on: the same test works with the sensor in the base, and a sensor that turns out dead can still be pried out, because only a small drop of glue holds it.

### Put it in the base

Do this while the scan chamber is empty, and after the inserts of section 2: a hot iron in the chamber is no company for thin wires.

![The hall sensor on its post, and how its three wires leave through the back wall](../cad/renders/hall_sensor.png)

*Left: the corner of the scan chamber with the hall post, cut open at the wire hole. Right: the same from outside the back wall and from above.*

The hall post stands low in the scan chamber, near the back wall. The pocket in its top is closed on the side of the end wall and open on the side of the partition. The wire hole is low in the back wall, 8 mm nearer the partition than the sensor.

1. Slip one cable tie loosely round the three wires, close to the sensor. It is fiddly to get a tie round them at the bottom of the chamber later.
2. From inside the scan chamber, push the free ends of the three wires out through the wire hole. Pull the wires through until the sensor is over its post. The loose tie stays inside.
3. Lay the sensor in the pocket with its printed face **up** and its legs toward the partition, hanging down in front of the post. Push the body back until it **stops against the closed end of the pocket**. That stop decides where the sensor sits along the magnet's path, and with it the angle at which the mirror finds home, so make sure the sensor reaches it. The pocket is 0.2 mm wider than the sensor on each side. If the body will not go in, scrape the sides of the pocket. Do not bend the legs to make room.
4. **Check which wire is where.** Look down on the three legs where they leave the sensor's body, and follow each to its wire. The leg nearest the back wall carries the red wire (leg 1, 5 V). The leg nearest the middle of the chamber carries the yellow one. If it is the other way round, the wires are on the wrong legs, or the legs were bent toward the printed face, so that the sensor lies face down: do not connect it. Solder the wires again in the first case, and make a new sensor in the second. In every case, measure the three pairs of wires once more at their free ends now, as in the test above. The legs can be pushed together on the way in.
5. **Check its height before you glue anything.** Lay the back of a knife blade or the edge of a steel rule across the top of the post, over the sensor. It must lie flat on the post on both sides of the pocket, and it must not rock on the sensor. The sensor's face should be level with the post's top or a little below it: the pocket is 0.2 mm deeper than the sensor is thick. The magnet passes 1.0 mm over the post.
6. **Glue it.** Lift the sensor out, put a small drop of CA gel on the floor of the pocket, lay the sensor back, and hold it down and against the closed end until the glue holds, about half a minute. Nothing but the glue keeps the sensor down and against its stop, and the wires can lever it up while the glue is soft: let them lie loose. Keep the glue off the printed face and off the top of the post. Nothing may stand higher than the post, because that is where the magnet passes. Then lay the blade across the post once more: it must still not rock.
7. **Cover the bare legs.** Between the body and the sleeves the three legs are bare for about 2 mm, and they lie under the magnet's path, 0.75 mm below the top of the post. Nothing touches them in normal running. But the magnet is metal, and only glue holds it in the clamp: if it ever came loose over the post, it would fall onto the legs, and two of them carry 5 V and ground. Brush a coat of nail varnish over the bare part of the legs, or spread a second small drop of CA gel over it. Keep it below the top of the post.
8. **Lead the wires out.** Lay the three wires side by side flat on the floor, from the sleeves to the wire hole, without pulling on the sensor and without a loop of slack. Slide the loose tie along them until it lies against the inside of the back wall, and pull it tight there, with its head on top of the wires. Tweezers help to pull the tie tight at the bottom of the chamber. Do not leave a tie near the sensor: the mirror clamp passes over that spot. Put the second tie round the wires outside, right against the wall. The hole is 4.5 mm across and the ties do not pass through it. So a tug on the wires outside stops at the wall and never reaches the sensor, and the wires cannot be pushed in toward the mirror either. Cut the tail of each tie off short.
9. **Let the glue cure with the base open** before a lens or the mirror comes near. The fumes of fresh CA glue can haze glass and mirror coatings. Overnight is safe.

### How the wires run outside

The three wires come out of the back wall 6 mm above the table, just past the end of the mounting ear under the scan chamber. From there, lead them straight away from the back wall, to wherever the controller will stand. Along the foot of the wall a mounting ear and its screw are in the way on either side. The pictures draw the wires along the wall only to keep them in view. Keep them apart from the motor's four wires, which leave from the top of the instrument, and do not tie the two bundles together.

At the controller they go into the breadboard as section 9 says. A stranded wire does not stay in a breadboard hole: solder a header pin or a short piece of solid wire to each free end, and sleeve that joint too. Then measure the three pairs of wires once more, as in the test for a short. Single pins still pass through the wire hole one at a time. A plug for all three does not, so fit one only when the wires are through the wall. Until section 9, leave the three ends apart and connected to nothing.

## 4. Core block

Both lenses, the slit and its clamp go into the block on the bench, before the block goes into the base.

![The core block with the two lenses, the slit and the clamp, each with the way it goes in](../cad/renders/step_core_block.png)

*The four things that go into the block, numbered in the order of the steps below.*

The block has a **front** face (it was on the print bed) and a **rear** face. The rear is the one nearer the small insert hole in the top.

1. **Collimator.** Wrap one turn of PTFE tape round the thread of the 25 mm lens. Screw its threaded end into the rear of the block. Stop when the gap between the block and the lens's shoulder (the step up to its 17 mm head) is **your measured back focus minus 7 mm**: 2 mm for a back focus of 9 mm. The back focus is the one measured in item 1 of [measure_first.md](measure_first.md). That is its rough focus position. It gets its final focus later.
2. **Objective.** Wrap one turn of PTFE tape round the thread of the 12 mm lens. Screw it into the front of the block, gently, until its head stops against the block. Then back it out **three and a half turns**. A dot of marker on the head makes the turns easy to count. That is its rough focus position for a scene 1 m away: its head is then 1.7 mm clear of the block.
3. **Slit.** The foil is delicate: never touch it, and never blow on it with canned air. First turn the block over, slot down, and tap it on the table, so that any crumbs from the two threads fall out. Then hold the disc by its rim. Lower it into the slot with the face **nearer the foil toward the front** of the block (toward the finger recess), and with the slit standing upright. [measure_first.md](measure_first.md), section 4, says how to find that face without touching the foil. The disc settles onto the two ramps.
4. **Clamp.** The clamp is a short bar with a hooked nose at one end. Put it on top of the block with the nose hanging into the slot behind the disc and the screw hole over the insert. Fit an M3 × 8 and tighten it gently, just until the disc no longer turns under a fingertip. The nose pushes the disc down onto the ramps and forward onto its seat.

![The core block cut through the middle](../cad/renders/core_block_section.png)

*The core block cut along the optical axis. The objective is on the left, the slit disc in the middle with its clamp above, the collimator on the right.*

**With the blade stand-in instead of the bought slit.** The printed `blade_slit_disc` has a recess 18.6 × 10.6 mm in one face, an opening for the light in the middle of it, and a notch in its rim.

1. Make two pieces of 9 mm snap-off blade, each 10 mm long **with square ends**. The blade's own snap lines are slanted, and a piece snapped along them does not fit the recess. Grip the blade flat in a vice or in flat-nosed pliers at the line where it is to break, and bend the free end over with a second pair of pliers. It breaks along the jaws. Wear eye protection.
2. Lay both pieces in the recess with their sharp edges facing each other over the middle of the opening and the 0.05 mm leaf of the feeler gauge between them.
3. Glue each piece by its back, the blunt edge, with a small drop of CA glue. Keep the glue away from the sharp edges. Pull the leaf out when the glue has set.
4. The disc goes into the block as the real slit does, with the **blades toward the front** of the block and the **notch up**.

## 5. Core block into the base

![The core block lowered onto the pad, and pushed into its corner](../cad/renders/step_block_in.png)

*Left: the block comes down with both lenses in it, and the head of the objective comes down the slot in the partition. Right: seen from above, the block is pushed into its corner and screwed down. The numbers are those of the steps below.*

1. Optional: drop a 1/4"-20 nut into the hexagonal pocket in the pad, for a tripod.
2. Lower the block onto the pad, slot opening up, objective toward the partition. The head of the objective comes down the slot in the partition. The slot is 0.7 mm wider than the head on each side, and its top is widened to guide the head in. Keep the block against the front wall on the way down: that puts the head in the middle of the slot. The collimator points at the grating wall and clears it by about 3 mm.
3. Push the block **forward against the partition** and **sideways against the front wall**, and hold it there.
4. Drop an M3 × 8 down each of the two deep holes. With the block held in its corner, both screws must start in their inserts by hand. Then tighten them with the long arm of a 2.5 mm hex key, still pushing the block into its corner.
5. Look into the scan chamber. The head of the objective stands about 5 mm out of the partition, with a gap on each side of it. If it touches one side of the slot, the block is not against the front wall.

Those three surfaces, the pad, the front wall and the partition, fix where the block is. The screws only hold it there, and their holes in the block are 3.8 mm wide so that they can. If a screw will not start, do not let the block move out of its corner to help it. Take the block out and open that hole with a 4 mm drill. If the block will not drop onto the pad at all, look for a raised spot on the post beside it, where an insert went in, and pare it flat. If the head of the objective will not go down the slot, scrape the two sides of the slot with a knife. Never force the block.

## 6. Filter and grating

![The filter and the grating cartridge above their two slots in the grating wall](../cad/renders/step_filter_grating.png)

*The yellow filter goes into the narrow slot, the grating cartridge into the wide one. The numbers are those of the steps below.*

1. **Filter.** Drop the yellow filter into the narrow slot of the grating wall, the one nearer the collimator. It rests in the round bottom of the slot. Either face forward. It is loose in the slot on purpose: a flat plate that leans a little in parallel light changes nothing, and the lid's tongue keeps it from lifting out.
2. **Grating film.** Look through the film at a small light. The rainbows appear on two opposite sides of the light. Turn the film until they are to the **left and right**: this is the way up it goes in. Cut a piece about 15 × 15 mm, handling it by the edges. The recess it goes into is 16 mm square and the hole in it is 11.6 mm across.
3. Lay it in the square recess of the cartridge, so that the rainbow direction runs across the cartridge. The two short tick marks above and below the hole show the direction of the grooves, which is up and down. Hold the film with two thin strips of Kapton tape along its edges, clear of the hole.
4. Drop the cartridge into the wide slot, chamfered end down, with the **film facing the camera wall**. It should fall in under its own weight. If it sticks, scrape the ridge off its edges (the first printed layer always spreads a little) until it does.

## 7. Camera

![The camera board on its plate, and the plate on the camera wall](../cad/renders/step_camera.png)

*The board goes onto the plate first, and the plate then onto the camera wall with the lens through the teardrop opening. The numbers are those of the steps below.*

1. **Focus the camera lens at infinity first**, before the camera goes on. This is step A of [first_light.md](first_light.md): it needs the camera running on the PC.
2. **Board onto the plate.** The camera plate has four standoffs and a low rim on one face. The board goes on that face with its lens pointing through the big hole. Mount it so that the long side of the picture (1280 pixels) will be **horizontal** when the plate's notched edge is up. Four M2 × 5 screws.
3. **Plate onto the base.** Hold the plate with its notch up. Guide the lens through the teardrop opening in the camera wall until its head slides into the ring inside the base (the lens rest). Put an M3 × 8 with a washer through each curved slot into the camera wall. Tighten them just enough that the plate stays put but can still be turned by hand. With the notch straight up it is close enough for now.

The ring is 0.5 mm wider than the head of the lens. If the head will not go in, scrape the inside of the ring lightly with a knife. Do not push harder, because the plate would then be bent against the ring.

The slots are wider than the screws on purpose. The ring inside the base decides where the lens sits, and the plate settles to suit.

## 8. First light and alignment

Stop here and go to [first_light.md](first_light.md). The focus and alignment steps need the lid loose, not screwed down, and the scan chamber empty, so that you can reach the lenses and the instrument can look straight out of the port. The hall sensor on its post and its wires on the floor lie below the line of sight and do not matter.

## 9. Controller on a breadboard

The controller of the scan mirror is an ESP32 board and a TMC2209 stepper driver module, with the firmware of the previous build, unchanged. The previous build drew a circuit board to carry the two. This build does without it: the same circuit goes onto a breadboard, as the previous build's manual also describes, and the firmware cannot tell the difference.

**If you do have that controller board, use it.** If the old head is still wired to that board, take its motor and its hall sensor off the board first, as the first point of [section 10](#10-scan-head) says: 12 V off, wait until the green MOTOR PWR LED is dark, USB cable out, and only then the two plugs. The ESP32 and the module sit in its sockets, and the hall sensor's three wires get a 3-pin JST XH plug for J4 with the red wire on pin 1, the black on pin 2 and the yellow on pin 3. Fit that plug only when the wires are through the wire hole of the base: it does not pass the hole. The board prints `HALL: 5V GND OUT` beside J4. The print stands past pin 3, and its three words follow the pins from the far end: red goes on the pin furthest from the print, yellow on the pin nearest the print. The plug goes into J4 one way only. Push it in with the USB cable out, mark the wire that lands on the pin furthest from the print, and pull it out again. Slip a piece of heat-shrink onto each of the sensor's three wires first. Then solder the plug's wire of pin 1 to the red wire, of pin 2 to the black and of pin 3 to the yellow, whatever colours the plug's own wires have, and shrink a sleeve over each joint. Then measure the three pairs of wires once more at the plug, and check red, black and yellow against pins 1, 2 and 3. The motor will plug into J3, but only when section D1 of [first_light.md](first_light.md) or section 12 says so. Put the ESP32 or the module into the sockets, or take one out, only with the USB cable out and the 12 V off: the ESP32's USB end at the board's print `USB`, the module's EN pin at the print `EN`. A module that is in the wrong way round is destroyed when the power comes on. Both prints lie under the parts once they are in. Seated right, the ESP32's USB socket points to the edge of the board with the green MOTOR PWR LED, and the module's pin printed EN is at that same end: check both before the USB cable goes into a board that has never been powered. If the module's names cannot be read while it sits in its socket, lift it out to look. If the board's ESP32 has never been flashed, flash it then, with the 12 V off and nothing in J3. It can stay in its sockets for that. Step 2 of section D1 in [first_light.md](first_light.md) has the command. Pull the USB cable again afterwards. Then leave out the rest of "Build it" and go on to ["Try the hall sensor"](#try-the-hall-sensor-and-find-the-magnets-working-face). With a breadboard, read on.

**How it is powered.** The ESP32 and the driver's logic run from the USB cable alone. The 12 V supply powers only the motor. With the USB cable out, the motor cannot move even with the 12 V on.

![The driver module seen from its potentiometer side with each pin's connection, the two UART wires on one pin, and the hall sensor's three wires](img/wiring.png)

*Every connection of the controller. The module is drawn from its potentiometer side, with the potentiometer at the top. The dashed ring marks where the module may carry one more pin: step 2 below says what to do with it.*

### Build it

Wire with the USB cable out and the 12 V supply off. **The motor is not connected in this section at all.** If an old head is still wired to this breadboard, take its motor and its hall sensor off first, as the first point of [section 10](#10-scan-head) says.

**How a breadboard is joined inside.** The five holes of each short row are connected to each other. The rows left and right of the middle groove are not connected. All the holes of a long rail along the edge are connected. So a pin and a wire are joined when they share a short row.

1. **Flash the ESP32 first**, before anything else is connected to it, so that no old program can drive the motor. Step 2 of section D1 in [first_light.md](first_light.md) has the command. Then pull the USB cable.
2. **Look at the underside of the driver module first.** The previous build's board files draw one more pin on it, DIAG, in the top row between EN and VS, two holes from EN: the dashed ring in the picture above. If your module has that pin, or any other pin between its two rows, bend it outward with pliers, past the top edge of the module, until it reaches no hole and touches nothing. In a hole of the EN pin's row, DIAG would be joined to EN and hold it down, so that the motor is not held off while the ESP32 starts. A pin in a hole of the VS pin's row would get the 12 V. **Then put the ESP32 and the driver module on the breadboard.** If the ESP32 board is so wide that it covers every hole on one side, set it across two breadboards. Look at the module from its potentiometer side with the potentiometer at the top. Its left row reads, from the top: EN, MS1, MS2, RX, TX, CLK, STEP, DIR. Its right row reads: VS, GND, A2, A1, B1, B2, VIO, GND. An older module (V1.2) reads PDN, PDN in place of RX, TX, VM in place of VS and VDD in place of VIO: the connections are the same, pin for pin. If the names on your module stand otherwise, go by the names and not by the picture.
3. **Make the connections of the table**, one row at a time. Use one long rail of the breadboard for ground and another for the ESP32's 3.3 V. Nothing else goes on a long rail: not the 5 V, and above all not the 12 V. On a long breadboard a rail is often broken in the middle: keep to one half of it, or bridge the gap with a wire.

   | From | To | Notes |
   |---|---|---|
   | ESP32 GND | The ground rail | One common ground for everything |
   | ESP32 3.3 V | The 3.3 V rail | |
   | Ground rail | Both GND pins of the module, and MS1, MS2 and CLK | |
   | 3.3 V rail | VIO | The driver's logic supply |
   | ESP32 GPIO 26 | STEP | |
   | ESP32 GPIO 25 | DIR | |
   | ESP32 GPIO 27 | EN | And a 10 kΩ resistor from EN to the 3.3 V rail, so that the motor stays off while the ESP32 starts |
   | ESP32 GPIO 16 | RX, the 4th pin of the left row | Straight to the pin |
   | ESP32 GPIO 17 | RX, the same pin | Through the 1 kΩ resistor. The ESP32 and the driver take turns on the one wire, and the resistor keeps them from fighting |
   | Nothing | TX | Leave it unconnected |
   | 12 V supply, + | VS | Straight to the row of the VS pin, never along a long rail |
   | 12 V supply, − | The GND pin beside VS | |
   | 100 µF capacitor | Across VS and the GND pin beside it, right at the module | Its striped lead is the minus: that one goes to GND |
   | Hall sensor, red wire | The ESP32's 5 V pin (printed 5V or VIN) | The sensor needs 4.5 V or more |
   | Hall sensor, black wire | The ground rail | |
   | Hall sensor, yellow wire | ESP32 GPIO 33 | And the second 10 kΩ resistor from GPIO 33 to the 3.3 V rail. **Never to 5 V**: GPIO 33 takes 3.3 V at most. The sensor's output only ever pulls the wire down to ground, so the 3.3 V of the resistor is all the ESP32 sees |

   Optional: the old controller board also had 1 kΩ between the yellow wire and GPIO 33, to protect the pin if the sensor is ever wired wrong. With a second 1 kΩ resistor you can do the same: the yellow wire and the 10 kΩ on one side of it, GPIO 33 on the other.

4. **Check it before any power.** Go down the table once more with the picture beside you, and tick each row. Then look at three things again: the striped lead of the capacitor is on GND, the 12 V supply's + goes to VS and to nothing else, and no bare lead of a resistor touches its neighbour. The breadboard has no fuse and no protection against a supply connected the wrong way round, so check the polarity of the 12 V twice before it is ever switched on.

### Try the hall sensor and find the magnet's working face

The sensor answers to one pole of a magnet only. So one face of the magnet is its working face, and that face has to point at the sensor. This test finds it, and it shows that the sensor and its three wires work. It needs the USB cable only: the 12 V stays off and the motor stays unconnected.

1. The sensor's three wires have passed the test for a short in section 3, and they are on the breadboard as the table says. On the old controller board, push their plug into J4 now instead, with the USB cable out. If the sensor's legs are still bare, lay a strip of Kapton tape over them now. The magnet and the hex key of step 3 are metal and must not touch the legs: two of them carry 5 V and ground.
2. Plug the USB cable in. Open PlatformIO's monitor with `pio device monitor -e esp32dev` in the old repository's `firmware` folder. Type `STATUS` and press Enter: the answer contains `hall=0`.
3. Hold each face of the magnet in turn close over the sensor's printed face, within a millimetre or two. For one face only, an `EV HALL on=1` line appears, and while that face is over the sensor `STATUS` answers with `hall=1`. Mark that face with a dot of paint or marker. If the magnet is loose, it is easiest to handle stuck to the end of a steel hex key.
4. If the magnet is already glued into the mirror clamp, the clamp has to be free in your hand for this. If it is still on the motor of an old head, take the head's lid off first, if it is not off already, as the first three points of [section 10](#10-scan-head) say, and then take the clamp off the motor's shaft, as step 1 of section 10 says. On the old lid the magnet cannot reach a sensor that is in the base: the lid is 126 mm long and the scan chamber is 34 mm by 41 mm. Hold the clamp by its hub, the part that grips the shaft, never by the mirror. With the sensor on the bench, bring the magnet's free face within a millimetre or two of the sensor's printed face. With the sensor in the base, a finger does not fit beside the hub: grip the hub lightly from above in the flat-nosed pliers, by its two side faces, behind the mirror's pad. The hub is slit, and the jaws close the slit. Turn the clamp so that the mirror faces the scan window, with the glass parallel to the front wall, and lower it that way until the magnet is over the hall post. The edge of the glass is then 3 mm from the end wall and 5 mm from the objective, and a twist of 10 degrees toward the end wall leaves 1 mm. The foot may stand on the post: the magnet lies 0.2 mm inside the foot and the sensor 0.2 mm inside the post. The sensor should now give `hall=1`.

   If it does not, move the foot a millimetre or two each way over the sensor, but only 1 mm toward the end wall, and watch the monitor for an `EV HALL on=1` line: the magnet is hidden under the foot, and it switches the sensor only within about 2 mm to the side of it. If no line comes, go through the checks below this list before you blame the magnet, and try both faces of a second magnet if you have one: when one of them gives `hall=1`, the sensor works. With no second magnet you cannot tell a dead sensor from a magnet that is in the wrong way up, so find one before you take either out. If the old head ever homed or showed `hall=1`, its magnet is the right way round. Then leave the magnet alone: it was not over the sensor, or the fault is in the new sensor or its wires. If the old head never did, and the sensor works, and the magnet in the clamp still does not switch it, that magnet is in the wrong way up: take it out and glue it back the other way round. The pocket is closed behind the magnet, so it cannot be pushed out, and the magnet lies 0.2 mm below the face of the foot, so a knife finds no edge there. Cut through the thin wall at the very end of the foot with the point of a knife and lever the magnet out from that side. If the foot of the clamp breaks, [cad/stl/reused/mirror_clamp.stl](../cad/stl/reused/mirror_clamp.stl) prints a new clamp, with the settings in [cad/PRINT_LIST.md](../cad/PRINT_LIST.md). The mirror stays glued to the old one: cut a second piece from the mirror sheet for the new clamp, and glue it and the magnet as section 10 says.

5. Leave the monitor with Ctrl+C and pull the USB cable. If you taped the legs, take the tape off again before the sensor goes into its pocket. Step 7 of section 3 covers them for good. A clamp with its mirror that is off the motor now waits for section 10 on its back, lying on the hub and the foot with the mirror up. If anything was glued to it today, leave it in the open overnight first: the fumes of fresh CA glue can haze the mirror. Then stand a box or a cup over it.

If neither face gives `hall=1`: check the three wires against the table (on the old controller board, against pins 1, 2 and 3 of J4), then the 10 kΩ resistor from GPIO 33 to 3.3 V, then that the red wire reads about 4.7 V against the ground rail. Measure at a jumper wire pushed into the red wire's row, not at the ESP32's pin, and keep its free end clear of everything else. On the old controller board there is no breadboard row. Measure there at the ESP32's 5V pin, the end pin of its row of pins, against pin 3 of J5. Its one neighbour is the pin printed CMD: keep the probe off that one. The 5 V pin is the USB supply behind a diode, so it does not reach 5 V. Under 4.5 V the sensor may not work: try another USB port or a shorter cable. A sensor that still answers to neither face of a loose magnet is dead. Take the next one from the pack.

### Find the motor's two coils

Do not connect the motor yet. Find out which of its four leads belong together, with the multimeter set to resistance: two leads of one coil read about 24 Ω, and leads of different coils read open. Mark the two pairs. One pair will go to A2 and A1, the other to B1 and B2. Which lead of a pair goes to which of its two pins only decides the direction the motor turns, and a setting in the firmware undoes that.

If the motor's leads are bare stranded wire, solder a header pin to each, as for the hall sensor. They have to sit firmly: a motor lead that slips out of the breadboard while the 12 V is on does the same harm as unplugging the motor, and that can kill the driver.

### Before the motor is ever connected

**The driver module leaves the factory set for over four times the current this motor takes.** Section D1 of [first_light.md](first_light.md) turns it down, checks that the motor stays off while the board starts, and only then connects the motor, as its step 5. Go through D1 now, with the motor loose on the bench, or after section 12 with the motor on the instrument. On the bench is the better place to find a wiring fault. Either way, the motor is connected only as D1 or section 12 says. If you go through D1 on the bench, take the motor off the controller again when it is done, before section 10: 12 V off, wait ten seconds (on the old controller board, until the green MOTOR PWR LED is dark), USB cable out, then the motor's leads.

## 10. Scan head

![The motor, its plate and the mirror clamp, and the finished head going into the scan chamber](../cad/renders/step_scan_head.png)

*Left: the motor goes onto the plate from above and the mirror clamp onto the shaft from below. Right: the head is lowered into the scan chamber and screwed down, and the port plug goes in last. The numbers are those of the steps below.*

Once the objective is focused (step C4 of [first_light.md](first_light.md)):

**If the old scan head was built**, its motor and mirror have to come out of it first. If you opened the head before step 1 to get the lenses, the three points below are already done.

- **Take the motor off the controller before you touch it.** If the old head is still wired to its controller, switch the 12 V supply off, wait ten seconds (on the old controller board, wait until the green MOTOR PWR LED is dark), and pull the controller's USB cable. Then unplug the motor's cable from the controller, and the old hall sensor's as well.
- **If the old head is still on the arm, it comes off the arm for this, and the work is done on the bench.** The previous build's manual works at the arm's wrist with the arm supported and its servo power switched off (["Mount the head on the arm"](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/docs/manual/README.md#mount-the-head-on-the-arm), which also says which cables run along the arm), and it plugs the two camera ribbons in with the Jetson Nano powered off. So support the arm first and then switch its servo power off: without power the arm drops. Power the Jetson Nano off as well. Then unplug the two camera ribbons and cut the ties that hold the motor's and the hall sensor's cables to the arm. The head then comes off lid first, as the next point says.
- **If the lenses are still in the head, have the lid on top before you loosen a screw.** Only the lid keeps the three plates with the lenses, the filter and the grating film in their slots. On the arm, turn the wrist by hand until the lid is on top, or as near to it as the wrist goes. The lid is also what keeps the housing on the arm's wrist, and with the lid on top the housing leaves the rail downward. Two M3 × 8 through the lid's ears hold the lid, and two long M3 screws as well if the head is still on the arm. Their heads are in the face of the housing opposite the lid, and they end in a washer and a nut on the lid, beside the motor. Take the long ones out first: that takes both hands, and the ear screws still hold everything. **Then, on the arm, hold the housing from below while the ear screws and the lid come away.** Take the lid off the old head, with the motor and the mirror on it, and put it down where nothing touches the mirror. Then, on the arm, slide the housing off its rail. Keep the open side of the housing up after that.

Then start at step 1 below.

**If the old scan head was never put together**, two things come first:

- **Find the magnet's working face**, in section 9. It has to be known before the magnet is glued.
- **Glue the magnet and the mirror to the clamp**, as steps 2 and 3 of ["Stepper, magnet and mirror"](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/docs/manual/README.md#stepper-magnet-and-mirror) in the previous build's manual say: the magnet into the clamp with its working face out, and the mirror onto the clamp's pad. If the mirror is still part of its sheet, cut a piece of 20 × 20 mm first, as step 2 of ["Prepare the bought parts"](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/docs/manual/README.md#prepare-the-bought-parts) there says. Leave the clamp off the shaft: it does not pass through the motor plate. Let the glue cure in the open, away from the lenses, before the mirror goes into the instrument. Overnight is safe.

Then start at step 2 below. Its four M2 × 5 screws reach 3.2 mm into the motor. If one stops before its head is down in its pocket, the motor's threads are shallower than that: file 1 mm off all four, as step 1 of the old manual says. Step 3 needs an M3 nut and one more M3 × 8 screw than the [fastener table](bom.md#fasteners) counts, for the clamp's pinch screw.

1. The motor has to come off the old lid, and the mirror clamp has to come off its shaft to do that. Before sliding the clamp off, mark the shaft at the top of the clamp with a pen if you can get at it: only half a millimetre of shaft shows there. Then loosen the clamp's pinch screw, the M3 × 8 of step 3, and slide the clamp off by its hub.
2. Put the motor on the **motor plate**: the motor on the smooth top side, its shaft down through the big hole, its screws coming up from below with their heads in the pockets. Use the same four M2 × 5 screws as before. Point the motor's cable toward the plate's notched edge.
3. Slide the clamp back onto the shaft and tighten its pinch screw, an M3 × 8 that goes into an M3 nut in the clamp's nut trap. The top of the clamp has to end up about 0.5 mm below the plate. Two strips of card that your calipers read as 0.5 mm, each about 4 mm wide and 30 mm long, set that more surely than the pen mark. Turn the plate over so that the shaft points up, with the motor in your hand or hanging between two books. Lay one strip across the big hole on each side of the shaft, let the clamp rest on the strips while you tighten the screw, and pull the strips out. Which way the mirror faces does not matter: homing finds it.
4. Turn the shaft by hand through a full turn to check nothing rubs.
5. Lower the whole head straight down into the scan chamber, notched edge toward the back wall. Check the notch first: the plate also drops in the other way round, and two of its three screws still fit, but the mirror then strikes the objective. The right way round, the mirror passes the front of the objective with about 2.5 mm to spare, whichever way it is turned. The plate rests on the three posts.
6. Fix it with three M3 × 8.
7. Check that the mirror turns freely where it now is. With the motor unconnected, reach through the scan window and turn the mirror a full turn by its edges, never by its coated face. It must clear the hall sensor, the sensor's legs and wires and the objective all the way round. The magnet passes 1.0 mm over the hall post and the clamp's top 0.5 mm under the motor plate, so nothing may sag or stand up there.
8. Push the **port plug** into the port. Its spigot is 0.6 mm smaller than the hole, so it goes in easily. A turn of tape round the spigot holds it if it falls out. If it is tight, sand the spigot.

![The scan chamber from above with the motor removed](../cad/renders/scan_chamber_top.png)

*Looking down into the instrument with the lid, the motor and the motor plate removed, and everything higher than 12 mm above the optical axis cut away. That is why the slit clamp is missing from the top of the core block. The mirror (light blue) sits at 45° in front of the objective, on its red clamp. The scan window is in the wall at the top of the picture. The black part half hidden under the clamp is the hall sensor of section 3, and its three wires leave through the back wall at the bottom.*

## 11. Lid

![The lid going on, and the lid turned over](../cad/renders/step_lid.png)

*Left: the lid goes straight down. Right: the underside of the lid, with the five things that reach down from it.*

Lower the lid straight down. Its lip goes inside the walls, its tongue drops into the filter slot, and a small pad sits over the cartridge. A thin wall across the lid, the curtain, comes down just in front of the grating wall, so that no light gets over that wall. The lid's key drops into the slot in the partition, above the objective, and closes that slot to light.

The key goes down blind, into the gap between the edge of the motor plate and the front of the core block. That gap is 3.3 mm wide and the key is 2.2 mm thick. If the lid stops 6 to 9 mm up, the end of the key is standing on the plate or on the block: move the lid a little along its length until the key drops in.

If the lid does not go down flat, do not force it and do not pull it down with the screws. The key has 0.4 mm of room on each side in the slot. Look for a ridge on the edges of the slot or of the key, and scrape it off.

When the lid lies flat on the rim all round, fix it with three M3 × 8.

The scan chamber needs no separate cover: the motor plate closes it.

![The finished instrument cut along the optical axis](../cad/renders/section_side.png)

*The finished instrument cut along the optical axis and seen from the back wall. From the left: the port plug, the mirror under its motor, the objective with the lid's key in the slot above it, the core block with the slit and its clamp, the collimator, the filter and the grating cartridge in their slots under the lid's tongue and pad, and the camera lens with the camera behind it.*

## 12. Mounting and connecting

- Screw the base to the table through its two ears, or put it on a tripod. Point the scan window at the scene, about 1 m away.
- Stand the controller beside the instrument, near enough that neither the motor's leads nor the hall sensor's wires are pulled tight.
- **If the controller has never driven this motor, or you are not sure, do not connect the motor yet.** Go through section D1 of [first_light.md](first_light.md) first. It turns the motor current down before the motor is connected for the first time, and it connects the motor as one of its steps.
- Otherwise, with the controller's USB cable out and the 12 V supply off for at least ten seconds (on the old controller board, until the green MOTOR PWR LED is dark), connect the motor's two coils and the hall sensor's three wires as in section 9 (on the controller board, the motor goes to J3 and the hall sensor to J4). Then switch the 12 V on, and plug the controller's USB cable and the camera's into the PC. Never connect or disconnect the motor while the 12 V is on.

![The finished instrument](../cad/renders/assembly.png)

*The finished instrument from the scan window side.*

Then carry on with the scanning part of [first_light.md](first_light.md).

## Taking it apart again

Every joint is a screw in a brass insert, so it comes apart as often as you like. The core block returns to exactly the same place each time, because it is pushed against the same three faces.

First switch the 12 V off, wait ten seconds (on the old controller board, until the green MOTOR PWR LED is dark), and pull the controller's USB cable. Then take the motor's leads and the hall sensor's wires off the controller.

The lid comes off first, then the scan head, and only then the core block. The block lifts straight up with both lenses in it, the objective going up the slot, but not past the motor plate: that reaches over the head of the lens. Neither lens has to be unscrewed, so their focus is kept. The slit can come out and go back without touching either lens.

The hall sensor stays in the base. To change it, cut the two ties, pry the sensor out of its pocket and pull its wires in through the hole. Single pins on the wires pass the hole one at a time. A plug has to come off first.
