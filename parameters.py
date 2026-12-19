"""Every number in the Labframe-HSI design lives in this file.

The optics model (optics/), the CAD build (cad/) and the docs all read from
here, so a caliper measurement only ever has to be typed in once.

Units: millimetres and degrees unless a name says otherwise.

Each value carries a note on where it came from:
    [drawing]       vendor drawing, read on 2026-12-01
    [listing]       vendor listing text
    [datasheet]     the maker's data sheet (filter glass, hall sensor)
    [measured]      the builder's calipers, 2026-12-01 (rough: "about 9 mm")
    [old CAD]       the previous build's CAD model, which its parts were made from
    [old firmware]  a default of the previous build's firmware
    [measured in the last build]  marked as measured in the previous build's CAD
    [estimate]      not published and not yet measured (docs/measure_first.md)
    [design]        a choice made in this design

Only the standard library is used, so the same file imports in plain Python
and in FreeCAD's Python.
"""
import math
import os

# --------------------------------------------------------------------------
# Build option: grating pitch in lines/mm
# --------------------------------------------------------------------------
# 500 is the film on hand (default). 300 is the optional glass upgrade.
# The camera arm angle is printed into the base, so each pitch has its own
# base. Select with the environment variable HSI_GRATING=300.
GRATING_LPMM = int(os.environ.get("HSI_GRATING", "500"))

# --------------------------------------------------------------------------
# Sensor: Arducam B0332 USB camera (board UC-844: OV9281, mono, global shutter)
# --------------------------------------------------------------------------
PIXEL = 0.003                      # [drawing] 3 um pixels
SENSOR_PX_DISP = 1280              # [listing] pixels along the dispersion axis
SENSOR_PX_SLIT = 800               # [listing] pixels along the slit axis
SENSOR_W = SENSOR_PX_DISP * PIXEL  # 3.84 mm, the spectrum runs along this
SENSOR_H = SENSOR_PX_SLIT * PIXEL  # 2.40 mm, the slit image runs along this

CAM_BOARD = 38.0                   # [listing] square board edge
CAM_HOLE_PITCH = 34.0              # [listing] mounting holes, 34 x 34 (28 x 28 also fits)
CAM_PCB_T = 1.6                    # [estimate]
CAM_SENSOR_ABOVE_PCB = 1.0         # [estimate] image plane above the PCB face
CAM_HOLDER_W = 13.0                # [measured] lens holder width
CAM_HOLDER_H = 9.0                 # [measured] lens holder height above the PCB

# --------------------------------------------------------------------------
# Lenses (all M12 x 0.5, all owned)
# --------------------------------------------------------------------------
# Objective: Commonlands CIL122-F2.0-M12ANIR
OBJ_F = 12.0                       # [listing]
OBJ_FNUM = 2.0                     # [listing]
OBJ_MTTL = 24.2                    # [drawing] front of lens to image plane, +/-0.3
OBJ_REAR_TO_IMAGE = 4.0            # [drawing] rear of barrel to image plane, +/-0.3
OBJ_THREAD_LEN = 13.7              # [drawing] +/-0.3
OBJ_HEAD_D = 15.0                  # [drawing]
OBJ_HEAD_LEN = OBJ_MTTL - OBJ_REAR_TO_IMAGE - OBJ_THREAD_LEN   # 6.5
OBJ_CRA_DEG = 6.0                  # [listing] chief ray angle at full image height
OBJ_IMAGE_HALF_HEIGHT = 4.65       # [estimate] image height the chief ray angle is quoted at
OBJ_EXIT_PUPIL_DIST = OBJ_IMAGE_HALF_HEIGHT / math.tan(math.radians(OBJ_CRA_DEG))  # ~44 mm before the image
OBJ_EP_DEPTH = 7.0                 # [estimate] entrance pupil behind the front vertex

# Collimator: Arducam LN016 (M2025ZH01), threaded end toward the slit
COLL_F = 25.0                      # [listing]
COLL_FNUM = 2.0                    # [listing] 12.5 mm aperture
COLL_LEN = 21.0                    # [listing] overall length
COLL_HEAD_D = 17.0                 # [listing]
COLL_BFL = 9.0                     # [measured] rear of barrel to focus
COLL_THREAD_LEN = 9.0              # [measured]

# Camera lens: Commonlands CIL161-F2.0-M12ANIR, in the B0332's own holder
CAM_F = 15.6                       # [listing]
CAM_FNUM = 2.0                     # [listing] 7.8 mm entrance pupil: the system stop
CAM_MTTL = 21.3                    # [drawing] +/-0.3
CAM_REAR_TO_IMAGE = 5.3            # [drawing] +/-0.3
CAM_THREAD_LEN = 11.6              # [drawing] +/-0.3
CAM_HEAD_D = 14.0                  # [drawing]
CAM_HEAD_LEN = CAM_MTTL - CAM_REAR_TO_IMAGE - CAM_THREAD_LEN   # 4.4
CAM_EP_DEPTH = 5.0                 # [estimate] entrance pupil behind the front vertex
CAM_CRA_DEG = 17.0                 # [listing] the reason this lens is not the objective

