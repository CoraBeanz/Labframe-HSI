"""Stand-ins for the bought parts, at their nominal positions. They are used
for the clearance checks and the pictures, and are not printed. Lens threads
are drawn at their minor diameter so they do not register as a clash with the
printed thread crests."""
from common import P, box, cut, cyl_x, fuse, to_arm

THREAD_MINOR_R = 5.7


def objective():
    return fuse([cyl_x(P.X_OBJ_FRONT, P.X_OBJ_SHOULDER, P.OBJ_HEAD_D / 2),
                 cyl_x(P.X_OBJ_SHOULDER - 0.01, P.X_OBJ_REAR, THREAD_MINOR_R)])


def collimator():
    return fuse([cyl_x(P.X_COLL_REAR, P.X_COLL_SHOULDER + 0.01, THREAD_MINOR_R),
                 cyl_x(P.X_COLL_SHOULDER, P.X_COLL_FRONT, P.COLL_HEAD_D / 2)])


def slit_disc():
    disc = cyl_x(P.X_DATUM, P.X_DATUM + P.SLIT_DISC_T, P.SLIT_DISC_D / 2)
    return cut(disc, [cyl_x(P.X_DATUM - 1, 0.0, P.SLIT_CLEAR_D / 2),
                      box(-1, P.X_DATUM + P.SLIT_DISC_T + 1, -0.15, 0.15, -P.SLIT_LEN / 2, P.SLIT_LEN / 2),
                      cyl_x(0.3, P.X_DATUM + P.SLIT_DISC_T + 1, P.SLIT_CLEAR_D / 2 - 1.0)])


def long_pass_filter():
    x = P.X_FILTER_SLOT + (P.FILTER_SLOT_W - P.FILTER_T) / 2
    return cyl_x(x, x + P.FILTER_T, P.FILTER_D / 2)


def camera_lens():
    u_rear = P.ARM_TO_SENSOR - P.CAM_REAR_TO_IMAGE
    u_sh = u_rear - P.CAM_THREAD_LEN
    return to_arm(fuse([cyl_x(P.CAM_LENS_STANDOFF, u_sh + 0.01, P.CAM_HEAD_D / 2),
                        cyl_x(u_sh, u_rear, THREAD_MINOR_R)]))


def camera_board():
    """Arducam B0332: board, lens holder and sensor."""
    u = P.ARM_TO_PCB
    hb = P.CAM_BOARD / 2
    hh = P.CAM_HOLDER_W / 2
    pcb = box(u, u + P.CAM_PCB_T, -hb, hb, -hb, hb)
    holder = cut(box(u - P.CAM_HOLDER_H, u, -hh, hh, -hh, hh), [cyl_x(u - P.CAM_HOLDER_H - 1, u + 0.01, 5.9)])
    sensor = box(u - P.CAM_SENSOR_ABOVE_PCB, u, -P.SENSOR_W / 2 - 0.6, P.SENSOR_W / 2 + 0.6,
                 -P.SENSOR_H / 2 - 0.6, P.SENSOR_H / 2 + 0.6)
    return to_arm(fuse([pcb, holder, sensor]))
