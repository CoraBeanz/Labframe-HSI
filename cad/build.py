"""Build every printed part, check the assembly, and export the files.

Run from the repo root with FreeCAD's command-line Python:

    freecadcmd cad/build.py                  # 500 lines/mm film (default)
    HSI_GRATING=300 freecadcmd cad/build.py  # base and lid for a 300 lines/mm grating

Writes, for the default build:
    cad/stl/*.stl             each part, turned the way it prints
    cad/step/*.step           each part and the whole assembly, in the assembly frame
    cad/labframe_hsi.FCStd    the assembly, to open in FreeCAD
    cad/build_report.json     sizes, volumes and the results of the checks
    cad/PRINT_LIST.md         what one instrument takes, and the table of all parts in print order
    cad/renders/_meshes/      meshes in the assembly frame, for cad/render.py
The 300 lines/mm build only writes the two parts that differ (base_300, lid_300),
its own report (build_report_300.json) and its own meshes (renders/_meshes_300/).

The checks run before anything is written. If one fails, the part files of the
last good build are left as they are: only the report is written, with
"passed": false, and the script ends with an error. Any other error ends it
with the Python traceback and an error code as well.
"""
import json
import os
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))

import FreeCAD as App  # noqa: E402
import MeshPart  # noqa: E402
import Part  # noqa: E402
from FreeCAD import Vector as V  # noqa: E402

try:
    from common import P  # noqa: E402
    from parts import base as base_mod  # noqa: E402
    from parts import camera_plate as cam_mod  # noqa: E402
    from parts import cartridge as cart_mod  # noqa: E402
    from parts import core_block as block_mod  # noqa: E402
    from parts import extras as extras_mod  # noqa: E402
    from parts import lid as lid_mod  # noqa: E402
    from parts import scan_head as scan_mod  # noqa: E402
    from parts import vendor as vendor_mod  # noqa: E402
except Exception:
    # an error in parameters.py or in a part script, such as a value that is not a number.
    # Without this, freecadcmd prints one line and still ends with code 0
    traceback.print_exc(file=sys.stdout)
    print("BUILD FAILED while reading parameters.py and the part scripts, with the error above. No file was written")
    sys.stdout.flush()
    sys.exit(1)

X_AXIS, Y_AXIS, Z_AXIS = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)
SUFFIX = "" if P.GRATING_LPMM == 500 else "_%d" % P.GRATING_LPMM
# camera arm angles for the print list, whichever build this is
ARM_500 = P.diffraction_angle_deg(P.center_wavelength_nm(500), 500)
ARM_300 = P.diffraction_angle_deg(P.center_wavelength_nm(300), 300)

def block_with_clearance(c):
    """Core block with a different thread clearance (see the fit coupon)."""
    def make():
        keep = P.THREAD_CLEARANCE
        P.THREAD_CLEARANCE = c
        try:
            return block_mod.core_block()
        finally:
            P.THREAD_CLEARANCE = keep
    return make