M12_MAJOR = 12.0                   # [listing] all three lenses are M12 x 0.5 (S-mount)
M12_PITCH = 0.5                    # [listing]

# --------------------------------------------------------------------------
# Slit: Thorlabs S50LK (to order)
# --------------------------------------------------------------------------
# Its numbers are from the product page. The drawing file itself (a PDF) was not opened.
SLIT_W = 0.050                     # [listing] 50 +/- 3 um
SLIT_LEN = 10.0                    # [listing]
SLIT_DISC_D = 25.4                 # [listing] 1 inch housing
SLIT_DISC_T = 2.5                  # [listing] 0.10 inch
SLIT_CLEAR_D = 10.5                # [listing] read off the dimension figure on the product page
SLIT_FOIL_DEPTH = 0.6              # [estimate] foil below the engraved face, judged from the product photo

# --------------------------------------------------------------------------
# Flat optics in the collimated beam
# --------------------------------------------------------------------------
FILTER_D = 12.5                    # [drawing] Edmund 54-652, SCHOTT GG-495 (owned)
FILTER_T = 3.0                     # [drawing]
FILTER_CUT_ON_NM = 495.0           # [datasheet] SCHOTT GG495: the glass itself passes half the light here
FILTER_EDGE_TOL_NM = 6.0           # [datasheet] the edge of one filter may sit this far either side of that
# The edge is soft, not a wall. SCHOTT's data sheet gives the glass's own transmission through 3 mm
# (wavelength in nm: fraction), and the share left after the two surface reflections:
FILTER_INTERNAL_T = {470: 1e-5, 480: 2.765e-3, 490: 0.2183, 495: 0.5, 500: 0.7321, 510: 0.9185, 520: 0.9617}   # [datasheet]
FILTER_SURFACES_T = 0.92           # [datasheet] reflection factor
FILTER_LEAK_NM = 485.0             # [design] here a filter with its edge at exactly 495 nm passes about 5% (0.3% at 480 nm,
                                   # 20% at 490 nm). Second-order light is counted from where first-order light of twice this
                                   # wavelength lands, 970 nm: there it is of the order of 1% of the signal (optics/margins.py).
                                   # An individual filter moves that limit by twice its own edge error

GRATING_ORDER = 1                  # [design] the first order is the one that is used
GRATING_PERIOD_UM = 1000.0 / GRATING_LPMM
CART_W = 30.0                      # [design] grating cartridge, across
CART_H = 38.0                      # [design] tall: 33 in the slot plus a 5 mm grip tab
CART_T = 4.0                       # [design] thick
CART_APERTURE_D = 11.6             # [design]
GLASS_GRATING_T = 3.0              # [datasheet] Thorlabs GT13-03 (12.7 mm square), GT25-03 and GTI25-03 (25 mm square)
GLASS_GRATING_TOL = 0.5            # [datasheet] Thorlabs allows this much either way on the sides and on the thickness
# The cartridge for the 25 mm glass grating holds the glass by its ground edges only. The flat face
# lies on a thin floor, the grooved face stays below the rim, and a printed spring presses on one edge.
GLASS25_SIDE = 25.0                # [datasheet] nominal side of the glass
CART_GLASS_FLOOR = 0.4             # [design] floor under the flat face: two printed layers
CART_GLASS_ROOM = 0.2              # [design] room each side of the largest glass
CART_SPRING_T = 1.0                # [design] spring beam, thickness in its bending direction
CART_SPRING_ROOT_Y = -12.5         # [design] where the beam leaves the frame
CART_SPRING_TOOTH_Y = 8.0          # [design] middle of the tooth that touches the glass
CART_SPRING_TOOTH_W = 4.0          # [design] width of the tooth
CART_SPRING_PRELOAD = 0.4          # [design] how far the smallest glass still pushes the tooth back
CART_SPRING_GAP = 0.6              # [design] gap between the beam and the pocket
CART_SPRING_FREE = 0.6             # [design] room left above the beam with the largest glass in
CART_SPRING_LOW = 0.2              # [design] beam and tooth end this far below the rim
CART_GRIP_Z = 7.0                  # [design] finger cut-outs in the side walls reach this far either side of the axis
CART_GRIP_H = 1.6                  # [design] height of the side wall left in a cut-out
CART_DOT = (10.5, 18.8, 2.4, 0.4)  # [design] dimple on the tab: across, up, diameter, depth. The bright spectrum goes to its side

