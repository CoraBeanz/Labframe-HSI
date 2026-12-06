# CAD

The printable parts, written as Python scripts for FreeCAD. One command builds every part, checks that nothing collides, and writes the files to print.

![The instrument with the lid off](renders/assembly_open.png)

**To print:** go straight to [PRINT_LIST.md](PRINT_LIST.md). It starts with the short list of what one instrument takes. The files are in [`stl/`](stl/), already turned the way they print.

## The parts

| Part | What it does | Seats on |
|---|---|---|
| **Base** | One print that carries everything: scan chamber, partition, pad for the core block, grating wall, camera wall, lens rest, the post for the hall sensor, mounting ears | The table (two slotted ears) or a tripod (1/4"-20 nut pocket) |
| **Core block** | Holds the objective, the slit and the collimator on one bore. Printed at 0.1 mm layers, like the fit coupon | The pad (bottom), the front wall (side) and the partition (front) |
| **Slit clamp** | A toe clamp with a 45° nose. One screw pushes the slit disc down onto two ramps and forward onto its seat | The top of the core block |
| **Camera plate** | Carries the USB camera board. Turns ±4.5° and floats ±0.5 mm before it is clamped | The outside of the camera wall |
| **Grating cartridge** | A tile that holds the grating film (or a glass grating) and drops into a slot | The slot in the grating wall |
| **Motor plate** | Carries the NEMA 8 motor with the mirror on its shaft, and closes the top of the scan chamber | Three posts in the scan chamber |
| **Hall arm** | Carries the hall sensor under the foot of the mirror clamp. The sensor is glued into it on the bench, and the scan head goes into the base as one piece | The top of the motor plate and one corner of the notch in its back edge. One M3 screw from above holds it |
| **Lid** | Closes the spectrograph. Holds the filter and the cartridge down, blocks light over the grating wall, and closes the slot in the partition above the objective with its key | The rim of the base |
| **Port plug** | Closes the straight-ahead port once the mirror is in | The port |
| **Fit coupon** | Three lens threads at different clearances, to find the one your printer needs | Print first |
| **Blade slit disc** | A stand-in for the bought slit, made with two pieces of snap-off blade | Optional |

Parts that are bought or reused (lenses, slit, filter, camera, motor, mirror clamp, mirror, the hall sensor and its three wires) are drawn as simple stand-ins in [`parts/vendor.py`](parts/vendor.py) and [`parts/scan_head.py`](parts/scan_head.py), for the clearance check and the pictures. The mirror clamp of the previous build is reused unchanged: its STL is in [`stl/reused/`](stl/reused/).

![Cut at the optical axis, seen from above, with the parts and walls named](renders/section_top.png)

## Details worth knowing

**The slit seat.** The slit disc drops into a slot from the top. The slot's wall on the objective side is the seat. In the print it is the top of a solid layer, the flattest surface a printer makes. Two 45° ramps low on the opposite wall and the 45° nose of the clamp touch the disc's rear edge at three points and push it forward onto the seat and toward the centre at once. The disc can still be turned to set the slit upright before the clamp is tightened.

![The core block cut along the axis](renders/core_block_section.png)

**The lens threads.** Both M12 × 0.5 threads are modelled as real helical threads and print standing upright. A printed thread this fine depends on the printer, so the diameter has a clearance added: 0.30 mm by default. `core_block_tight.stl` (0.20) and `core_block_loose.stl` (0.40) are built as well, and the fit coupon tells you which to print. Each thread starts with a 45° lead-in, on the coupon exactly as on the block, so a lens meets both the same way.

**Where the core block sits.** Its bottom rests on the pad, one side on the front wall, its front on the partition. All its edges have a 0.8 mm chamfer so that the bulge of a print's first layers cannot hold it off those faces. The two hold-down screws pass through 3.8 mm holes, and their heads sit in 6.6 mm counterbores. Both are wide enough to let the block settle 0.4 mm either way, so the three faces place the block and the screws do not. The post beside the block stands 1.0 mm clear of it.

**The slot in the partition, and the lid's key.** The head of the objective is 15 mm across and stands in front of the block, so a block with its lens in it cannot be lowered in behind a closed partition. The partition therefore has a slot, 16.4 mm wide, round at the bottom and open to the top. The objective comes down it with the block, with 0.7 mm of room on each side of its head. The top of the slot is 1 mm wider on each side, at 45°, to guide the head in. Up to the top of the core block the slot is closed from behind by the block's own front face. Above the lens the lid closes it with a key. A tongue fills the slot from the top down to 1.5 mm above the head of the lens, with 0.4 mm of room on each side and 0.5 mm in front of the block. Behind the partition a skirt, 4 mm wider than the slot on each side, reaches down to 0.6 mm above the block. Light that gets through the gaps beside the tongue above that height meets the skirt and has to turn once to get further. Between the top of the block and the skirt a straight channel, 0.4 mm wide and 0.6 mm high, stays open beside each edge of the tongue. With the motor plate on, it looks only at the edge of that plate. An independent reader followed rays through the slot: less than a millionth of the light the slit itself passes reaches the grating wall this way, and one part in 70 000 with the lid at the worst end of its play ([design report, section 10.5](../docs/design_report.md#105-the-ninth-revision)). The lid rests on the rim of the base, never on the block. A base and a lid therefore belong together: a lid without the key leaves the slot open, and a lid with the key does not go onto a base without the slot. `build.py` lowers the block with both lenses, the slit and its clamp onto the pad from above, and stops if anything meets the base on the way.

**The camera arm.** The grating bends the middle of the spectrum by 21.7°, so the camera wall is printed at that angle. A 300 lines/mm grating needs 13.0°, hence `base_300.stl` and `lid_300.stl`. No other part changes. The ring inside the base that holds the front of the camera lens, the lens rest, is closed at its top by a flat roof 1.6 mm thick. The roof is a short bridge, and its underside lies on a whole layer at 0.2 mm.

**The scan chamber.** The mirror, its clamp and the motor are those of the previous build. The clearance check turns the mirror through a full circle in 5° steps. At each step it intersects the mirror, its clamp and the magnet with the six fixed parts around them (the base, the motor plate, the objective, the hall sensor, its legs and wires, and the port plug) and measures the gap to each. Nothing touches. The smallest gap to the base is the 1.0 mm between the underside of the clamp, where the magnet is, and the top of the post that carries the hall sensor, which is meant to be that close. The top of the clamp runs 0.5 mm under the motor plate, also on purpose. The port plug is 1.8 mm away, the hall sensor's legs and wires 1.75 mm, and the objective 2.8 mm. The model has the objective at its focus for infinity. Focused at 1 m it stands 0.15 mm further out, which leaves 2.6 mm.

**The hall arm.** Since the tenth revision the sensor sits in a printed arm that hangs from the motor plate, because by hand nobody can glue it onto the post at the bottom of the scan chamber. The post and the hole for its wires are still in the base, unused, so that a base printed before stays good. The paragraph below describes that post and is being rewritten. The picture under it already shows the arm.

**The hall sensor's post.** The sensor is a bare A3144 with three wires soldered to its legs. There is no circuit board. It lies printed face up in a pocket in the top of a small post, which stands on the floor of the scan chamber under the path of the magnet. The pocket is open toward the partition, where the three legs leave. Its closed end is the stop for the sensor's body. That end sets where the sensor sits along the magnet's path, so the pocket has no allowance there. The pocket is 0.2 mm wider than the sensor on each side, and 1.7 mm deep, 0.2 mm deeper than the sensor is thick: the sensor's face lies 0.2 mm below the top of the post and 1.2 mm from the magnet. The leg end of the body stands 0.3 mm out over the edge of the post, so the legs can be bent down in front of the post anywhere from 1.5 to 3 mm from the body. The three wires lie on the floor and leave through a hole of 4.5 mm in the back wall, 8 mm nearer the partition than the sensor, with its middle 3 mm above the floor. Outside, the hole comes out just past the end of a table ear. `build.py` lowers a stand-in for the sensor, with its bent legs and the sleeves over the three soldered joints, into the empty scan chamber from above. It stops if the stand-in meets the base on the way, or if the sensor's face would lie less than 0.1 mm below the top of the post. How the sensor is made and put in is in [docs/assembly.md](../docs/assembly.md#3-hall-sensor).

![The hall sensor on its arm: the tray with the sensor, and the arm seen from the front and from the back](renders/hall_sensor.png)

**Screw inserts.** Every M3 heat-set insert has at least 1.6 mm of plastic round it, also on the free sides of the posts that carry the motor plate and the lid. On `base.stl` the post of one camera-wall insert therefore shows on the outside of the front wall, as a rib that stands 2.2 mm proud from the floor up to just above the axis.

## Rebuilding

Setup is in [tools/README.md](../tools/README.md). Then, from the repository root:

```
freecadcmd cad/build.py        # all parts, checks, STL, STEP, FCStd, PRINT_LIST.md
python cad/render.py           # the pictures in renders/
```

| Setting | How | Effect |
|---|---|---|
| Grating pitch | environment variable `HSI_GRATING=300` | builds `base_300` and `lid_300` |
| Thread clearance | environment variable `HSI_THREAD_CLEARANCE=0.35` | the clearance of `core_block.stl` |
| Anything else | edit [`parameters.py`](../parameters.py) | every script reads it |

`build.py` prints `checks passed` at the end. It stops with an error instead if any two parts overlap by more than 0.02 mm³, if the mirror touches anything during a full turn, if the hall sensor or the core block with its two lenses cannot be lowered into place, or if an STL does not come out as one closed surface. The checks run before anything is written: after a failed check no part file is written, so the files in `stl/` and `step/` are always those of the last build that passed. Any other error, such as a size of zero or a value that is not a number in `parameters.py`, ends it with an error code as well, after the Python traceback. The results, also those of a failed build, are written to [`build_report.json`](build_report.json), or to [`build_report_300.json`](build_report_300.json) for the 300 lines/mm build.

To look through the STL files for plastic with nothing under it, and to see that each one is a closed body sitting on Z = 0:

```
python tools/overhang_survey.py cad/stl/*.stl
python tools/overhang_survey.py --cell 0.1 cad/stl/core_block.stl     # the block prints at 0.1 mm layers
```

It needs trimesh and SciPy. It finds the places worth looking at in a slicer's preview, and does not replace that preview. How to read its list is in [tools/README.md](../tools/README.md#looking-for-overhangs-in-the-stl-files).

## What `build.py` writes

| File | What |
|---|---|
| `stl/*.stl` | Each printed part, turned the way it prints, centred, with the lowest point of its mesh on Z = 0 |
| `step/*.step` | Each printed part in its place in the assembly |
| `step/assembly.step` | Everything, printed and bought, in one file |
| `labframe_hsi.FCStd` | The assembly as a FreeCAD document |
| `PRINT_LIST.md` | What one instrument takes, and the print table |
| `build_report.json` | Volumes, print sizes and the results of the checks |
| `build_report_300.json` | The same for the 300 lines/mm build |
| `renders/_meshes/`, `renders/_meshes_300/` | Meshes of every part in its place, for `render.py`. Not kept in git |

## How the scripts are organised

```
common.py          small helpers: boxes, cylinders, prisms, cuts, the M12 thread, the camera-arm frame
parts/
  core_block.py    core block and slit clamp
  base.py          base
  camera_plate.py  camera plate
  cartridge.py     grating cartridges (film, 12.7 mm glass, 25 mm glass)
  lid.py           lid
  scan_head.py     motor plate, port plug, stand-ins for the motor, the mirror, the hall sensor and its wires
  extras.py        fit coupon and blade slit disc
  vendor.py        stand-ins for the bought parts
build.py           builds, checks, exports
render.py          pictures (PyVista): whole views, cut views, two with the parts and walls named, and one for each step of the assembly
```

Everything is modelled in the assembly's own coordinates, so a part's script shows directly where it sits:

- **X** runs along the main optical axis. X = 0 is the slit. Negative X is toward the objective and the scan mirror, positive X toward the grating.
- **Y** is sideways. Positive Y is the front, where the scan window is. The camera arm swings off toward negative Y.
- **Z** is up. Z = 0 is the optical axis, 24 mm above the floor of the base.
