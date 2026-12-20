import os, sys
sys.path.insert(0, os.getcwd())   # run from the project root
from cad.params import *
from cad.helpers import *
from cad.frame import frame_body, apply_window, add_internals, add_ports, apply_chamfers, build_frame
from cad.cover import cover_body, cover_holes, cover_chamfers, build_cover
from cad.ear import build_ear
import math
from FreeCAD import Vector

fails = []

def check(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok or not detail else "  -> " + detail))
    if not ok:
        fails.append(name)

def near(a, b, tol):
    return abs(a - b) <= tol

def stage_ok(label, s, volume):
    b = s.BoundBox
    got = (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)
    want = (-OUT_W / 2, -OUT_H / 2, 0, OUT_W / 2, OUT_H / 2, Z_SPLIT)
    check(label + ": one valid solid", s.isValid() and len(s.Solids) == 1)
    check(label + ": bounding box unchanged", all(near(g, e, 0.01) for g, e in zip(got, want)), str(tuple(round(v, 3) for v in got)))
    check(label + ": volume", near(s.Volume, volume, 1.0), "got %.3f, want %.3f" % (s.Volume, volume))

def probe(s, label, x, y, z, want_material):
    got = s.isInside(Vector(x, y, z), 1e-6, True)
    check("probe: " + label, got == want_material, "point (%.2f, %.2f, %.2f) is %s, expected %s" % (
        x, y, z, "material" if got else "empty", "material" if want_material else "empty"))

s1 = add_internals(apply_window(frame_body()))
stage_ok("internals", s1, 28015.931)
s2 = add_ports(s1)
stage_ok("ports", s2, 27061.405)
s3 = apply_chamfers(s2)
stage_ok("chamfers", s3, 26964.000)
b = build_frame()
check("build_frame equals the chained stages", near(b.Volume, s3.Volume, 0.01), "%.3f vs %.3f" % (b.Volume, s3.Volume))

# ---------------- internals ----------------
corners = [(sx, sy) for sx in (-1, 1) for sy in (-1, 1)]
pin_corners = [(-1, 1), (1, -1)]
for sx, sy in corners:
    cx, cy = sx * HOLE_X, sy * HOLE_Y
    tag = "(%+d,%+d)" % (sx, sy)
    probe(s1, "boss %s solid" % tag, cx, cy, PLATE_T + 0.8, True)
    probe(s1, "boss %s radius: inside" % tag, cx - sx * (BOSS_D / 2 - 0.1), cy, PLATE_T + 0.8, True)
    probe(s1, "boss %s radius: outside" % tag, cx - sx * (BOSS_D / 2 + 0.1), cy, PLATE_T + 0.8, False)
    probe(s1, "boss %s top surface: below" % tag, cx - sx * 2.5, cy, Z_PCB_F - 0.1, True)
    probe(s1, "boss %s top surface: above" % tag, cx - sx * 2.5, cy, Z_PCB_F + 0.1, False)
    has_pin = (sx, sy) in pin_corners
    probe(s1, "pin %s %s" % (tag, "present" if has_pin else "absent"), cx, cy, Z_PCB_F + 0.3, has_pin)
for sx, sy in pin_corners:
    cx, cy = sx * HOLE_X, sy * HOLE_Y
    tag = "(%+d,%+d)" % (sx, sy)
    probe(s1, "pin %s top: below" % tag, cx, cy, PIN_TOP_Z - 0.1, True)
    probe(s1, "pin %s top: above" % tag, cx, cy, PIN_TOP_Z + 0.1, False)
    probe(s1, "pin %s radius: inside" % tag, cx + PIN_D / 2 - 0.1, cy, Z_PCB_F + 0.8, True)
    probe(s1, "pin %s radius: outside" % tag, cx + PIN_D / 2 + 0.1, cy, Z_PCB_F + 0.8, False)