# name, builder, how to turn it for printing, in the assembly?, when it is needed, print notes
#   turn: list of (axis, degrees); "arm" first undoes the camera-arm rotation
#   The list is in the order the parts are best printed.
PRINTED = [
    ("fit_coupon", extras_mod.fit_coupon, [(Y_AXIS, -90)], False, "first",
     "Print this before anything else, with the core block's settings (0.1 mm layers, 4 walls). "
     "It tells you which thread clearance your printer needs."),
    ("core_block", block_mod.core_block, [(Y_AXIS, -90)], True, "yes",
     "Front face (objective side) on the bed so both lens threads stand upright. 0.1 mm layers, "
     "4 walls, 25% infill. Slow outer walls help the threads. Switch supports off: the roof of the "
     "slit slot is a 27 mm bridge that prints on its own, and supports inside the slot would stand on "
     "the face the slit seats on. This one has the middle thread of the fit coupon (two notches, "
     "{:.2f} mm clearance).".format(P.THREAD_CLEARANCE)),
    ("slit_clamp", block_mod.slit_clamp, [(X_AXIS, 90)], True, "yes",
     "On its side, as oriented. 0.2 mm layers, 100% infill."),
    ("base" + SUFFIX, base_mod.base, [], True, "yes",
     "Floor on the bed. 0.2 mm layers, 3 walls, 15% infill, no supports."),
    ("camera_plate", cam_mod.camera_plate, ["arm", (Y_AXIS, -90)], True, "yes",
     "Flat face on the bed. 0.2 mm layers, 4 walls."),
    ("grating_cartridge_film", lambda: cart_mod.cartridge("film"), [(Y_AXIS, -90)], True, "yes",
     "Film recess up. 0.2 mm layers."),
    ("lid" + SUFFIX, lid_mod.lid, [(X_AXIS, 180)], True, "yes",
     "Top face on the bed (upside down). 0.2 mm layers."),
    ("motor_plate", scan_mod.motor_plate, [(X_AXIS, 180)], True, "yes",
     "Top face on the bed, so the screw-head pockets and the nut pocket face up. 0.2 mm layers, 4 walls."),
    ("hall_arm", scan_mod.hall_arm, [(X_AXIS, 90)], True, "yes",
     "On its back, as oriented: the long flat face with the groove on the bed. 0.2 mm layers, 4 walls, "
     "no supports. The groove and the two narrow strips under the cable tie are short bridges that print "
     "on their own."),
    ("port_plug", scan_mod.port_plug, [(Y_AXIS, -90)], True, "yes",
     "Flange on the bed. 0.2 mm layers."),
    ("core_block_tight", block_with_clearance(0.20), [(Y_AXIS, -90)], False, "optional",
     "In place of core_block.stl if the coupon's first thread (one notch, 0.20 mm clearance) fits best."),
    ("core_block_loose", block_with_clearance(0.40), [(Y_AXIS, -90)], False, "optional",
     "In place of core_block.stl if the coupon's third thread (three notches, 0.40 mm clearance) fits best."),
    ("blade_slit_disc", extras_mod.blade_slit_disc, [(Y_AXIS, 90)], False, "optional",
     "Only for a first look before the real slit arrives. Blade recess up. 0.1 mm layers, 100% infill."),
    ("grating_cartridge_glass25", lambda: cart_mod.cartridge("glass25"), [(Y_AXIS, -90)], False, "optional",
     "In place of grating_cartridge_film.stl for a 25 mm square glass grating (Thorlabs GT25-03 or GTI25-03), "
     "together with base_300.stl and lid_300.stl. Pocket up. 0.2 mm layers, 3 walls, no supports. The thin bar "
     "with the round tooth is a spring: it has to come off the bed free, so no brim on this part."),
    ("grating_cartridge_glass13", lambda: cart_mod.cartridge("glass13"), [(Y_AXIS, -90)], False, "optional",
     "Not recommended. It is the first drawing, for a 12.7 mm square glass grating of exactly 12.7 x 12.7 x 3.0 mm. "
     "Thorlabs allows 0.5 mm either way, which this pocket does not, and nothing holds the glass in it. "
     "Use the 25 mm grating and its cartridge. Pocket up."),
]
ONLY_VARIANT = ("base" + SUFFIX, "lid" + SUFFIX)        # what a non-default grating build exports


def turned_for_print(shape, turn):
    s = shape.copy()
    for step in turn:
        if step == "arm":
            s.translate(V(-P.X_GRATING, 0, 0))
            s.rotate(V(0, 0, 0), Z_AXIS, P.ARM_ANGLE_DEG)
        else:
            s.rotate(V(0, 0, 0), step[0], step[1])
    bb = tight_box(s)
    # the bed is where the surface really is lowest: a bounding box can sit a few hundredths of a
    # millimetre below a chamfered part, and the STL would then float above Z = 0
    z_low = min(p.z for p in s.tessellate(0.05)[0])
    s.translate(V(-(bb.XMin + bb.XMax) / 2, -(bb.YMin + bb.YMax) / 2, -z_low))
    return s


def tight_box(shape):
    """Bounding box of the real surface. The plain BoundBox is too big for
    parts with threads, because it boxes the control points of the helix."""
    try:
        return shape.optimalBoundingBox(False, False)
    except Exception:
        return shape.BoundBox


def say(*words):
    """print, and push it out at once: FreeCAD's console drops what is still
    waiting when a script ends with an error and its output goes to a file."""
    print(*words, flush=True)


