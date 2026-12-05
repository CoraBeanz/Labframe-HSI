# Assembly

From printed parts to an instrument ready for first light. Allow an evening.

> **This page is being rewritten (5 December 2026).** The base now has a slot in the partition instead of a round hole, so that the core block goes in with both lenses fitted, and the hall sensor needs no circuit board. Sections 3 to 6, 10 and 11 below still describe the earlier design. The files in [`cad/stl/`](../cad/stl/) are the current ones.

![Exploded view with every part named](../cad/renders/exploded.png)

## Names used on this page

| Name | What it is |
|---|---|
| Front wall | The long straight wall of the base with the rectangular **scan window** in it |
| Back wall | The opposite wall, with the two mounting ears at its foot |
| Scan chamber | The compartment at the window end. The mirror lives here |
| Partition | The wall between the scan chamber and the rest, with a round hole in it |
| Pad | The raised platform just behind the partition, with two insert holes and a hexagonal pocket |
| Grating wall | The thick cross wall with two slots in its top |
| Camera wall | The angled end wall with the large teardrop-shaped opening |
| End wall | The short wall of the scan chamber opposite the partition |
| Port | The round hole in the end wall. A plug closes it at the end |
| Hall shelf | A small shelf low in the scan chamber, on two ribs. The hall sensor goes on it (section 3) |

![Cut top view with the parts and walls named](../cad/renders/section_top.png)

*The instrument cut at the height of the optical axis and seen from above, with the names used on this page. The coloured lines are light of three wavelengths on its way from the scene to the sensor.*

## 1. Print

Follow [cad/PRINT_LIST.md](../cad/PRINT_LIST.md). Black PETG or PLA, matte if you have it. Print the motor plate in PETG if you can: the motor runs warm, 1 to 2 W, and the previous build's notes expect PLA next to it to soften over time.

1. **Print the fit coupon first.** It has three lens threads marked with one, two and three notches (0.2, 0.3 and 0.4 mm of clearance). Wrap one turn of PTFE tape round the thread of the 12 mm lens and of the 25 mm lens, as they will have in the block, and screw both into each thread. Either face of the coupon will do: all three threads have the same lead-in at both ends as the block has. Pick the thread both lenses turn in smoothly by hand with the least wobble:

   | Best thread | Print this core block |
   |---|---|
   | One notch | `core_block_tight.stl` |
   | Two notches | `core_block.stl` |
   | Three notches | `core_block_loose.stl` |

   If you are between two, take the looser one. A second turn of tape takes up the play.
2. The coupon also has an M3 and an M2 insert hole and an M3 clearance hole. Press an insert into each to practise and to check the fit.
3. Print the rest. The core block uses 0.1 mm layers, like the coupon (and the optional blade slit disc). Everything else uses 0.2 mm. Nothing needs supports. Make sure they are switched off for the core block in particular: supports inside its slit slot would stand on the face the slit seats on.

After printing, check the core block:

- Both threads are clean. Run a lens in and out of each once.
- The slit slot is free of strings. The slot's wall on the **objective side** (the side with the finger recess in the top) is the face the slit seats on: it must be clean and flat. Pick off any blobs.
- The two small 45° ramps at the bottom of the slot, on the other wall, are whole.
- That other wall was a bridge when it printed, so a strand or two may hang from it. The nose of the slit clamp comes down just in front of it, in the middle of the slot, with 0.6 mm to spare. Cut off anything that hangs further into the slot than that.

## 2. Heat-set inserts

Eleven M3 and four M2. Set each one flush or slightly below the surface, never proud. Press a flat piece of metal on it while it cools.

Start with the two in the pad. They are the awkward ones: they sit 41 mm down inside the base, one 4.5 mm from the front wall and the other 5.1 mm from the partition, and those are the two walls the core block is pushed against later. Use a long, thin tip, lean the iron away from both walls, and afterwards look at the two wall faces. If the iron has touched one, pare the raised spot flat with a knife before the block goes in.