for sx, sy in corners:
    x, y = sx * SCR_X, sy * SCR_Y
    tag = "(%+d,%+d)" % (sx, sy)
    probe(s1, "pilot %s open near the rim" % tag, x, y, Z_SPLIT - 1.0, False)
    probe(s1, "pilot %s open at depth" % tag, x, y, Z_SPLIT - SCR_DEPTH + 0.2, False)
    probe(s1, "pilot %s closed below its bottom" % tag, x, y, Z_SPLIT - SCR_DEPTH - 0.3, True)
    probe(s1, "pilot %s radius: inside" % tag, x + SCR_PILOT / 2 - 0.1, y, 9.0, False)
    probe(s1, "pilot %s radius: outside" % tag, x + SCR_PILOT / 2 + 0.1, y, 9.0, True)
    probe(s1, "pilot %s not drilled from the front" % tag, x, y, 1.0, True)

# ---------------- ports ----------------
xr, xl = OUT_W / 2, -OUT_W / 2
for y in BTN_Y:
    tag = "y=%+.0f" % y
    probe(s2, "button %s bore open" % tag, xr - 3.0, y, MID_Z, False)
    probe(s2, "button %s bore radius: inside" % tag, xr - 3.0, y + BTN_D / 2 - 0.1, MID_Z, False)
    probe(s2, "button %s bore radius: outside" % tag, xr - 3.0, y + BTN_D / 2 + 0.1, MID_Z, True)
    probe(s2, "button %s counterbore open" % tag, xr - BTN_CB_DEPTH / 2, y + BTN_CB_D / 2 - 0.2, MID_Z, False)
    probe(s2, "button %s counterbore not deeper than spec" % tag, xr - BTN_CB_DEPTH - 0.4, y + BTN_CB_D / 2 - 0.2, MID_Z, True)
    probe(s2, "button %s counterbore radius: outside" % tag, xr - BTN_CB_DEPTH / 2, y + BTN_CB_D / 2 + 0.2, MID_Z, True)
probe(s2, "wall between buttons is solid", xr - 3.0, (BTN_Y[0] + BTN_Y[1]) / 2.0, MID_Z, True)
probe(s2, "no button bore in the left wall", xl + 3.0, BTN_Y[0], MID_Z, True)
probe(s2, "USB throat open", xl + 5.5, USB_Y, MID_Z, False)
probe(s2, "USB throat width: inside", xl + 5.5, USB_Y + USB_THRU[0] / 2 - 0.2, MID_Z, False)
probe(s2, "USB throat width: outside", xl + 5.5, USB_Y + USB_THRU[0] / 2 + 0.2, MID_Z, True)
probe(s2, "USB throat height: inside", xl + 5.5, USB_Y, MID_Z + USB_THRU[1] / 2 - 0.2, False)
probe(s2, "USB throat height: outside", xl + 5.5, USB_Y, MID_Z + USB_THRU[1] / 2 + 0.2, True)
probe(s2, "USB funnel width: inside", xl + 1.0, USB_Y - USB_FUNNEL[0] / 2 + 0.2, MID_Z, False)
probe(s2, "USB funnel width: outside", xl + 1.0, USB_Y - USB_FUNNEL[0] / 2 - 0.2, MID_Z, True)
probe(s2, "USB funnel height: inside", xl + 1.0, USB_Y, MID_Z - USB_FUNNEL[1] / 2 + 0.2, False)
probe(s2, "USB funnel height: outside", xl + 1.0, USB_Y, MID_Z - USB_FUNNEL[1] / 2 - 0.2, True)
probe(s2, "USB funnel depth: inside", xl + USB_FUNNEL[2] - 0.3, USB_Y + USB_FUNNEL[0] / 2 - 0.5, MID_Z, False)
probe(s2, "USB funnel depth: beyond", xl + USB_FUNNEL[2] + 0.3, USB_Y + USB_FUNNEL[0] / 2 - 0.5, MID_Z, True)
probe(s2, "no USB opening in the right wall", xr - 5.5, USB_Y, MID_Z, True)
for i in range(VENT_N):
    vx = VENT_X + (i - (VENT_N - 1) / 2.0) * VENT_PITCH
    tag = "x=%.1f" % vx
    ymid = -OUT_H / 2 + 1.0
    probe(s2, "vent %s open" % tag, vx, ymid, VENT_Z0 + VENT_L / 2, False)
    probe(s2, "vent %s open at outer face" % tag, vx, -OUT_H / 2 + 0.1, VENT_Z0 + VENT_L / 2, False)
    probe(s2, "vent %s open at cavity side" % tag, vx, -CAV_H / 2 - 0.1, VENT_Z0 + VENT_L / 2, False)
    probe(s2, "vent %s width: outside" % tag, vx + VENT_W / 2 + 0.2, ymid, VENT_Z0 + VENT_L / 2, True)
    probe(s2, "vent %s lower end" % tag, vx, ymid, VENT_Z0 - 0.3, True)
    probe(s2, "vent %s upper end" % tag, vx, ymid, VENT_Z0 + VENT_L + 0.3, True)