def print_mesh(shape):
    """The triangles that go into the STL, and whether they make one closed
    surface, as a slicer needs: no open seams, no edges shared by three faces."""
    mesh = MeshPart.meshFromShape(Shape=shape, LinearDeflection=0.02, AngularDeflection=0.2, Relative=False)
    closed = mesh.isSolid() and not mesh.hasNonManifolds() and mesh.countComponents() == 1
    return mesh, closed


# optional parts that are printed in place of a needed one, under the needed one's name
IN_PLACE_OF = {"core_block": ("core_block_tight", "core_block_loose")}


def write_print_list(report):
    """cad/PRINT_LIST.md: the short list for one instrument and the table of all parts to print,
    both straight from this build."""
    label = {"first": "print first", "yes": "yes", "optional": "optional"}
    parts = report["parts"]
    needed = [name for name, e in parts.items() if e["needed"] != "optional"]
    lines = ["# Print list", "",
             "This file is written by `cad/build.py`, so it always matches the STL files. Do not edit it by hand.",
             "", "## One instrument", "",
             "One instrument with the Thorlabs slit and the 500 lines/mm film takes %d prints, one of each, "
             "in this order:" % len(needed), ""]
    for k, name in enumerate(needed, 1):
        line = "%d. `%s.stl`" % (k, name)
        if parts[name]["needed"] == "first":
            line += ", before anything else"
        others = [n for n in IN_PLACE_OF.get(name, ()) if n in parts]
        if others:
            line += ", or %s in its place, whichever the fit coupon picks" % " or ".join("`%s.stl`" % n for n in others)
        lines.append(line)
    lines += ["",
              "If you printed the parts before 6 December 2026: two files are new since then, and nothing else "
              "changed. `hall_arm.stl` did not exist, and `motor_plate.stl` has one more hole, with a pocket for "
              "an M3 nut under it. Print these two. The hall sensor now sits on the arm, which is screwed to "
              "the motor plate, and no longer on the post inside the base. That takes one more M3 x 8 screw and "
              "one M3 nut.", "",
              "`hall_arm.stl` changed once more in the evening of 6 December 2026. You can tell the two arms "
              "apart by the flange, the flat part with the screw hole: it is 3 mm thick on the first arm and "
              "4 mm on this one. The trough for the three soldered joints is 8.1 mm wide where the first arm "
              "had 6.4 mm, and the tower's back is set forward under the cable tie, so that no wire stands out "
              "behind the arm. A first arm is still good if the three sleeved joints of your sensor measure "
              "6.1 mm or less side by side. If they measure more, print the arm again. The motor plate is the "
              "same for both.", "",
              "The table below has them in the same order, with the settings for each. Every other file in "
              "`stl/` is an option and can be left alone: the rows marked optional, `base_300.stl` and "
              "`lid_300.stl` for a 300 lines/mm grating (see [With a glass grating](#with-a-glass-grating) "
              "below), and `reused/mirror_clamp.stl`. That one is the mirror "
              "clamp of the previous build, and it is needed only if the old clamp is missing or broken. It "
              "prints as the file lies, mirror pad face down, with 0.15 mm layers and 100% infill.", "",
              "Do the two caliper checks of [docs/measure_first.md](../docs/measure_first.md) before the long "
              "prints. A reading outside its limits changes some of these parts, and the page says which. "
              "The fit coupon depends on none of them.", "",
              "## All parts", "",
              "Parts are listed in the order to print them. Sizes are as the part lies on the bed.", "",
              "| # | Part | File | Needed | Size on the bed (mm) | Plastic (cm3) | How to print |",
              "|---|------|------|--------|----------------------|---------------|--------------|"]
    for k, (name, e) in enumerate(parts.items(), 1):
        size = " x ".join("%g" % v for v in e["print_size_mm"])
        lines.append("| %d | %s | [`stl/%s.stl`](stl/%s.stl) | %s | %s | %.1f | %s |" % (
            k, name.replace("_", " "), name, name, label[e["needed"]], size, e["volume_cm3"], e["print"]))
    total = sum(e["volume_cm3"] for e in report["parts"].values() if e["needed"] != "optional")
    lines += ["", "The parts that are always needed add up to about %.0f cm3 if they were solid, "
                  "so the whole instrument takes about %.0f g of filament at most." % (total, 10 * round(total * 0.125)), "",
              "Every STL is already turned the way it prints. No part needs supports: the only overhangs "
              "are short bridges (the longest is 27 mm, the roof of the slit slot in the core block), "
              "45 degree faces (the two seat ramps in the slit slot, the lead-ins of the threads and the "
              "teardrop-shaped holes) and the tops of round holes.", "",
              "## With a glass grating", "",
              "For the Thorlabs GT25-03 (or GTI25-03), a 25 mm square glass grating of 300 lines/mm, three "
              "prints change and every other part is the same:", "",
              "| In place of | Print |", "|---|---|",
              "| `base.stl` | `base_300.stl` |", "| `lid.stl` | `lid_300.stl` |",
              "| `grating_cartridge_film.stl` | `grating_cartridge_glass25.stl` |", "",
              "The camera arm stands at %.1f degrees for 300 lines/mm, where the film needs %.1f, and the arm is "
              "printed into the base. A base and its lid belong together. The new base takes ten M3 inserts "
              "again. [docs/glass_grating.md](../docs/glass_grating.md) has the whole change: what to buy, how "
              "the glass goes into its cartridge and which way round." % (ARM_300, ARM_500), ""]
    with open(os.path.join(HERE, "PRINT_LIST.md"), "w") as f:
        f.write("\n".join(lines))