# --------------------------------------------------------------------------
# Optical layout (first order)
# --------------------------------------------------------------------------
SCENE_DIST = 1000.0                # [design] distance the objective is focused at


def center_wavelength_nm(lpmm):
    """[design] The wavelength that lands on the sensor centre, for a grating of this pitch."""
    return 740.0 if lpmm >= 400 else 750.0


CENTER_WAVELENGTH_NM = center_wavelength_nm(GRATING_LPMM)


def diffraction_angle_deg(wavelength_nm, lpmm=None, order=GRATING_ORDER):
    """Angle of the diffracted beam for light arriving along the grating normal."""
    lpmm = GRATING_LPMM if lpmm is None else lpmm
    return math.degrees(math.asin(order * lpmm * 1e-6 * wavelength_nm))


ARM_ANGLE_DEG = diffraction_angle_deg(CENTER_WAVELENGTH_NM)   # camera arm, printed into the base

# --------------------------------------------------------------------------
# Mechanical layout.  X = 0 is the slit foil, the optical axis is Y = 0, Z = 0.
# -X is toward the objective and scan mirror, +X toward the grating. Z is up.
# +Y is the FRONT of the instrument: the scan mirror looks out through a
# window in the front wall. The camera arm leaves the grating toward -Y (back).
# --------------------------------------------------------------------------
AXIS_HEIGHT = 24.0                 # [design] optical axis above the top of the base floor
FLOOR_T = 3.0                      # [design]
WALL_T = 3.0                       # [design]
WALL_TOP = 24.0                    # [design] top of the base walls above the axis
Y_FENCE = 17.0                     # [design] inner face of the front wall: the core block registers on it
Y_BACK = -24.0                     # [design] inner face of the back wall
Z_FLOOR = -AXIS_HEIGHT             # top of the floor
Z_BED = Z_FLOOR - FLOOR_T          # underside of the base

# ---- core block: objective thread + slit seat + collimator thread in one print ----
BLOCK_HALF = 17.0                  # [design] block is 34 wide (Y), bore on the centre line
BLOCK_BOTTOM = -17.0               # [design] block underside (sits on the base pad)
BLOCK_TOP = 15.0                   # [design] block top
BLOCK_CHAMFER = 0.8                # [design] on every outside edge: keeps print bulges off the datum faces
SEPTUM_T = 0.8                     # [design] thin wall across the objective bore, carries the field mask
FIELD_MASK = (5.6, 3.0)            # [design] window in the septum: along the slit (Z), across it (Y)
NOSE_GAP = 2.5                     # [design] room behind the slit disc for the clamp nose and seat ramps
SLOT_HALF_W = SLIT_DISC_D / 2 + 0.7
SEAT_CLEAR = 0.5                   # [design] radial clearance between the disc rim and the V flats
SLOT_FLOOR = -(SLIT_DISC_D / 2 + 2.0)   # bottom of the slit slot
OBJ_SHOULDER_GAP = 1.6             # [design] objective shoulder stands this far in front of the block at infinity focus:
                                   # its travel inward, for a slit foil deeper than estimated and the lens's own tolerances
COLL_SHOULDER_GAP = 2.0            # [design] collimator shoulder stands this far behind the block at focus
COLL_TRAVEL_IN = 2.0               # [design] how far the collimator can screw in past its nominal focus
BAFFLE_BORE_D = 9.0                # [design] plain bore between the slit and the collimator thread
SADDLE = (7.0, 9.0, 8.0)           # [design] finger recess in front of the disc: length (X), half-width (Y), floor (Z)

X_DATUM = -SLIT_FOIL_DEPTH                        # datum face: the disc's engraved face seats here
X_SEPTUM_FRONT = X_DATUM - SEPTUM_T
X_SLOT_REAR = X_DATUM + SLIT_DISC_T + NOSE_GAP   # rear face of the slit slot
X_OBJ_REAR = -OBJ_REAR_TO_IMAGE
X_OBJ_SHOULDER = X_OBJ_REAR - OBJ_THREAD_LEN
X_OBJ_FRONT = -OBJ_MTTL
X_BLOCK_FRONT = X_OBJ_SHOULDER + OBJ_SHOULDER_GAP  # block front face: seats on the base partition
X_COLL_REAR = COLL_BFL
X_COLL_SHOULDER = COLL_BFL + COLL_THREAD_LEN
X_COLL_FRONT = COLL_BFL + COLL_LEN
X_COLL_THREAD_START = X_COLL_REAR - COLL_TRAVEL_IN
X_BLOCK_REAR = X_COLL_SHOULDER - COLL_SHOULDER_GAP

