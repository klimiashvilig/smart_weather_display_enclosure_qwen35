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


def add_internals(shape):
    """Fuse the 4 PCB bosses and the 2 locating pins onto the tray in ONE
    fuse_all call, then cut the 4 cover-screw pilot holes in ONE cut_all
    call."""
    corners = [(sx, sy) for sx in (-1, 1) for sy in (-1, 1)]
    pin_corners = [(-1, 1), (1, -1)]
    added = []
    for sx, sy in corners:
        added.append(cyl(BOSS_D, (sx * HOLE_X, sy * HOLE_Y, PLATE_T),
                         (sx * HOLE_X, sy * HOLE_Y, Z_PCB_F)))
    for sx, sy in pin_corners:
        added.append(cyl(PIN_D, (sx * HOLE_X, sy * HOLE_Y, PLATE_T),
                         (sx * HOLE_X, sy * HOLE_Y, PIN_TOP_Z)))
    shape = fuse_all([shape] + added)
    pilots = [cyl(SCR_PILOT, (sx * SCR_X, sy * SCR_Y, Z_SPLIT - SCR_DEPTH),
                  (sx * SCR_X, sy * SCR_Y, Z_SPLIT + OVERSHOOT))
              for sx, sy in corners]
    return cut_all(shape, pilots)


def add_ports(shape):
    """Cut the button bores and counterbores (right wall), the USB-C throat
    and funnel (left wall) and the bottom vent slots, in ONE cut_all call."""
    tools = []
    for y in BTN_Y:
        tools.append(cyl(BTN_D, (CAV_W / 2 - OVERSHOOT, y, MID_Z),
                         (OUT_W / 2 + OVERSHOOT, y, MID_Z)))
        tools.append(cyl(BTN_CB_D, (OUT_W / 2 - BTN_CB_DEPTH, y, MID_Z),
                         (OUT_W / 2 + OVERSHOOT, y, MID_Z)))
    tools.append(block(-OUT_W / 2 - OVERSHOOT, -CAV_W / 2 + OVERSHOOT,
                       USB_Y - USB_THRU[0] / 2, USB_Y + USB_THRU[0] / 2,
                       MID_Z - USB_THRU[1] / 2, MID_Z + USB_THRU[1] / 2))
    tools.append(block(-OUT_W / 2 - OVERSHOOT, -OUT_W / 2 + USB_FUNNEL[2],
                       USB_Y - USB_FUNNEL[0] / 2, USB_Y + USB_FUNNEL[0] / 2,
                       MID_Z - USB_FUNNEL[1] / 2, MID_Z + USB_FUNNEL[1] / 2))
    for i in range(VENT_N):
        vx = VENT_X + (i - (VENT_N - 1) / 2) * VENT_PITCH
        tools.append(block(vx - VENT_W / 2, vx + VENT_W / 2,
                           -OUT_H / 2 - OVERSHOOT, -CAV_H / 2 + OVERSHOOT,
                           VENT_Z0, VENT_Z0 + VENT_L))
    return cut_all(shape, tools)


def apply_chamfers(shape):
    """Chamfer the outer outline loop (EDGE_CH) at the front face (Z = 0)
    and at the rim (Z = Z_SPLIT) in ONE chamfer_edges call. Window and
    cavity edges are untouched."""
    def pick(e):
        b = e.BoundBox
        at_front = abs(b.ZMin) < 1e-6 and abs(b.ZMax) < 1e-6
        at_rim = abs(b.ZMin - Z_SPLIT) < 1e-6 and abs(b.ZMax - Z_SPLIT) < 1e-6
        if not (at_front or at_rim):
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


def build_frame():
    return apply_chamfers(add_ports(add_internals(apply_window(frame_body()))))
