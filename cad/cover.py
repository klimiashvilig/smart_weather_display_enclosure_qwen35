# Rear cover (P2): plate with plug ring and PCB posts, holes and chamfers.
# Coordinates: X right, Y up, Z toward the back; front face at Z = 0, centred on X = 0, Y = 0.
# The cover occupies Z from Z_SPLIT to D_TOTAL; its posts and plug ring reach toward the front.
import os, sys
sys.path.insert(0, os.getcwd())
from cad.params import *
from cad.helpers import *

OVERSHOOT = 1.0


def cover_body():
    """ONE solid: plate, plug ring on its front face and 4 PCB posts, fused
    in ONE fuse_all call. Ring and posts overlap into the plate (OVERSHOOT)
    so the fuse is clean."""
    plate = rbox(OUT_W, OUT_H, Z_SPLIT, D_TOTAL, OUT_R)
    ring_w = CAV_W - 2 * PLUG_CLR
    ring_h = CAV_H - 2 * PLUG_CLR
    ring_r = CAV_R - PLUG_CLR
    outer = rbox(ring_w, ring_h, Z_SPLIT - PLUG_H, Z_SPLIT + OVERSHOOT, ring_r)
    inner = rbox(ring_w - 2 * PLUG_WALL, ring_h - 2 * PLUG_WALL,
                 Z_SPLIT - PLUG_H - OVERSHOOT, Z_SPLIT + OVERSHOOT + OVERSHOOT,
                 ring_r - PLUG_WALL)
    ring = cut_all(outer, [inner])
    corners = [(sx, sy) for sx in (-1, 1) for sy in (-1, 1)]
    posts = [cyl(POST_D, (sx * HOLE_X, sy * HOLE_Y, Z_SPLIT - POST_L),
                 (sx * HOLE_X, sy * HOLE_Y, Z_SPLIT + OVERSHOOT))
             for sx, sy in corners]
    return fuse_all([plate, ring] + posts)


def cover_holes(shape):
    """Cut the post recesses, the cover-screw holes with counterbores and
    the ear-screw holes, in ONE cut_all call."""
    tools = []
    corners = [(sx, sy) for sx in (-1, 1) for sy in (-1, 1)]
    for sx, sy in corners:
        tools.append(cyl(POST_RECESS_D,
                         (sx * HOLE_X, sy * HOLE_Y, Z_SPLIT - POST_L),
                         (sx * HOLE_X, sy * HOLE_Y, Z_SPLIT - POST_L + POST_RECESS_L)))
    for sx, sy in corners:
        tools.append(cyl(COV_SCR_CLR,
                         (sx * SCR_X, sy * SCR_Y, Z_SPLIT - OVERSHOOT),
                         (sx * SCR_X, sy * SCR_Y, D_TOTAL + OVERSHOOT)))
        tools.append(cyl(COV_SCR_CB_D,
                         (sx * SCR_X, sy * SCR_Y, D_TOTAL - COV_SCR_CB_H),
                         (sx * SCR_X, sy * SCR_Y, D_TOTAL + OVERSHOOT)))
    for sx, sy in corners:
        tools.append(cyl(COV_SCR_CLR,
                         (sx * EAR_SCR_X, sy * EAR_SCR_Y, Z_SPLIT - OVERSHOOT),
                         (sx * EAR_SCR_X, sy * EAR_SCR_Y, D_TOTAL + OVERSHOOT)))
    return cut_all(shape, tools)


def cover_chamfers(shape):
    """Chamfer the outer outline loop (EDGE_CH) at the rear face (Z = D_TOTAL)
    and at the seam face (Z = Z_SPLIT) in ONE chamfer_edges call. Ring and
    holes are untouched."""
    def pick(e):
        b = e.BoundBox
        at_rear = abs(b.ZMin - D_TOTAL) < 1e-6 and abs(b.ZMax - D_TOTAL) < 1e-6
        at_seam = abs(b.ZMin - Z_SPLIT) < 1e-6 and abs(b.ZMax - Z_SPLIT) < 1e-6
        if not (at_rear or at_seam):
            return False
        c = e.CenterOfMass
        if abs(abs(c.x) - OUT_W / 2) < 1e-6 or abs(abs(c.y) - OUT_H / 2) < 1e-6:
            return True
        try:
            radius = e.Curve.Radius
        except Exception:
            return False
        return abs(radius - OUT_R) < 1e-6
    return chamfer_edges(shape, EDGE_CH, pick)


def build_cover():
    return cover_chamfers(cover_holes(cover_body()))