BLOCK_SCREWS = ((-11.0, -12.5), (10.5, 12.5))    # [design] M3 hold-downs (X, Y), heads deep in counterbores
BLOCK_SCREW_LEDGE = 4.0            # [design] plastic under each hold-down screw head
BLOCK_SCREW_CLEAR = 3.8            # [design] hold-down holes: wide, so the three seat faces place the block, not the screws
BLOCK_SIDE_GAP = 1.0               # [design] room between the back of the block and the lid post beside it
X_CLAMP_SCREW = 10.5               # [design] slit clamp screw (M3 into a heat-set insert)
CLAMP_W = 10.0                     # [design] slit clamp width
CLAMP_T = 4.0                      # [design] slit clamp thickness
CLAMP_HEEL = 0.6                   # [design] heel height: the clamp rocks on it

# ---- partition and scan chamber (front-left of the base) ----
X_PARTITION = X_BLOCK_FRONT - WALL_T             # front face of the partition wall
PARTITION_SLOT_W = OBJ_HEAD_D + 1.4              # [design] slot in the partition for the head of the objective: 0.7 mm of room each side.
                                                 # Its bottom is round. It is open to the top, so that the core block goes in
                                                 # with the objective already screwed into it
PARTITION_SLOT_LEAD = 1.0                        # [design] the top of the slot is this much wider each side, at 45 degrees

# Scan mirror: the motor, clamp, mirror and magnet of the previous build, unchanged.
MIRROR = (20.0, 20.0, 3.0)         # [listing] piece cut from the 100 x 100 x 3 mm first-surface sheet
MIRROR_FACE_OFFSET = 7.1           # [old CAD] mirror face to the shaft axis (2.5 + 1.6 + 3.0)
MIRROR_TO_MOTOR_FACE = 17.5        # [old CAD] mirror centre below the motor's mounting face
ROTOR_BOTTOM = -12.5               # [old CAD] bottom of the clamp (magnet face), relative to the mirror centre
ROTOR_HUB = (4.0, 13.0, 8.5, 5.0)  # [old CAD] hub: Z from, Z to, reach behind the shaft, half-width
ROTOR_PAD = (2.0, 8.5)             # [old CAD] mirror pad: thickness, half-width
ROTOR_TAB = (3.0, 11.0, 3.5)       # [old CAD] magnet tab: height, reach behind the shaft, half-width
MAGNET = (5.0, 1.6)                # [measured in the last build] homing magnet, diameter x thickness
MAGNET_R = 8.0                     # [old CAD] magnet centre from the shaft axis, opposite the mirror
POST_DEG = 40.0                    # [old CAD] the magnet is over the post in the scan chamber when the mirror is turned this far
                                   # counter-clockwise (seen from above) from its 45 degree working angle. The hall sensor sat
                                   # on that post until the tenth revision. HOME_DEG, further down, is where it sits now
HALL = (4.1, 3.0, 1.5)             # [datasheet] A3144 body: across the three legs, along them, thickness
HALL_LEG_PITCH = 1.27              # [datasheet] between two legs
HALL_GAP = 1.0                     # [old CAD] magnet face to the face of the wall the sensor sits in (here: the top of its post)
# The sensor is a bare A3144 with three wires soldered to its legs: no circuit board. Up to the ninth
# revision it lay in a pocket in the top of a small post on the floor of the scan chamber, with its legs
# bent down in front of the post. Nobody's fingers reach down there, so since the tenth revision it lies
# in the hall arm (below). The post and the hole for its wires are still in the base, unused, so that a
# base printed before stays good. The values from here to HALL_CABLE_HOLE describe that post.
HALL_POCKET_DEPTH = 1.7            # [design] the pocket is 0.2 mm deeper than the sensor is thick, so its face ends up just below
                                   # the top of the post. The old pocket was 1.7 mm deep as well [old CAD]
HALL_POCKET_SIDE = 0.2             # [design] room each side of the sensor body in its pocket
HALL_POST = (2.0, 2.5)             # [design] plastic behind the closed end of the pocket, and on each side of it
HALL_OVERHANG = 0.3                # [design] the leg end of the sensor body stands this far out over the edge of the post,
                                   # so that the legs can be bent down anywhere from 1.5 mm behind the body
HALL_LEG_BEND = 2.0                # [design] where the legs are bent down, from the body (anything from 1.5 to 3 mm fits)
HALL_LEG_DROP = 4.0                # [design] length of leg below the bend: the wires are soldered to this part
HALL_CABLE_HOLE = (8.0, 3.0, 4.5)  # [design] hole in the back wall for the three wires: toward the partition from the sensor,
                                   # its middle above the floor, diameter. It comes out just past the end of a table ear

MOTOR_BODY = (20.3, 20.3, 28.0)    # [listing] StepperOnline 8HS11-0204S
MOTOR_BOSS = (16.0, 1.5)           # [measured in the last build] the diameter. The height is a guess that nothing rests on: the hole for
                                   # the boss goes right through the motor plate