probe(s2, "no vent left of the first slot", VENT_X - 1.5 * VENT_PITCH - VENT_PITCH, -OUT_H / 2 + 1.0, VENT_Z0 + VENT_L / 2, True)
probe(s2, "no vent right of the last slot", VENT_X + 1.5 * VENT_PITCH + VENT_PITCH, -OUT_H / 2 + 1.0, VENT_Z0 + VENT_L / 2, True)
probe(s2, "no vent in the top wall", VENT_X, OUT_H / 2 - 1.0, VENT_Z0 + VENT_L / 2, True)


# ---------------- frame chamfers ----------------
probe(s3, "front edge chamfered (right)", OUT_W / 2 - 0.2, 0, 0.1, False)
probe(s3, "front edge not over-chamfered (right)", OUT_W / 2 - 0.6, 0, 0.1, True)
probe(s3, "front edge chamfered (top)", 0, OUT_H / 2 - 0.2, 0.1, False)
probe(s3, "front edge not over-chamfered (top)", 0, OUT_H / 2 - 0.6, 0.1, True)
probe(s3, "rim outer edge chamfered (right)", OUT_W / 2 - 0.2, 0, Z_SPLIT - 0.1, False)
probe(s3, "rim outer edge not over-chamfered", OUT_W / 2 - 0.6, 0, Z_SPLIT - 0.1, True)
probe(s3, "rim outer edge chamfered (left)", -OUT_W / 2 + 0.2, 0, Z_SPLIT - 0.1, False)
probe(s3, "cavity rim edge is NOT chamfered", CAV_W / 2 + 0.2, 0, Z_SPLIT - 0.05, True)
probe(s3, "window front edge is NOT chamfered", WIN_W / 2 + WIN_BEVEL + 0.2, AA_CY, 0.05, True)

# ---------------- rear cover ----------------
cv = build_cover()
b = cv.BoundBox
got = (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)
want = (-OUT_W / 2, -OUT_H / 2, Z_SPLIT - POST_L, OUT_W / 2, OUT_H / 2, D_TOTAL)
check("cover: one valid solid", cv.isValid() and len(cv.Solids) == 1)
check("cover: bounding box", all(near(g, e, 0.01) for g, e in zip(got, want)), str(tuple(round(v, 3) for v in got)))
check("cover: volume", near(cv.Volume, 21634.403, 1.0), "got %.3f, want 21634.403" % cv.Volume)
cv_stage = cover_chamfers(cover_holes(cover_body()))
check("cover: build_cover equals the chained stages", near(cv.Volume, cv_stage.Volume, 0.01))

