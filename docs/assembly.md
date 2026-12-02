# Assembly

From printed parts to an instrument ready for first light. Allow an evening.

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
| Port | The round hole in the end wall of the scan chamber, opposite the partition |

## 1. Print

Follow [cad/PRINT_LIST.md](../cad/PRINT_LIST.md). Black PETG or PLA, matte if you have it.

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

The sensor and its little breakout board come from the previous build. There the sensor body sits in a pocket on the inside of the housing wall and the board is screwed to the outside, with the sensor's three leads soldered to the board through a slot in the wall. The slot is closed all round, so the two do not come away together as they are. Undo the board's M2 screw, then free them in one of two ways:

- **Cut the old wall.** If the old housing is not needed again, nibble the wall away around the sensor with side cutters until the leads are free, keeping the cutters well clear of the leads. The sensor and board stay one piece, and nothing has to be soldered.
- **Unsolder.** To keep the old housing whole, heat the three sensor joints on the board one after another and ease the board off the leads, then push the sensor out of its pocket toward the inside. Solder the two back together on the bench the same way round as before: the leads bent as they are, the printed face of the sensor pointing away from the board, and the same lead in the hole with the square pad. Hold a strip of 1 mm card or plastic between the back of the sensor and the board while you solder, and press the sensor down onto it. That gap has to end up between 0.9 and 1.0 mm. The floor of the new pocket slides into it, and with a wider gap the sensor's face would stand above the top of the shelf, nearer the magnet than it should be.

Low in the scan chamber is a small shelf on two ribs. It has a pocket in its top surface that is open on the side toward the partition.

1. Hold the piece level, with the sensor on top, its printed face up, the board underneath, and the sensor's end pointing away from the partition. Lower it into the chamber between the edge of the shelf and the post in the corner of the partition and the back wall. The board is 12.4 mm long and there are 13.1 mm between the two, so it goes down flat with a little to spare, and it binds if it is held askew. Stop when the board is just lower than the underside of the shelf.
2. Slide the piece about 3 mm away from the partition. The sensor body goes into the pocket on top of the shelf. The board goes underneath the shelf, between the ribs. The shelf takes the place of the wall the sensor sat in before. Only the first 3 mm of the board end up under the shelf. The rest, with the cable, stays in front of it, toward the partition.
3. Push it in until the sensor body stops against the end of the pocket. The floor of the pocket is 0.6 mm thick, which leaves a little room for the sag that the underside of a printed shelf always has. If the piece still will not go on, do not bend the leads to make room: scrape the underside of the shelf where the board goes.
4. Push the board up against the underside of the shelf and fix it there with a small drop of CA glue or hot glue. Then look across the top of the shelf: the sensor's face must be level with it or a little below, not above. The magnet passes 1.0 mm over the shelf.
5. Run the cable along the floor to the back wall and up the wall. It has to go up the wall between 3 and 10 mm nearer the partition than the edge of the shelf, because that is where the notch in the motor plate comes down later. Tape it flat to the wall with Kapton tape, so it can never lean into the path of the mirror.

## 4. Core block

![The core block cut through the middle](../cad/renders/core_block_section.png)

*The core block cut along the optical axis. The objective is on the left, the slit disc in the middle with its clamp above, the collimator on the right.*

The block has a **front** face (it was on the print bed) and a **rear** face. The rear is the one nearer the small insert hole in the top.

1. **Collimator.** Wrap one turn of PTFE tape round the thread of the 25 mm lens. Screw its threaded end into the rear of the block. Stop when there is a 2 mm gap between the block and the lens's shoulder (the step up to its 17 mm head). That is its rough focus position. It gets its final focus later.
2. **Slit.** Hold the disc by its rim. Lower it into the slot with the face **nearer the foil toward the front** of the block (toward the finger recess), and with the slit standing upright. It settles onto the two ramps.
3. **Clamp.** The clamp is a short bar with a hooked nose at one end. Put it on top of the block with the nose hanging into the slot behind the disc and the screw hole over the insert. Fit an M3 × 8 and tighten it gently, just until the disc no longer turns under a fingertip. The nose pushes the disc down onto the ramps and forward onto its seat.