MOTOR_HOLE_PITCH = 16.0            # [listing] M2
MOTOR_SHAFT_D = 4.0                # [listing]
MOTOR_SHAFT_LEN = 10.0             # [listing]
MOTOR_STEP_DEG = 1.8               # [listing]
MICROSTEPS = 32                    # [old firmware] its default setting `usteps`
SCAN_LINE_STEP = 2                 # [design] microsteps between image lines: the view moves about one slit width
SCAN_HALF_RANGE_DEG = 20.0         # [design] the view swings +/- this; the mirror turns half as far
SCAN_VIEW_STEP_DEG = 2 * MOTOR_STEP_DEG / MICROSTEPS   # one microstep swings the view this far: twice the mirror's turn
SCAN_END_POS = SCAN_LINE_STEP * round(SCAN_HALF_RANGE_DEG / SCAN_VIEW_STEP_DEG / SCAN_LINE_STEP)   # a scan runs from -this to +this
SCAN_LINES = 2 * SCAN_END_POS // SCAN_LINE_STEP + 1    # positions -178, -176 ... +178: both ends count
MOTOR_PLATE_T = 4.0                # [old CAD] same thickness as the old lid's motor pad, so the same M2 screws fit
MOTOR_PLATE_FIT = 0.3              # [design] room between the motor plate and the chamber's walls, all round
PLATE_SEAT_Z = MIRROR_TO_MOTOR_FACE - MOTOR_PLATE_T   # the motor plate rests on pilasters at this height

MIRROR_AXIS_TO_LENS = 10.0         # [design] mirror centre to the front of the objective
X_MIRROR = X_OBJ_FRONT - MIRROR_AXIS_TO_LENS
SHAFT_X = X_MIRROR - MIRROR_FACE_OFFSET / math.sqrt(2)
SHAFT_Y = -MIRROR_FACE_OFFSET / math.sqrt(2)
ROTOR_SWING_R = math.hypot(MIRROR_FACE_OFFSET, MIRROR[0] / 2)   # mirror corners, 12.3 mm
SWING_CLEAR = 1.8                  # [design] clearance around a full turn of the mirror, at the chamber's end wall
X_CHAMBER = SHAFT_X - ROTOR_SWING_R - SWING_CLEAR   # inner face of the chamber's left wall
WINDOW = (24.0, 22.0)              # [design] scan window in the front wall: along X, along Z
PORT_D = 21.0                      # [design] straight-ahead port in the left wall (plugged when the mirror is in)
PILASTER = 6.5                     # [design] an insert in a post sits half of this from each wall the post stands against
                                   # (except the lid post beside the core block: 2.15 mm from the back wall, see BLOCK_SIDE_GAP)
PILASTER_WALL = 1.6                # [design] plastic round an insert on the free sides of its post

_a = math.radians(45.0 - POST_DEG)
HALL_X = SHAFT_X - MAGNET_R * math.sin(_a)        # middle of the pocket in the post (unused since the tenth revision)
HALL_Y = SHAFT_Y - MAGNET_R * math.cos(_a)
HALL_Z = ROTOR_BOTTOM - HALL_GAP                  # top of the post
HALL_FACE_Z = HALL_Z - HALL_POCKET_DEPTH + HALL[2]   # the face of a sensor down on the floor of that pocket: 0.2 mm below

# ---- hall arm: the sensor hangs from the motor plate (tenth revision) ----
# A printed arm carries the sensor. Its flange lies on top of the motor plate, its web hooks into the
# notch in the plate's back edge and runs down along the back wall, and its tray reaches forward under
# the foot of the mirror clamp. The sensor is glued into the tray on the bench. The arm slides onto the
# plate from the back once the clamp is on the shaft, one M3 screw from above holds it, and the scan
# head then goes into the base as one piece.
NOTCH = (3.0, 11.0, 4.5)           # [design] notch in the back edge of the motor plate: from and to along X, counted from the
                                   # middle of the old post, and its depth. As it was before the arm, so the arm fits an old plate's notch
NOTCH_CHAMFER = 0.5                # [design] on the notch's edges at the plate's top face. That face lies on the print bed, and
                                   # the first layer spreads: the chamfer keeps the spread out of the arm's way
HALL_ARM_FIT = 0.4                 # [design] room beside the arm's web in the notch. All of it is on the side away from the
                                   # partition: the arm is pushed forward and toward the partition, into the corner of the notch
HALL_ARM_RELIEF = 0.6              # [design] the web's edge that points into that corner is cut back, so that the rounded
                                   # inside corner of a printed notch does not hold the web off its two faces