rw, rh = (CAV_W - 2 * PLUG_CLR) / 2.0, (CAV_H - 2 * PLUG_CLR) / 2.0
probe(cv, "plate is solid", 0, 0, Z_SPLIT + 1.0, True)
probe(cv, "ring side wall is solid", rw - PLUG_WALL / 2, 0, Z_SPLIT - 1.0, True)
probe(cv, "ring side: inside is empty", rw - PLUG_WALL - 0.3, 0, Z_SPLIT - 1.0, False)
probe(cv, "ring side: outside is empty", rw + 0.3, 0, Z_SPLIT - 1.0, False)
probe(cv, "ring top wall is solid", 0, rh - PLUG_WALL / 2, Z_SPLIT - 1.0, True)
probe(cv, "ring top: inside is empty", 0, rh - PLUG_WALL - 0.3, Z_SPLIT - 1.0, False)
probe(cv, "ring top: outside is empty", 0, rh + 0.3, Z_SPLIT - 1.0, False)
probe(cv, "ring height: inside", rw - PLUG_WALL / 2, 0, Z_SPLIT - PLUG_H + 0.1, True)
probe(cv, "ring height: beyond", rw - PLUG_WALL / 2, 0, Z_SPLIT - PLUG_H - 0.1, False)
probe(cv, "ring bottom outer edge is NOT chamfered", rw - 0.05, 0, Z_SPLIT - PLUG_H + 0.05, True)
for sx, sy in corners:
    x, y = sx * HOLE_X, sy * HOLE_Y
    tag = "(%+d,%+d)" % (sx, sy)
    probe(cv, "post %s tip: solid just above" % tag, x - sx * 2.0, y, Z_SPLIT - POST_L + 0.1, True)
    probe(cv, "post %s tip: empty just below" % tag, x - sx * 2.0, y, Z_SPLIT - POST_L - 0.1, False)
    probe(cv, "post %s radius: inside" % tag, x - sx * (POST_D / 2 - 0.1), y, 8.5, True)
    probe(cv, "post %s radius: outside" % tag, x - sx * (POST_D / 2 + 0.1), y, 8.5, False)
    probe(cv, "post %s recess open" % tag, x, y, Z_SPLIT - POST_L + POST_RECESS_L / 2, False)
    probe(cv, "post %s recess floor" % tag, x, y, Z_SPLIT - POST_L + POST_RECESS_L + 0.2, True)
    probe(cv, "post %s recess radius: inside" % tag, x - sx * (POST_RECESS_D / 2 - 0.1), y, Z_SPLIT - POST_L + 0.5, False)
    probe(cv, "post %s recess radius: outside" % tag, x - sx * (POST_RECESS_D / 2 + 0.1), y, Z_SPLIT - POST_L + 0.5, True)
for sx, sy in corners:
    x, y = sx * SCR_X, sy * SCR_Y
    tag = "(%+d,%+d)" % (sx, sy)
    probe(cv, "cover screw %s through hole" % tag, x, y, Z_SPLIT + 0.5, False)
    probe(cv, "cover screw %s hole below counterbore" % tag, x, y, D_TOTAL - COV_SCR_CB_H - 0.2, False)
    probe(cv, "cover screw %s clearance: inside" % tag, x + COV_SCR_CLR / 2 - 0.1, y, Z_SPLIT + 0.5, False)
    probe(cv, "cover screw %s clearance: outside" % tag, x + COV_SCR_CLR / 2 + 0.1, y, Z_SPLIT + 0.5, True)
    probe(cv, "cover screw %s counterbore: inside" % tag, x + COV_SCR_CB_D / 2 - 0.2, y, D_TOTAL - 0.3, False)
    probe(cv, "cover screw %s counterbore: outside" % tag, x + COV_SCR_CB_D / 2 + 0.2, y, D_TOTAL - 0.3, True)
    probe(cv, "cover screw %s counterbore depth" % tag, x + COV_SCR_CB_D / 2 - 0.2, y, D_TOTAL - COV_SCR_CB_H - 0.3, True)
for sx, sy in corners:
    x, y = sx * EAR_SCR_X, sy * EAR_SCR_Y
    tag = "(%+d,%+d)" % (sx, sy)
    probe(cv, "ear hole %s through" % tag, x, y, Z_SPLIT + 0.5, False)
    probe(cv, "ear hole %s open at the rear face" % tag, x, y, D_TOTAL - 0.3, False)
    probe(cv, "ear hole %s clearance: outside" % tag, x + COV_SCR_CLR / 2 + 0.1, y, Z_SPLIT + 0.5, True)
    probe(cv, "ear hole %s has no counterbore" % tag, x + 2.0, y, D_TOTAL - 0.3, True)