| Part | Where | Qty |
|---|---|---|
| Base | The two round holes in the **pad** (not the hexagonal pocket). These two must end up 0.2 to 0.5 mm below the surface, because the core block sits on it | 2 × M3 |
| Base | The top of the three short posts in the corners of the **scan chamber**. They stop about 10 mm below the rim | 3 × M3 |
| Base | The top of the three posts that reach the rim: one in the corner behind the partition at the back wall, one on the front wall just past the grating wall, one in the back corner of the camera wall | 3 × M3 |
| Base | The two holes in the outside face of the **camera wall**, left and right of the teardrop opening | 2 × M3 |
| Core block | The one small hole in the top face. The two larger holes are for screw heads | 1 × M3 |
| Camera plate | The four standoffs | 4 × M2 |

## 3. Hall sensor

Do this first, while the scan chamber is empty.

![Where the hall sensor goes: the scan chamber from above, and a cut through the sensor](../cad/renders/hall_shelf.png)

*Left: the scan chamber from above, with nothing in it yet but the hall sensor. Right: a cut through the middle of the sensor, seen from the back wall. The pale copy of the sensor and board shows where the piece is lowered to before it slides onto the shelf. The magnet comes later, with the scan head: it is drawn to show the gap.*

**Take the sensor off the controller before you touch it.** If the old head is still wired to its controller, switch the 12 V supply off, wait until the green MOTOR PWR LED on the controller board is dark (a breadboard has no such LED: give it ten seconds), and pull the controller's USB cable. Then unplug the hall sensor's cable from the controller, and the motor's as well (on the controller board the hall sensor is on J4 and the motor on J3). The sensor's cable carries 5 V from the USB cable, so nothing here is cut, pried or soldered while it is plugged in.

The sensor and its little breakout board come from the previous build. There the sensor body sits in a pocket on the inside of the housing wall and the board lies on the outside, with the sensor's three leads soldered to the board through a slot in the wall. The slot is closed all round, so the two do not come away together as they are.