def overlap(a, b):
    if not a.BoundBox.intersect(b.BoundBox):
        return 0.0
    return a.common(b).Volume


def main():
    t0 = time.time()
    report = {"grating_lpmm": P.GRATING_LPMM, "arm_angle_deg": round(P.ARM_ANGLE_DEG, 3), "parts": {}, "checks": {}}
    shapes, notes, turns, in_assembly, needed = {}, {}, {}, {}, {}
    for name, fn, turn, assembled, need, note in PRINTED:
        if SUFFIX and name not in ONLY_VARIANT and name not in (
                "core_block", "camera_plate", "motor_plate", "hall_arm", "port_plug", "slit_clamp", "grating_cartridge_film",
                "grating_cartridge_glass13", "grating_cartridge_glass25"):
            continue
        shapes[name] = fn()
        notes[name], turns[name], in_assembly[name], needed[name] = note, turn, assembled, need
        say("built %-28s %6.1f cm3" % (name, shapes[name].Volume / 1000.0))

    rotor = scan_mod.rotor_parts(0.0)
    vendor = {
        "objective_lens": vendor_mod.objective(), "collimator_lens": vendor_mod.collimator(),
        "slit_disc": vendor_mod.slit_disc(), "long_pass_filter": vendor_mod.long_pass_filter(),
        "camera_lens": vendor_mod.camera_lens(), "camera_board": vendor_mod.camera_board(),
        "stepper_motor": scan_mod.motor(), "hall_sensor": scan_mod.hall_sensor(),
        "hall_wires": scan_mod.hall_wires(),
        "mirror_clamp": rotor["mirror_clamp"], "mirror": rotor["mirror"], "magnet": rotor["magnet"],
    }

    # ---- clearance checks ---------------------------------------------------
    solids = {n: s for n, s in shapes.items() if in_assembly[n]}
    solids.update(vendor)
    names = sorted(solids)
    clashes = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if a in vendor and b in vendor and {a, b} != {"mirror_clamp", "stepper_motor"}:
                continue
            v = overlap(solids[a], solids[b])
            if v > 0.02:
                clashes.append([a, b, round(v, 2)])
    # the mirror clamp grips the motor shaft: that overlap is the fit, not a clash
    clashes = [c for c in clashes if {c[0], c[1]} != {"mirror_clamp", "stepper_motor"}]
    for kind in ("glass13", "glass25"):
        key = "grating_cartridge_" + kind
        if key in shapes:
            for other in ("base" + SUFFIX, "lid" + SUFFIX):
                v = overlap(shapes[key], shapes[other])
                if v > 0.02:
                    clashes.append([key, other, round(v, 2)])
    report["checks"]["clashes_mm3"] = clashes

    # the cartridge for the 25 mm glass grating has to take every grating Thorlabs may send. The largest
    # lies in the frame without meeting it, with its grooved face below the rim, so that the wall of the
    # slot cannot reach that face. The smallest still pushes the spring back. And the spring has room to
    # give way to the largest without being bent too far
    glass_ok = True
    if "grating_cartridge_glass25" in shapes:
        n = cart_mod.glass25_numbers()
        frame = cart_mod.cartridge("glass25", with_spring=False)
        (s_min, s_max), (t_min, t_max) = n["glass_side_mm"], n["glass_thickness_mm"]
        largest_in_frame = overlap(frame, cart_mod.glass25_grating(s_max, t_max))
        spring_on_largest = overlap(shapes["grating_cartridge_glass25"], cart_mod.glass25_grating(s_max, t_max))
        spring_on_smallest = overlap(shapes["grating_cartridge_glass25"], cart_mod.glass25_grating(s_min, t_min))
        report["checks"]["glass25_cartridge"] = {
            "glass_side_mm": [s_min, s_max], "glass_thickness_mm": [t_min, t_max],
            "largest_glass_overlaps_the_frame_mm3": round(largest_in_frame, 3),
            "grooved_face_below_the_rim_mm": [round(n["pocket_depth"] - t_max, 2), round(n["pocket_depth"] - t_min, 2)],
            "room_each_side_of_the_glass_mm": [round(n["pocket_half"] - s_max / 2, 2), round(n["pocket_half"] - s_min / 2, 2)],
            "glass_lifts_the_spring_mm": [round(n["top_min"] - n["tip"], 2), round(n["push_max"], 2)],
            "free_spring_stands_in_the_smallest_and_largest_glass_mm3": [round(spring_on_smallest, 2), round(spring_on_largest, 2)],
            "spring_strain_with_the_largest_glass_percent": round(100 * n["strain_max"], 2),
            "solid_above_the_spring_window_mm": round(P.CART_BOTTOM + P.CART_H - n["window_top"], 2),
            "glass_beyond_the_opening_all_round_mm": round(s_min - n["pocket_half"] - P.CART_APERTURE_D / 2, 2)}
        glass_ok = (largest_in_frame < 0.02 and n["pocket_depth"] - t_max >= 0.1 - 1e-9
                    and n["pocket_half"] - s_max / 2 >= 0.15 and n["top_min"] - n["tip"] >= 0.3
                    and spring_on_smallest > 0.5 and n["strain_max"] <= 0.008
                    and P.CART_BOTTOM + P.CART_H - n["window_top"] >= 3.0
                    and s_min - n["pocket_half"] - P.CART_APERTURE_D / 2 >= 1.0)

    # full turn of the scan mirror: nothing may touch it
    fixed = {k: solids[k] for k in ("base" + SUFFIX, "motor_plate", "hall_arm", "objective_lens", "hall_sensor",
                                    "hall_wires", "port_plug") if k in solids}
    gaps = {k: (1e9, None) for k in fixed}          # smallest gap to each fixed part, and the angle it occurs at
    sweep_clash = 0.0
    for deg in range(0, 360, 5):
        rp = scan_mod.rotor_parts(float(deg))
        moving = rp["mirror_clamp"].fuse([rp["mirror"], rp["magnet"]])
        for k, s in fixed.items():
            sweep_clash = max(sweep_clash, overlap(moving, s))
            g = moving.distToShape(s)[0]
            if g < gaps[k][0]:
                gaps[k] = (g, deg)
    closest = min(gaps, key=lambda k: gaps[k][0])
    report["checks"]["mirror_full_turn"] = {
        "max_overlap_mm3": round(sweep_clash, 3),
        "min_gap_mm": round(gaps[closest][0], 2), "closest": [closest, gaps[closest][1]],
        "gap_to_each_mm": {k: round(g, 2) for k, (g, _) in sorted(gaps.items())}}

    # two things are lowered into the base from above and may not meet it on the way. The scan head,
    # as one piece: motor plate, motor, mirror clamp with mirror and magnet, and the hall arm with its
    # sensor and wires. And the core block with both lenses, the slit and its clamp, onto its pad, the
    # objective coming down the slot in the partition. (The block is tried as its bounding box: its
    # threads make the real solid slow, and they are inside it)
    base_solid = solids["base" + SUFFIX]

    def lowering(pieces, into):
        worst = 0.0
        for piece in pieces:
            for up in range(1, 62, 2):
                m = piece.copy()
                m.translate(V(0, 0, float(up)))
                worst = max(worst, max(overlap(m, obstacle) for obstacle in into))
        return worst

    bb = tight_box(solids["core_block"])
    block_box = Part.makeBox(bb.XLength, bb.YLength, bb.ZLength, V(bb.XMin, bb.YMin, bb.ZMin))
    arm_set = solids["hall_arm"].fuse([vendor["hall_sensor"], vendor["hall_wires"]])
    head = [solids["motor_plate"], vendor["stepper_motor"], arm_set]
    for deg in (0.0, P.HOME_DEG):                   # the mirror at its working angle, and with the magnet over the sensor
        rp = scan_mod.rotor_parts(deg)
        head.append(rp["mirror_clamp"].fuse([rp["mirror"], rp["magnet"]]))
    # the head comes after the core block, so the objective's head already stands in the chamber
    head_drop = lowering(head, [base_solid, vendor["objective_lens"]])
    block_drop = lowering([block_box, vendor["objective_lens"], vendor["collimator_lens"],
                           vendor["slit_disc"], solids["slit_clamp"]], [base_solid])
    head_gap = P.PARTITION_SLOT_W / 2 - P.OBJ_HEAD_D / 2

    # the hall arm slides onto the motor plate from the back, with the motor on the plate and the
    # clamp on the shaft: straight toward the front, flange on the plate, until its web is home in
    # the notch. Tried in half-millimetre steps from 24 mm out, with the mirror at every 15 degrees
    others = [solids["motor_plate"], vendor["stepper_motor"]]
    for deg in range(0, 360, 15):
        rp = scan_mod.rotor_parts(float(deg))
        others.append(rp["mirror_clamp"].fuse([rp["mirror"], rp["magnet"]]))
    arm_slide = 0.0
    for k in range(1, 49):
        m = arm_set.copy()
        m.translate(V(0, -0.5 * k, 0))
        arm_slide = max(arm_slide, max(overlap(m, o) for o in others))

    # where the sensor ends up: its face against the magnet's face, and its middle against the middle
    # of the magnet with the mirror turned to HOME_DEG
    at_home = scan_mod.rotor_parts(P.HOME_DEG)["magnet"].BoundBox.Center
    off_centre = ((at_home.x - P.SENSOR_X) ** 2 + (at_home.y - P.SENSOR_Y) ** 2) ** 0.5
    face_to_magnet = P.ROTOR_BOTTOM - P.SENSOR_FACE_Z
    arm_gaps = {k: round(solids["hall_arm"].distToShape(solids[k])[0], 2)
                for k in ("base" + SUFFIX, "stepper_motor", "objective_lens") if k in solids}
    report["checks"]["hall_arm"] = {
        "max_overlap_sliding_on_mm3": round(arm_slide, 3),
        "sensor_face_below_top_of_tray_mm": round(P.TRAY_TOP_Z - P.SENSOR_FACE_Z, 2),
        "sensor_face_to_magnet_mm": round(face_to_magnet, 2),
        "magnet_off_the_sensor_at_home_mm": round(off_centre, 3),
        "home_deg": round(P.HOME_DEG, 2), "home_pos_microsteps": P.HOME_POS,
        "gap_to_each_mm": arm_gaps}
    report["checks"]["scan_head_goes_in_as_one_piece"] = {"max_overlap_lowering_mm3": round(head_drop, 3)}
    report["checks"]["core_block_goes_in_with_both_lenses"] = {
        "max_overlap_lowering_mm3": round(block_drop, 3),
        "room_each_side_of_the_lens_head_mm": round(head_gap, 2)}
    # the three joints of the stand-in are as thick as the builder is told they may be. They have to lie
    # side by side on the floor of the trough, behind its ramp, with their tops below the top of the tray
    joint_start, _, joint_thick = P.HALL_JOINT
    joints_room = round(P.HALL_ARM_TROUGH[0] - 3 * joint_thick, 3)      # rounded: both come out exactly on their limits
    joints_below_top = round(P.HALL_ARM_TROUGH[1] - joint_thick, 3)
    report["checks"]["hall_arm"].update({
        "trough_wider_than_three_joints_by_mm": round(joints_room, 2),
        "joints_below_top_of_tray_mm": round(joints_below_top, 2),
        "sleeves_begin_behind_the_ramp_by_mm": round(joint_start - P.HALL_ARM_RAMP, 2)})
    hall_ok = (arm_slide < 0.02 and head_drop < 0.02 and P.TRAY_TOP_Z - P.SENSOR_FACE_Z >= 0.1
               and off_centre < 0.05 and 1.0 <= face_to_magnet <= 2.0
               and min(arm_gaps.values()) >= 0.5
               and joints_room >= 0.3 and joints_below_top >= 0.2 and joint_start >= P.HALL_ARM_RAMP)
    block_ok = block_drop < 0.02 and head_gap >= 0.5

    # ---- the print meshes, still in memory ---------------------------------------
    doc = App.newDocument("labframe_hsi")
    open_meshes, to_write = [], []
    for name, shape in shapes.items():
        export = (not SUFFIX) or name in ONLY_VARIANT
        printed = turned_for_print(shape, turns[name])
        bb = tight_box(printed)
        entry = {"volume_cm3": round(shape.Volume / 1000.0, 1),
                 "print_size_mm": [round(bb.XLength, 1), round(bb.YLength, 1), round(bb.ZLength, 1)],
                 "needed": needed[name], "print": notes[name]}
        if export:
            mesh, closed = print_mesh(printed)
            entry["facets"] = mesh.CountFacets
            if not closed:
                open_meshes.append(name)
            to_write.append((name, shape, mesh))
            report["parts"][name] = entry
        if in_assembly[name]:
            doc.addObject("Part::Feature", name).Shape = shape
    for name, shape in vendor.items():
        doc.addObject("Part::Feature", "bought_" + name).Shape = shape
    doc.recompute()

    report["checks"]["stl_not_closed"] = open_meshes
    ok = not clashes and sweep_clash < 0.02 and not open_meshes and hall_ok and block_ok and glass_ok
    report["checks"]["passed"] = ok
    say("clashes:", clashes or "none")
    say("mirror full turn:", report["checks"]["mirror_full_turn"])
    say("hall arm:", report["checks"]["hall_arm"])
    say("scan head goes in as one piece:", report["checks"]["scan_head_goes_in_as_one_piece"])
    say("core block goes in with both lenses:", report["checks"]["core_block_goes_in_with_both_lenses"])
    if "glass25_cartridge" in report["checks"]:
        say("glass25 cartridge:", report["checks"]["glass25_cartridge"])
    say("stl meshes:", ("NOT CLOSED: " + ", ".join(open_meshes)) if open_meshes else "all closed")

    # ---- write the files, but only of a design that passed -------------------------
    if ok:
        for sub in ("stl", "step"):
            os.makedirs(os.path.join(HERE, sub), exist_ok=True)
        for name, shape, mesh in to_write:
            mesh.write(os.path.join(HERE, "stl", name + ".stl"))
            shape.exportStep(os.path.join(HERE, "step", name + ".step"))
        if not SUFFIX:
            Part.makeCompound([o.Shape for o in doc.Objects]).exportStep(os.path.join(HERE, "step", "assembly.step"))
            doc.saveAs(os.path.join(HERE, "labframe_hsi.FCStd"))
            write_print_list(report)
        # meshes in the assembly frame, for the pictures (cad/render.py); not kept in git
        mdir = os.path.join(HERE, "renders", "_meshes" + SUFFIX)
        os.makedirs(mdir, exist_ok=True)
        for old in os.listdir(mdir):                # a part that no longer exists must not be drawn
            if old.endswith(".stl"):
                os.remove(os.path.join(mdir, old))
        for name, shape in list(solids.items()):
            m = MeshPart.meshFromShape(Shape=shape, LinearDeflection=0.04, AngularDeflection=0.3, Relative=False)
            m.write(os.path.join(mdir, name + ".stl"))
    report["seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(HERE, "build_report%s.json" % SUFFIX), "w") as f:
        json.dump(report, f, indent=2)
    if not ok:
        say("CHECKS FAILED: no part file was written. The files in cad/stl and cad/step are those of the last build that passed")
        sys.stdout.flush()
        sys.exit(1)
    say("checks passed")


try:
    main()
except Exception:
    # a fault in a script or in a value of parameters.py, such as a size of zero.
    # Without this, freecadcmd prints the error and still ends with code 0
    traceback.print_exc(file=sys.stdout)
    say("BUILD FAILED with the error above. Part files may be missing or half written: "
        "run the build again once it is fixed, or restore cad/ with git")
    sys.stdout.flush()
    sys.exit(1)