probe(cv, "rear edge chamfered (right)", OUT_W / 2 - 0.2, 0, D_TOTAL - 0.1, False)
probe(cv, "rear edge not over-chamfered", OUT_W / 2 - 0.6, 0, D_TOTAL - 0.1, True)
probe(cv, "rear edge chamfered (top)", 0, OUT_H / 2 - 0.2, D_TOTAL - 0.1, False)
probe(cv, "seam edge chamfered (right)", OUT_W / 2 - 0.2, 0, Z_SPLIT + 0.1, False)
probe(cv, "seam edge not over-chamfered", OUT_W / 2 - 0.6, 0, Z_SPLIT + 0.1, True)

# ---------------- hinge ears ----------------
x_in, x_out = EAR_GAP / 2.0, EAR_GAP / 2.0 + LUG_T
z_foot, z_top = D_TOTAL + EAR_FOOT_T, D_TOTAL + EAR_FOOT_T + LUG_H
ears = {}
for side, name, vol in ((1, "right", 2198.581), (-1, "left", 2181.971)):
    e = build_ear(side)
    ears[side] = e
    b = e.BoundBox
    got = (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)
    lo, hi = sorted((side * x_in, side * (x_in + EAR_FOOT_W)))
    want = (lo, -LUG_Y / 2, D_TOTAL, hi, LUG_Y / 2, z_top)
    check("ear %s: one valid solid" % name, e.isValid() and len(e.Solids) == 1)
    check("ear %s: bounding box" % name, all(near(g, w_, 0.01) for g, w_ in zip(got, want)), str(tuple(round(v, 3) for v in got)))
    check("ear %s: volume" % name, near(e.Volume, vol, 1.0), "got %.3f, want %.3f" % (e.Volume, vol))
    P = lambda label, x, y, z, m, e=e, name=name: probe(e, "ear %s: %s" % (name, label), side * x, y, z, m)
    P("foot is solid", 10.0, 12.0, D_TOTAL + 1.5, True)
    P("foot under the lug is solid", x_in + 1.0, 10.0, D_TOTAL + 0.3, True)
    P("foot outer end: inside", x_in + EAR_FOOT_W - 0.2, 0, D_TOTAL + 1.0, True)
    P("foot outer end: beyond", x_in + EAR_FOOT_W + 0.2, 0, D_TOTAL + 1.0, False)
    P("foot side end: inside", 10.0, LUG_Y / 2 - 0.2, D_TOTAL + 1.0, True)
    P("foot side end: beyond", 10.0, LUG_Y / 2 + 0.2, D_TOTAL + 1.0, False)
    P("foot top: nothing above it away from the lug", 10.0, 0, z_foot + 0.5, False)
    P("lug is solid", x_in + 0.5, 10.0, PIV_Z + 4.5, True)
    P("lug inner face: gap is empty", x_in - 0.2, 10.0, PIV_Z + 4.5, False)
    P("lug outer face: beyond is empty", x_out + 0.2, 10.0, PIV_Z + 4.5, False)
    P("lug top: below", x_in + 0.5, 10.0, z_top - 0.1, True)
    P("lug top: above", x_in + 0.5, 10.0, z_top + 0.1, False)
    P("pivot hole open", x_in + 0.5, 0, PIV_Z, False)
    P("pivot hole radius: inside (Y)", x_in + 0.5, PIV_D / 2 - 0.1, PIV_Z, False)
    P("pivot hole radius: outside (Y)", x_in + 0.5, PIV_D / 2 + 0.1, PIV_Z, True)
    P("pivot hole radius: inside (Z)", x_in + 0.5, 0, PIV_Z - PIV_D / 2 + 0.1, False)
    P("pivot hole radius: outside (Z)", x_in + 0.5, 0, PIV_Z - PIV_D / 2 - 0.1, True)
    P("pivot hole is at the right height", x_in + 0.5, 0, PIV_Z + 3.0, True)
    for sy in (-1, 1):
        x, y = EAR_SCR_X, sy * EAR_SCR_Y
        tag = "y=%+.0f" % y
        P("insert hole %s open at the cover side" % tag, x, y, D_TOTAL + 1.0, False)
        P("insert hole %s depth: inside" % tag, x, y, D_TOTAL + EAR_INSERT_DEPTH - 0.2, False)
        P("insert hole %s depth: bottom is closed" % tag, x, y, D_TOTAL + EAR_INSERT_DEPTH + 0.2, True)
        P("insert hole %s radius: inside" % tag, x + EAR_INSERT_D / 2 - 0.1, y, D_TOTAL + 1.0, False)
        P("insert hole %s radius: outside" % tag, x + EAR_INSERT_D / 2 + 0.1, y, D_TOTAL + 1.0, True)