HALL_ARM_BACK_GAP = 0.6            # [design] between the arm's back face and the back wall of the chamber
HALL_ARM_FLANGE = (4.0, 7.5, -12.9, 5.9)   # [design] the flange that lies on the plate: thickness, depth from the arm's back
                                   # face (it stops 0.7 mm short of the motor), and its two ends along X from the arm's middle line.
                                   # 4 mm thick, so that an M3 x 8 just fills the nut and an M3 x 10, if one is taken by mistake,
                                   # still ends 1.5 mm from the corner of the mirror (the first arm, 3 mm thick, left it 0.7 mm)
HALL_ARM_SCREW = (-9.1, 4.4)       # [design] the arm's M3 screw: along X from the arm's middle line, and from the arm's back face
HALL_ARM_HOLE = 3.8                # [design] its hole in the flange. Wide, so that the notch decides where the arm sits, not the screw
M3_NUT = (5.5, 2.4)                # [ISO 4032] M3 nut: across flats, thickness
NUT_POCKET = (5.7, 2.6)            # [design] pocket for it in the underside of the motor plate: across flats, depth. The pocket
                                   # faces up on the print bed, and the screw pulls the nut in
HALL_ARM_WEB_W = 10.1              # [design] width of the web below the plate, and of the tray. In the notch the web is as wide
                                   # as the notch lets it be
HALL_ARM_SHIFT = 0.45              # [design] the web below the plate, the tray and the trough lie this far toward the partition
                                   # from the arm's middle line. A trough wide enough for hand-made joints only has room on that
                                   # side: 1.0 mm is left to the post under the plate's back corner, and on the other side the
                                   # 1.4 mm to the old hall post stay as they were. The sensor's pocket stays on the middle line
HALL_ARM_WEB_STEP = 1.5            # [design] the web gets wider this far below the plate
HALL_ARM_GAP = 1.5                 # [design] foot of the mirror clamp to the top of the tray. The post had 1.0 mm: the arm hangs
                                   # from the plate on a 31 mm lever, so it gets half a millimetre more
HALL_ARM_TRAY = (4.5, 7.5, 1.5)    # [design] tray: thickness at its tip, thickness where it leaves the web, and the wall beyond
                                   # the closed end of the sensor's pocket
HALL_ARM_TROUGH = (8.1, 2.8)       # [design] trough behind the pocket, for the three sleeved joints side by side: width, depth.
                                   # Three joints of 2.6 mm lie flat in it, which is what the builder is told a joint may
                                   # measure, and 2.7 mm each is the most it takes. Joints that do not fit side by side ride
                                   # up on one another into the path of the clamp's foot: the first arm's trough, 6.4 mm
                                   # wide, took them only up to 2.1 mm each
HALL_ARM_GROOVE = (5.0, 2.2)       # [design] groove up the back of the web for the three wires: width, depth
HALL_ARM_WINDOW = 3.5              # [design] height of the opening at the foot of the web. The sensor goes through it from the back
# Above the flange the web goes on as a short tower that ends above the rim of the base. A cable tie
# round it presses the three wires into the groove, which is shallow there, and a cap keeps the tie
# from sliding off the top. So a tug on the wires stops at the tie and never reaches the sensor.
HALL_ARM_TIE = (1.5, 3.0, 0.7)     # [design] the tie's place on the tower: it starts this far above the rim of the base, its height
                                   # (a tie 2.5 mm wide), and the depth of the groove under it (wires of 1.0 to 1.5 mm stand proud
                                   # of the groove's edges, so the tie presses on them). The groove keeps its full depth there:
                                   # it is the tower's back that is set forward, so no wire stands out behind the arm's back face
HALL_ARM_CAP = (1.6, 0.8)          # [design] the cap above the tie: thickness, and how far it stands out to the front and the sides
# How the sensor is made for the arm. No printed part depends on these three: the drawings of the
# assembly page and the stand-in that the clearance checks use are made from them.
HALL_LEG_CUT = 6.0                 # [design] the legs stay straight and are cut to this length
HALL_LEG_SPREAD = 2.6              # [design] the two outer legs are bent outward at the body and back parallel where the sleeves
                                   # begin, and run on this far from the middle one: room for three sleeved joints side by side
HALL_JOINT = (2.5, 6.0, 2.6)       # [design] heat-shrink over each soldered joint: it starts this far from the body, its
                                   # length, and how thick the joint is with it. The assembly page tells the builder to leave
                                   # 2.5 to 3 mm of each leg bare and to keep each joint to 2.6 mm: the stand-in is drawn at
                                   # the least of the one and the most of the other
