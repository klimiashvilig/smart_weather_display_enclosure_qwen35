# Hinge ears (P2 task): one per side, mirrored in X; foot on the cover rear
# face, lug rising in Z, pivot hole along X, insert holes in the foot.
# Coordinates: X right, Y up, Z toward the back; front face at Z = 0.
import os, sys
sys.path.insert(0, os.getcwd())
from cad.params import *
from cad.helpers import *
import Part
import math
from FreeCAD import Vector

OVERSHOOT = 1.0


def _hex_pocket(side):
    """Hexagonal nut pocket as an extruded prism along X, for the left ear
    (side = -1): across-flats EAR_NUT_AF, depth EAR_NUT_DEPTH, axis at
    (Y = 0, Z = PIV_Z), measured inward from the lug's outer face. Two
    opposite flats are perpendicular to Z; two corners point along +Y and
    -Y. Circumradius = across-flats / sqrt(3)."""
    x_face = side * (EAR_GAP / 2 + LUG_T)
    radius = EAR_NUT_AF / math.sqrt(3)
    pts = [Vector(x_face + side * OVERSHOOT,
                  radius * math.cos(k * 2 * math.pi / 6),
                  PIV_Z + radius * math.sin(k * 2 * math.pi / 6))
           for k in range(6)]
    pts.append(pts[0])
    face = Part.Face(Part.makePolygon(pts))
    return face.extrude(Vector(-side * (EAR_NUT_DEPTH + OVERSHOOT), 0, 0))


def build_ear(side):
    """side = 1: right ear with a bolt-head counterbore on the lug's outer
    face. side = -1: left ear, the mirror image of the right ear's basic
    shape, with a hexagonal nut pocket instead of the counterbore."""
    x_in = EAR_GAP / 2
    x_out = x_in + LUG_T
    z_foot = D_TOTAL + EAR_FOOT_T
    foot = block(x_in, x_in + EAR_FOOT_W, -LUG_Y / 2, LUG_Y / 2, D_TOTAL, z_foot)
    lug = block(x_in, x_out, -LUG_Y / 2, LUG_Y / 2, z_foot, z_foot + LUG_H)
    shape = fuse_all([foot, lug])
    tools = [cyl(PIV_D, (x_in - OVERSHOOT, 0, PIV_Z), (x_out + OVERSHOOT, 0, PIV_Z))]
    for sy in (-1, 1):
        tools.append(cyl(EAR_INSERT_D, (EAR_SCR_X, sy * EAR_SCR_Y, D_TOTAL - OVERSHOOT),
                         (EAR_SCR_X, sy * EAR_SCR_Y, D_TOTAL + EAR_INSERT_DEPTH)))
    shape = cut_all(shape, tools)
    if side == -1:
        shape = shape.mirror(Vector(0, 0, 0), Vector(1, 0, 0))
        return cut_all(shape, [_hex_pocket(side)])
    return cut_all(shape, [cyl(EAR_CB_D, (x_out - EAR_CB_DEPTH, 0, PIV_Z),
                               (x_out + OVERSHOOT, 0, PIV_Z))])