zc = PIV_Z
# right ear: bolt-head counterbore on its outer face
er = ears[1]
probe(er, "ear right: counterbore open (Y)", x_out - 0.5, EAR_CB_D / 2 - 0.2, zc, False)
probe(er, "ear right: counterbore radius (Y)", x_out - 0.5, EAR_CB_D / 2 + 0.2, zc, True)
probe(er, "ear right: counterbore open (Z)", x_out - 0.5, 0, zc + EAR_CB_D / 2 - 0.2, False)
probe(er, "ear right: counterbore radius (Z)", x_out - 0.5, 0, zc + EAR_CB_D / 2 + 0.2, True)
probe(er, "ear right: counterbore depth", x_out - EAR_CB_DEPTH - 0.3, EAR_CB_D / 2 - 0.2, zc, True)
# left ear: hexagonal nut pocket on its outer face, flats perpendicular to Z, corners along Y
el = ears[-1]
xp = -x_out + 1.0
corner = EAR_NUT_AF / math.sqrt(3)
probe(el, "ear left: hex pocket open", xp, 0, zc + 1.0, False)
probe(el, "ear left: hex flat (Z) inside", xp, 0, zc + EAR_NUT_AF / 2 - 0.1, False)
probe(el, "ear left: hex flat (Z) outside", xp, 0, zc + EAR_NUT_AF / 2 + 0.1, True)
probe(el, "ear left: hex flat (-Z) inside", xp, 0, zc - EAR_NUT_AF / 2 + 0.1, False)
probe(el, "ear left: hex corner (Y) inside", xp, corner - 0.15, zc, False)
probe(el, "ear left: hex corner (Y) outside", xp, corner + 0.15, zc, True)
probe(el, "ear left: hex corner (-Y) inside", xp, -corner + 0.15, zc, False)
probe(el, "ear left: hex is not round", xp, corner * 0.5 + 0.1, zc + EAR_NUT_AF / 2 - 0.1, True)
probe(el, "ear left: hex pocket depth: inside", -x_out + EAR_NUT_DEPTH - 0.3, 3.0, zc, False)
probe(el, "ear left: hex pocket depth: floor", -x_out + EAR_NUT_DEPTH + 0.3, 3.0, zc, True)
probe(el, "ear left: no round counterbore", xp, 0, zc + EAR_CB_D / 2 - 0.2, True)

# ---------------- fit: nothing overlaps ----------------
def overlap(a, b):
    return a.common(b).Volume

parts = {"frame": s3, "cover": cv, "ear right": ears[1], "ear left": ears[-1]}
names = list(parts)
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        v = overlap(parts[names[i]], parts[names[j]])
        check("fit: %s and %s do not overlap" % (names[i], names[j]), v < 0.01, "overlap volume %.4f mm3" % v)

print("ALL PASS" if not fails else "FAILURES (%d): %s" % (len(fails), ", ".join(fails)))