The slit foil is delicate. Never touch it or blow on it with canned air.

## 5. Core block into the base

1. Optional: drop a 1/4"-20 nut into the hexagonal pocket in the pad, for a tripod.
2. Lower the block onto the pad, slot opening up, objective thread toward the partition. The collimator points at the grating wall and clears it by about 3 mm.
3. Push the block **forward against the partition** and **sideways against the front wall**, and hold it there.
4. Drop an M3 × 8 down each of the two deep holes. With the block held in its corner, both screws must start in their inserts by hand. Then tighten them with the long arm of a 2.5 mm hex key, still pushing the block into its corner.

Those three surfaces, the pad, the front wall and the partition, fix where the block is. The screws only hold it there, and their holes in the block are 3.8 mm wide so that they can. If a screw will not start, do not let the block move out of its corner to help it. Take the block out and open that hole with a 4 mm drill. If the block will not drop onto the pad at all, look for a raised spot on the post beside it, where an insert went in, and pare it flat. Never force the block.

## 6. Objective

1. Wrap one turn of PTFE tape round the thread of the 12 mm lens.
2. Reach into the scan chamber and pass the lens, thread first, through the round hole in the partition. Screw it into the block.
3. Stop when its front face stands about **5.2 mm** out from the partition into the scan chamber (reach in through the port with the depth rod of the calipers). That is its rough focus position for a scene 1 m away. From there it can still be screwed in another 1.7 mm before its head meets the block.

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

*Looking down into the instrument with the lid, the motor and the motor plate removed. The mirror (light blue) sits at 45° in front of the objective. The scan window is in the wall at the top of the picture.*

Once the objective is focused:

1. The motor has to come off the old lid, and the mirror clamp has to come off its shaft to do that. Before sliding the clamp off, mark the shaft at the top of the clamp with a pen.
2. Put the motor on the **motor plate**: the motor on the smooth top side, its shaft down through the big hole, its screws coming up from below with their heads in the pockets. Use the same four M2 × 5 screws as before. Point the motor's cable toward the plate's notched edge.
3. Slide the clamp back onto the shaft up to your mark and tighten it. The top of the clamp should be about 0.5 mm below the plate. Which way the mirror faces does not matter: homing finds it.
4. Turn the shaft by hand through a full turn to check nothing rubs.
5. Lower the whole head into the scan chamber, notched edge toward the back wall, with the hall sensor cable coming up through the notch. The plate rests on the three posts.
6. Fix it with three M3 × 8.
7. Push the **port plug** into the port. Its spigot is 0.6 mm smaller than the hole, so it goes in easily. A turn of tape round the spigot holds it if it falls out. If it is tight, sand the spigot.

## 11. Lid

Lower the lid on. Its tongue drops into the filter slot and a small pad sits over the cartridge. Three M3 × 8.

The scan chamber needs no separate cover: the motor plate closes it.

## 12. Mounting and wiring

- Screw the base to the table through its two ears, or put it on a tripod. Point the scan window at the scene, about 1 m away.
- Plug the motor and the hall sensor into the scan controller as in the previous build, connect its 12 V supply, and plug its USB cable and the camera's into the PC.

Then carry on with the scanning part of [first_light.md](first_light.md).

## Taking it apart again

Every joint is a screw in a brass insert, so it comes apart as often as you like. The core block returns to exactly the same place each time, because it is pushed against the same three faces.

The objective has to be unscrewed before the block can be lifted out, because its head sits inside the hole in the partition. Its focus (step C4 of [first_light.md](first_light.md)) then has to be set again. The same goes for the collimator if you take it out. The slit can come out and go back without touching either lens.
