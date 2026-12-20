# Front frame (P1): tray body plus the through-window with a 45 deg bevel.
# Coordinates: X right, Y up, Z toward the back; front face at Z = 0, centred on X = 0, Y = 0.
import os, sys
sys.path.insert(0, os.getcwd())
from cad.params import *
from cad.helpers import *
import Part

OVERSHOOT = 1.0


def _outer_wire(w, h, r, z, cx, cy):
    """Outer wire of a rounded rectangle w x h (radius r, centre cx/cy) in the
    plane Z = z. Built from a 1 mm thin rbox so both loft outlines have the
    same number of edges."""
    slab = rbox(w, h, z, z + 1, r, cx, cy)
    for face in slab.Faces:
        b = face.BoundBox
        if abs(b.ZMin - z) < 1e-6 and abs(b.ZMax - z) < 1e-6:
            return face.OuterWire
    raise RuntimeError("_outer_wire: no face in plane Z = %g" % z)


def frame_body():
    """Tray: rounded outer prism minus the cavity, cut in ONE cut_all call."""
    outer = rbox(OUT_W, OUT_H, 0, Z_SPLIT, OUT_R)
    cavity = rbox(CAV_W, CAV_H, PLATE_T, Z_SPLIT + OVERSHOOT, CAV_R)
    return cut_all(outer, [cavity])


def apply_window(shape):
    """Cut the through-window (rounded land + 45 deg bevel loft) out of the
    front plate, centred at X = 0, Y = AA_CY, in ONE cut_all call."""
    grow = WIN_BEVEL + OVERSHOOT
    land = rbox(WIN_W, WIN_H, WIN_BEVEL, PLATE_T + OVERSHOOT, WIN_R, 0, AA_CY)
    front = _outer_wire(WIN_W + 2 * grow, WIN_H + 2 * grow, WIN_R + grow,
                        -OVERSHOOT, 0, AA_CY)
    back = _outer_wire(WIN_W, WIN_H, WIN_R, WIN_BEVEL, 0, AA_CY)
    bevel = Part.makeLoft([front, back], True, True)
    return cut_all(shape, [land, bevel])


def build_frame():
    return apply_window(frame_body())