**If the old head is still on the arm, it comes off the arm for this, and the work is done on the bench.** The previous build's manual works at the arm's wrist with the arm supported and its servo power switched off (["Mount the head on the arm"](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/docs/manual/README.md#mount-the-head-on-the-arm), which also says which cables run along the arm), and it plugs the two camera ribbons in with the Jetson Nano powered off. So support the arm first and then switch its servo power off: without power the arm drops. Power the Jetson Nano off as well. Then unplug the two camera ribbons and cut the ties that hold the motor's and the hall sensor's cables to the arm. The head then comes off lid first, as the next paragraph says.

Take the lid off the old head, with the motor and the mirror on it, and put it down where nothing touches the mirror. Two M3 × 8 through the lid's ears hold it, and two long M3 screws as well if the head is still on the arm: those end in a washer and a nut on the lid, beside the motor. **On the arm, hold the housing while the lid comes away, and then slide it off its rail.** The lid is what keeps the housing on the arm's wrist. Undo the board's M2 screw. If the board is also held by a dot of glue, slide a knife under it. Then free the two in one of two ways:

- **Unsolder.** This is the surer way, and it keeps the old housing whole. Take two close photos first, one of the board from outside and one of the sensor from inside the housing, so that you can put the two back together the same way round. Heat the three sensor joints on the board and ease the board off the leads. The joints are only 1.27 mm apart, so a blob of fresh solder across all three lets one iron tip melt them together. Keep the solder and the iron off the small capacitor that sits on the same face of the board, about a millimetre from the joints. **That blob joins the sensor's 5 V lead to its ground lead, so it must not stay.** With the board off, take the solder away again with desoldering braid or a solder sucker, from the board and from the leads, until the three holes are open, no solder reaches from one pad or lead to the next, and no bead is left on a lead: the slot in the wall that the leads go back through is a slit 1.1 mm wide. Then push the sensor out of its pocket toward the inside. Solder the two back together on the bench the same way round as before: the leads bent as they are, the printed face of the sensor pointing away from the board, and the same lead in the hole with the square pad. That is the 5 V lead: the left one when you look at the sensor's printed face with the leads leaving the body downward. While you solder, hold a spacer between the back of the sensor and the board and press the sensor down onto it. The spacer is a strip of card or plastic that your calipers read as 0.8 to 0.9 mm thick. Solder one lead at a time, with a fine tip and little solder.
- **Or cut the old wall**, if the old housing is not needed again and you would rather not solder. It is slow work. The sensor sits about 10 mm in from the nearest edge of the housing: saw out the patch of wall that carries it. Then all of the wall on the **lead side** of the sensor has to go, the side its three leads leave from: across the full width of the pocket, about 5 mm, and right up to the end of the sensor's body. The end of the pocket holds the body on either side of the leads, so a cut no wider than the leads does not free it. That part of the wall lies under the board, so it can only be reached from the inside face. Pare it away there in thin cuts with a sharp knife until the board shows, and keep the blade clear of the leads. A strip of wall is then still caught between the back of the sensor and the board. It slides out toward the sensor's tip.

**If the sensor was never fitted to the old housing**, there is nothing to free. Bend its three leads 90° toward its back (away from the printed face) about 0.5 mm below the body, and solder the board on over the same spacer. Which lead goes to which pad, and how the cable is soldered on flat without a pin header, is in the section ["Hall sensor"](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/docs/manual/README.md#hall-sensor) of the previous build's manual. Then cut the leads off close to their joints with side cutters, as that section says: uncut, they are longer than the 7.2 mm of room under the board.

Either way, the gap between the back of the sensor and the board has to end up **between 0.8 and 1.0 mm**. The floor of the new pocket is 0.6 mm thick and slides into that gap. With a gap over 1.0 mm the sensor's face would stand above the top of the shelf, nearer the magnet than it should be. A piece cut out of the old housing has 0.8 to 0.9 mm: the old wall is 0.8 mm thick there.

**Test the sensor's three lines for a short before its cable is plugged into the controller again, for any purpose.** That holds whichever way you freed the sensor, and for one that was never fitted as well. The three pads are 0.2 mm apart, and a knife can push one bare lead against the next as easily as solder can bridge two pads. Look at the three joints with a magnifier, on both sides of the board. Then set the multimeter to resistance and touch its two probes together: what it shows now is what a short looks like. Measure between each two of the three joints, or between each two of the board's three cable pads, which are the same three lines. On a sound board all three pairs read open or very high: most meters show OL, or a single 1 at the left, for open. A reading of a few ohms or less is a short: look for a solder bridge or a bent lead, take the solder off and do that joint again. If the 5 V and ground lines still read as a short with three clean joints, look at the small capacitor beside them: solder across its two ends is the same short. A short between the 5 V lead and its neighbour would short the 5 V of the PC's USB port as soon as the controller is plugged in.

Low in the scan chamber is a small shelf on two ribs. It has a pocket in its top surface that is open on the side toward the partition, and the mouth of the pocket is widened to guide the sensor in.

1. Grip the board by its free end with tweezers or long-nose pliers. Hold the piece level, with the sensor on top, its printed face up, the board underneath, and the sensor's tip pointing away from the partition. Lower it into the chamber between the edge of the shelf and the post in the corner of the partition and the back wall. The board is 12.4 mm long and there are 13.1 mm between the two, so it goes down flat with a little to spare, and it binds if it is held askew. Stop when the board is just lower than the underside of the shelf.
2. Slide the piece about 3 mm away from the partition. The sensor body goes into the pocket on top of the shelf. The board goes underneath the shelf, between the ribs. The shelf takes the place of the wall the sensor sat in before. Only the first 3 mm of the board end up under the shelf. The rest, with the cable, stays in front of it, toward the partition.
3. Push it in until the sensor body **stops against the closed end of the pocket**. That stop decides where the sensor sits along the magnet's path, and with it the angle at which the mirror finds home, so make sure the sensor reaches it. The pocket is 0.2 mm wider than the sensor on each side, and under the sensor there is 0.2 to 0.3 mm of play for the sag that the underside of a printed shelf always has. If the piece will not go on, do not bend the leads to make room: scrape the underside of the shelf where the board goes, or the sides of the pocket.
4. Push the board up against the underside of the shelf and **look across the top of the shelf before you glue anything**. The sensor's face should be level with the shelf's top or a little below it. The magnet passes 1.0 mm over the shelf. The printer rounds the height of the shelf to a whole layer, so its top can come out 0.1 mm high or low, and a face that looks a hair proud can still be right. If you are in doubt, the gap between the sensor and the board decides: slide the piece off again and try the 0.8 to 0.9 mm spacer in the gap. If the gap is clearly wider than the spacer, over 1.0 mm, solder the sensor closer to the board.
5. Fix the board with a small drop of CA glue or hot glue in the corner between the edge of the shelf and the board, on either side of the sensor. That is the only part of the joint you can reach from above.
6. Run the cable along the floor to the back wall and up the wall. It has to go up the wall between 4 and 10 mm nearer the partition than the edge of the shelf, because that is where the notch in the motor plate comes down later. Tape it flat to the wall with Kapton tape, so it can never lean into the path of the mirror.

## 4. Core block

![The core block cut through the middle](../cad/renders/core_block_section.png)

*The core block cut along the optical axis. The objective is on the left, the slit disc in the middle with its clamp above, the collimator on the right.*

The block has a **front** face (it was on the print bed) and a **rear** face. The rear is the one nearer the small insert hole in the top.

1. **Collimator.** Wrap one turn of PTFE tape round the thread of the 25 mm lens. Screw its threaded end into the rear of the block. Stop when the gap between the block and the lens's shoulder (the step up to its 17 mm head) is **your measured back focus minus 7 mm**: 2 mm for a back focus of 9 mm. That is its rough focus position. It gets its final focus later.
2. **Slit.** Hold the disc by its rim. Lower it into the slot with the face **nearer the foil toward the front** of the block (toward the finger recess), and with the slit standing upright. It settles onto the two ramps.
3. **Clamp.** The clamp is a short bar with a hooked nose at one end. Put it on top of the block with the nose hanging into the slot behind the disc and the screw hole over the insert. Fit an M3 × 8 and tighten it gently, just until the disc no longer turns under a fingertip. The nose pushes the disc down onto the ramps and forward onto its seat.

The slit foil is delicate. Never touch it or blow on it with canned air.

**With the blade stand-in instead of the bought slit.** The printed `blade_slit_disc` has a recess 18.6 × 10.6 mm in one face, an opening for the light in the middle of it, and a notch in its rim.

1. Make two pieces of 9 mm snap-off blade, each 10 mm long **with square ends**. The blade's own snap lines are slanted, and a piece snapped along them does not fit the recess. Grip the blade flat in a vice or in flat-nosed pliers at the line where it is to break, and bend the free end over with a second pair of pliers. It breaks along the jaws. Wear eye protection.
2. Lay both pieces in the recess with their sharp edges facing each other over the middle of the opening and the 0.05 mm leaf of the feeler gauge between them.
3. Glue each piece by its back, the blunt edge, with a small drop of CA glue. Keep the glue away from the sharp edges. Pull the leaf out when the glue has set.
4. The disc goes into the block as the real slit does, with the **blades toward the front** of the block and the **notch up**.

## 5. Core block into the base

1. Optional: drop a 1/4"-20 nut into the hexagonal pocket in the pad, for a tripod.
2. Lower the block onto the pad, slot opening up, objective thread toward the partition. The collimator points at the grating wall and clears it by about 3 mm.
3. Push the block **forward against the partition** and **sideways against the front wall**, and hold it there.
4. Drop an M3 × 8 down each of the two deep holes. With the block held in its corner, both screws must start in their inserts by hand. Then tighten them with the long arm of a 2.5 mm hex key, still pushing the block into its corner.

Those three surfaces, the pad, the front wall and the partition, fix where the block is. The screws only hold it there, and their holes in the block are 3.8 mm wide so that they can. If a screw will not start, do not let the block move out of its corner to help it. Take the block out and open that hole with a 4 mm drill. If the block will not drop onto the pad at all, look for a raised spot on the post beside it, where an insert went in, and pare it flat. Never force the block.

## 6. Objective

1. Wrap one turn of PTFE tape round the thread of the 12 mm lens.
2. Reach into the scan chamber and pass the lens, thread first, through the round hole in the partition. Screw it into the block.
3. Screw it in gently until its head stops against the block, then back it out **three and a half turns**. That is its rough focus position for a scene 1 m away: its head is then 1.7 mm clear of the block, and its front face stands about 5.2 mm out from the partition into the scan chamber. If you would rather measure, lay a straight edge across the port on the outside of the end wall: from there it is 37.2 mm to the partition and about 32 mm to the front of the lens.

## 7. Filter and grating

1. **Filter.** Drop the yellow filter into the narrow slot of the grating wall, the one nearer the collimator. It rests in the round bottom of the slot. Either face forward. It is loose in the slot on purpose: a flat plate that leans a little in parallel light changes nothing, and the lid's tongue keeps it from lifting out.
2. **Grating film.** Look through the film at a small light. The rainbows appear on two opposite sides of the light. Turn the film until they are to the **left and right**: this is the way up it goes in. Cut a piece about 15 × 15 mm, handling it by the edges. The recess it goes into is 16 mm square and the hole in it is 11.6 mm across.
3. Lay it in the square recess of the cartridge, so that the rainbow direction runs across the cartridge. The two short tick marks above and below the hole show the direction of the grooves, which is up and down. Hold the film with two thin strips of Kapton tape along its edges, clear of the hole.
4. Drop the cartridge into the wide slot, chamfered end down, with the **film facing the camera wall**. It should fall in under its own weight. If it sticks, scrape the ridge off its edges (the first printed layer always spreads a little) until it does.

## 8. Camera

1. **Focus the camera lens at infinity first**, before the camera goes on. This is step A of [first_light.md](first_light.md): it needs the camera running on the PC.
2. **Board onto the plate.** The camera plate has four standoffs and a low rim on one face. The board goes on that face with its lens pointing through the big hole. Mount it so that the long side of the picture (1280 pixels) will be **horizontal** when the plate's notched edge is up. Four M2 × 5 screws.
3. **Plate onto the base.** Hold the plate with its notch up. Guide the lens through the teardrop opening in the camera wall until its head slides into the ring inside the base (the lens rest). Put an M3 × 8 with a washer through each curved slot into the camera wall. Tighten them just enough that the plate stays put but can still be turned by hand. With the notch straight up it is close enough for now.

The ring is 0.5 mm wider than the head of the lens. If the head will not go in, scrape the inside of the ring lightly with a knife. Do not push harder, because the plate would then be bent against the ring.

The slots are wider than the screws on purpose. The ring inside the base decides where the lens sits, and the plate settles to suit.

## 9. First light and alignment

Stop here and go to [first_light.md](first_light.md). The focus and alignment steps need the lid off and the scan chamber empty, so that you can reach the lenses and the instrument can look straight out of the port.

## 10. Scan head

![The scan chamber from above with the motor removed](../cad/renders/scan_chamber_top.png)

*Looking down into the instrument with the lid, the motor and the motor plate removed. The mirror (light blue) sits at 45° in front of the objective, on its red clamp. The scan window is in the wall at the top of the picture. The dark green board with the black sensor, half hidden under the clamp, is the hall sensor of section 3.*

Once the objective is focused:

If the old scan head was never put together, two things from the previous build's manual come first:

- **Find the magnet's working face.** The sensor answers to one pole only, so the magnet has to go into the clamp the right way up, and that has to be known before it is glued. ["Find the magnet's working face"](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/docs/manual/README.md#find-the-magnets-working-face) in the old manual shows how, on a bare ESP32. Here the sensor is on its shelf by now, and its three lines have passed the test for a short in section 3: do not plug it in before they have. It goes like this: flash the controller ([first_light.md](first_light.md), section D1, steps 1 and 2, with D2 for the port), pull its USB cable, plug the hall sensor in, and plug the USB cable back in. The motor and the 12 V are not needed. Open PlatformIO's monitor with `pio device monitor -e esp32dev` in the old repository's `firmware` folder. Hold each face of the magnet close over the sensor's printed face in turn. For one face only, an `EV HALL on=1` line appears, and while that face is over the sensor `STATUS`, typed and sent with Enter, answers with `hall=1`. Mark that face. Then leave the monitor with Ctrl+C, pull the USB cable and unplug the hall sensor again.
- **Glue the magnet and the mirror to the clamp**, as steps 2 and 3 of ["Stepper, magnet and mirror"](https://github.com/CoraBeanz/linescan-hyperspectral-splatting/blob/main/docs/manual/README.md#stepper-magnet-and-mirror) there say: the magnet into the clamp with its working face out, and the mirror onto the clamp's pad. Leave the clamp off the shaft: it does not pass through the motor plate.

Then start at step 2 here. Its four M2 × 5 screws reach 3.2 mm into the motor. If one stops before its head is down in its pocket, the motor's threads are shallower than that: file 1 mm off all four, as step 1 of the old manual says. Step 3 needs an M3 nut and one more M3 × 8 screw than the [fastener table](bom.md#fasteners) counts, for the clamp's pinch screw.

1. The motor has to come off the old lid, and the mirror clamp has to come off its shaft to do that. If the motor is still plugged into the controller, switch the 12 V supply off and wait until the green MOTOR PWR LED on the controller board is dark before you unplug it (a breadboard has no such LED: give it ten seconds). Plugging or unplugging the motor with the 12 V on can kill the driver. Before sliding the clamp off, mark the shaft at the top of the clamp with a pen if you can get at it: only half a millimetre of shaft shows there.
2. Put the motor on the **motor plate**: the motor on the smooth top side, its shaft down through the big hole, its screws coming up from below with their heads in the pockets. Use the same four M2 × 5 screws as before. Point the motor's cable toward the plate's notched edge.
3. Slide the clamp back onto the shaft and tighten its pinch screw, an M3 × 8 that goes into an M3 nut in the clamp's nut trap. The top of the clamp has to end up about 0.5 mm below the plate. Two strips of card that your calipers read as 0.5 mm, each about 4 mm wide and 30 mm long, set that more surely than the pen mark. Turn the plate over so that the shaft points up, with the motor in your hand or hanging between two books. Lay one strip across the big hole on each side of the shaft, let the clamp rest on the strips while you tighten the screw, and pull the strips out. Which way the mirror faces does not matter: homing finds it.
4. Turn the shaft by hand through a full turn to check nothing rubs.
5. Lower the whole head into the scan chamber, notched edge toward the back wall, with the hall sensor cable coming up through the notch. The plate rests on the three posts.
6. Fix it with three M3 × 8.
7. Check that the mirror turns freely where it now is. With the motor unplugged, reach through the scan window and turn the mirror a full turn by its edges, never by its coated face. It must clear the hall sensor, the sensor's cable and the objective all the way round. The magnet passes 1.0 mm over the shelf and the clamp's top 0.5 mm under the motor plate, so nothing may sag or stand up there.
8. Push the **port plug** into the port. Its spigot is 0.6 mm smaller than the hole, so it goes in easily. A turn of tape round the spigot holds it if it falls out. If it is tight, sand the spigot.

## 11. Lid

Lower the lid on. Its tongue drops into the filter slot and a small pad sits over the cartridge. Three M3 × 8.

The scan chamber needs no separate cover: the motor plate closes it.

![The finished instrument cut along the optical axis](../cad/renders/section_side.png)

*The finished instrument cut along the optical axis and seen from the back wall. From the left: the port plug, the mirror under its motor, the objective, the core block with the slit and its clamp, the collimator, the filter and the grating cartridge in their slots under the lid's tongue and pad, and the camera lens with the camera behind it.*

## 12. Mounting and wiring

- Screw the base to the table through its two ears, or put it on a tripod. Point the scan window at the scene, about 1 m away.
- **If the controller has never driven this motor, or you are not sure, do not plug the motor in yet.** Go through section D1 of [first_light.md](first_light.md) first. It turns the motor current down before the motor is connected for the first time, and it plugs the motor in as one of its steps.
- Otherwise, with the controller's USB cable out, the 12 V supply off and the green MOTOR PWR LED on the controller board dark (a breadboard has no such LED: give it ten seconds), plug the motor and the hall sensor into the scan controller as in the previous build (on the controller board, the motor goes to J3 and the hall sensor to J4). Then switch the 12 V on, and plug the controller's USB cable and the camera's into the PC. Never plug or unplug the motor while the 12 V is on.

![The finished instrument](../cad/renders/assembly.png)

*The finished instrument from the scan window side.*

Then carry on with the scanning part of [first_light.md](first_light.md).

## Taking it apart again

Every joint is a screw in a brass insert, so it comes apart as often as you like. The core block returns to exactly the same place each time, because it is pushed against the same three faces.

The objective has to be unscrewed before the block can be lifted out, because its head sits inside the hole in the partition. Its focus (step C4 of [first_light.md](first_light.md)) then has to be set again. The same goes for the collimator if you take it out. The slit can come out and go back without touching either lens.