HALL_ARM_X = HALL_X + (NOTCH[0] + HALL_ARM_FIT + NOTCH[1]) / 2   # the arm's middle line: web, groove, trough and sensor are centred on it
SENSOR_X = HALL_ARM_X                                    # middle of the sensor's body: on the circle the magnet travels
SENSOR_Y = SHAFT_Y - math.sqrt(MAGNET_R ** 2 - (SENSOR_X - SHAFT_X) ** 2)
TRAY_TOP_Z = ROTOR_BOTTOM - HALL_ARM_GAP                 # top of the tray
SENSOR_FACE_Z = TRAY_TOP_Z - HALL_POCKET_DEPTH + HALL[2]   # the sensor's face, 0.2 mm below the top of the tray
HALL_ARM_RAMP = max(HALL_ARM_TROUGH[1] - HALL_POCKET_DEPTH,
                    HALL_ARM_TROUGH[0] / 2 + abs(HALL_ARM_SHIFT) - HALL[0] / 2 - HALL_POCKET_SIDE)
                                   # behind the pocket the trough narrows and rises to the pocket's size over this length. So long
                                   # that neither its floor nor a side is steeper than 45 degrees, because on the print bed that
                                   # end of the trough is a roof. The legs are bare there: the sleeves begin behind it
HOME_DEG = 45.0 + math.degrees(math.asin((SENSOR_X - SHAFT_X) / MAGNET_R))   # the magnet is over the sensor when the mirror is
                                   # turned this far counter-clockwise (seen from above) from its 45 degree working angle
HOME_POS = -round(HOME_DEG / (MOTOR_STEP_DEG / MICROSTEPS))   # the firmware's `home_pos` for it, in microsteps (its default,
                                   # -711, was for the post)

# ---- grating wall (part of the base): filter slot, baffle, cartridge slot ----
GWALL_GAP = 3.0                    # [design] collimator front to the wall (room if its back focus is longer)
GWALL_SKIN = 1.2                   # [design] plastic in front of the filter slot
FILTER_SLOT_W = FILTER_T + 0.7     # [design] loose on purpose: glass filters vary a few tenths in thickness,
                                   # and a plate that leans in parallel light changes nothing
GWALL_SEPTUM = 1.0                 # [design] plastic between the filter slot and the cartridge slot
CART_SLOT_W = CART_T + 0.4
GWALL_REAR_SKIN = 1.0              # [design] plastic behind the cartridge slot
GWALL_TOP = 16.0                   # [design] top of the grating wall above the axis
BAFFLE_D = 11.6                    # [design] aperture between the filter and the grating: the filter overlaps it all round
GWALL_FRONT_D = 12.2               # [design] opening in front of the filter: wider than the hole behind the filter
CART_BOTTOM = -17.0                # [design] floor of the cartridge slot

X_GWALL_FRONT = X_COLL_FRONT + GWALL_GAP
X_FILTER_SLOT = X_GWALL_FRONT + GWALL_SKIN
X_CART_SLOT = X_FILTER_SLOT + FILTER_SLOT_W + GWALL_SEPTUM
X_GRATING = X_CART_SLOT + 0.2 + CART_T           # ruled surface: rear face of the cartridge
X_GWALL_REAR = X_CART_SLOT + CART_SLOT_W + GWALL_REAR_SKIN

# ---- camera arm: starts at the grating centre, leaves at ARM_ANGLE toward -Y ----
# u runs along the arm from the grating, v is sideways (horizontal), w is up.
CAM_LENS_STANDOFF = 6.0            # [design] grating to the front of the camera lens
ARM_TO_SENSOR = CAM_LENS_STANDOFF + CAM_MTTL
ARM_TO_PCB = ARM_TO_SENSOR + CAM_SENSOR_ABOVE_PCB
CAM_STANDOFF_H = 3.0               # [design] PCB face above the camera plate
CAM_PLATE_T = 3.0                  # [design]
CAM_PLATE = (60.0, 45.0)           # [design] camera plate: sideways, tall
U_PLATE = ARM_TO_PCB - CAM_STANDOFF_H - CAM_PLATE_T      # camera wall outer face = plate seat
U_WALL = U_PLATE - WALL_T                                # camera wall inner face
CAM_WALL_OPENING_D = 21.5          # [design] the square lens holder passes through with room to float
CAM_PLATE_HOLE_D = 19.5            # [design] hole in the camera plate for the holder (18.4 across corners)
CAM_CLAMP_V = 24.5                 # [design] plate clamp screws sit this far either side of the axis (room for washers)
CAM_CLOCKING_DEG = 4.5             # [design] rotation range of the camera plate, each way
CAM_SLOT_W = 4.0                   # [design] clamp slot width: the plate floats 0.5 mm each way on M3 screws
V_WALL_NEG = -31.0                 # [design] inner face of the arm compartment's back wall
V_FLANGE = 31.0                    # [design] the camera wall runs out to here on the front side
REST_U = (8.0, 10.2)               # [design] lens rest ring, supports the head of the camera lens
REST_BORE_D = CAM_HEAD_D + 0.5     # [design] 0.25 mm of room each side: this hole prints on its side
REST_OD = 20.0                     # [design]

# --------------------------------------------------------------------------
# Printing allowances (tune with the fit-test coupon)
# --------------------------------------------------------------------------
THREAD_CLEARANCE = float(os.environ.get("HSI_THREAD_CLEARANCE", "0.30"))  # added to the M12 diameter
INSERT_M3_HOLE = 4.5               # [listing] hole for the M3 heat-set inserts on hand (6 mm long, 5.0 knurl)
INSERT_M3_DEPTH = 7.0              # [design] 1 mm deeper than the insert
INSERT_M2_HOLE = 2.85              # [listing] M2 inserts (4 mm long, 3.0 knurl)
INSERT_M2_DEPTH = 5.0              # [design] 1 mm deeper than the insert
M3_CLEAR = 3.4                     # [design]
M3_HEAD_D = 6.6                    # [design] counterbore for an M3 socket head (5.5 mm): the head floats further than the
                                   # shank does in BLOCK_SCREW_CLEAR, so the shank's 0.4 mm is the float there is
M2_CLEAR = 2.4                     # [old CAD] as in the old lid's motor pad
M2_HEAD = (4.2, 2.2)               # [old CAD] counterbore for an M2 socket head: diameter, depth
LID_T = 2.4                        # [design]
LID_LIP = (1.2, 3.0, 0.3)          # [design] lip under the lid: thickness, depth, clearance to the walls
# The lid's key closes the slot in the partition above the objective. A tongue fills the slot, and behind the
# partition a skirt, wider than the slot, reaches down to just above the core block.
LID_KEY_SIDE = 0.4                 # [design] room each side of the tongue in the slot: more than the lip has, so the lip places the lid
LID_KEY_FACE = 0.5                 # [design] room between the tongue and the front face of the core block (the lid shifts 0.3 mm on its lip)
LID_KEY_OVER_LENS = 1.5            # [design] the tongue ends this far above the head of the objective
LID_KEY_OVER_BLOCK = 0.6           # [design] room between the top of the core block and the skirt: the lid rests on the walls, never on the block.
                                   # This room and LID_KEY_SIDE leave a straight channel beside each edge of the tongue (cad/README.md)
LID_KEY_SKIRT = (3.0, 4.0)         # [design] the skirt: its thickness, and how far it reaches past each side of the slot


def arm_vectors(theta_deg=None):
    """Unit vectors (in X, Y) along the camera arm and across it."""
    t = math.radians(ARM_ANGLE_DEG if theta_deg is None else theta_deg)
    return (math.cos(t), -math.sin(t)), (math.sin(t), math.cos(t))


def arm_point(u, v):
    """X, Y of a point given in camera-arm coordinates."""
    d, p = arm_vectors()
    return (X_GRATING + u * d[0] + v * p[0], u * d[1] + v * p[1])


def summary():
    """Plain dict of the headline layout numbers, for scripts and docs."""
    return {
        "grating_lpmm": GRATING_LPMM,
        "center_wavelength_nm": CENTER_WAVELENGTH_NM,
        "arm_angle_deg": round(ARM_ANGLE_DEG, 3),
        "x_chamber": round(X_CHAMBER, 2),
        "shaft_xy": (round(SHAFT_X, 2), round(SHAFT_Y, 2)),
        "x_mirror": round(X_MIRROR, 2),
        "old_hall_post_xyz": (round(HALL_X, 2), round(HALL_Y, 2), round(HALL_Z, 2)),
        "hall_sensor_xyz": (round(SENSOR_X, 2), round(SENSOR_Y, 2), round(SENSOR_FACE_Z, 2)),
        "home_deg": round(HOME_DEG, 2),
        "home_pos_microsteps": HOME_POS,
        "x_partition": round(X_PARTITION, 2),
        "x_block": (round(X_BLOCK_FRONT, 2), round(X_BLOCK_REAR, 2)),
        "x_septum_datum_slotrear": (round(X_SEPTUM_FRONT, 2), round(X_DATUM, 2), round(X_SLOT_REAR, 2)),
        "x_coll": (round(X_COLL_REAR, 2), round(X_COLL_SHOULDER, 2), round(X_COLL_FRONT, 2)),
        "x_gwall": (round(X_GWALL_FRONT, 2), round(X_GWALL_REAR, 2)),
        "x_filter_slot": round(X_FILTER_SLOT, 2),
        "x_cart_slot": round(X_CART_SLOT, 2),
        "x_grating": round(X_GRATING, 2),
        "u_wall": round(U_WALL, 2),
        "u_plate": round(U_PLATE, 2),
        "arm_to_sensor": round(ARM_TO_SENSOR, 2),
        "plate_seat_z": round(PLATE_SEAT_Z, 2),
    }


if __name__ == "__main__":
    for k, v in summary().items():
        print(f"{k:26s} {v}")
