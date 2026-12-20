import os, sys
sys.path.insert(0, os.getcwd())   # run from the project root
from cad.params import *
from cad.helpers import *
from cad.frame import frame_body, apply_window
from FreeCAD import Vector

fails = []

def check(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok or not detail else "  -> " + detail))
    if not ok:
        fails.append(name)

def near(a, b, tol):
    return abs(a - b) <= tol

def bbox_ok(s):
    b = s.BoundBox
    got = (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)
    want = (-OUT_W / 2, -OUT_H / 2, 0, OUT_W / 2, OUT_H / 2, Z_SPLIT)
    return all(near(g, e, 0.01) for g, e in zip(got, want)), got

body = frame_body()
good, got = bbox_ok(body)
check("body: one valid solid", body.isValid() and len(body.Solids) == 1)
check("body: bounding box", good, str(tuple(round(v, 3) for v in got)))
check("body: volume", near(body.Volume, 39241.774, 1.0), "got %.3f, want 39241.774" % body.Volume)

f = apply_window(body)
good, got = bbox_ok(f)
check("frame: one valid solid", f.isValid() and len(f.Solids) == 1)
check("frame: bounding box unchanged", good, str(tuple(round(v, 3) for v in got)))
check("frame: volume", near(f.Volume, 27860.027, 1.0), "got %.3f, want 27860.027" % f.Volume)

wx = WIN_W / 2.0                 # half width of the window at the back of the plate
ytop = AA_CY + WIN_H / 2.0       # window top edge at the back
ybot = AA_CY - WIN_H / 2.0       # window bottom edge at the back
z_land = WIN_BEVEL + WIN_LAND / 2.0
z_mid = 0.7                      # on the bevel: opening grows by (WIN_BEVEL - z) on every side
z_fr = 0.1

# (label, x, y, z, expect_material)
probes = [
    ("top bezel is solid", 0, 41.0, 1.0, True),
    ("chin is solid", 0, -40.0, 1.0, True),
    ("side bezel is solid", 50, 0, 1.0, True),
    ("window open at the front", 0, AA_CY, 0.2, False),
    ("window open on the bevel", 0, AA_CY, 1.0, False),
    ("window open on the land", 0, AA_CY, z_land, False),
    ("cavity is empty", 0, 0, 8.0, False),
    ("side wall is solid", 50, 0, 8.0, True),
    ("top wall is solid", 0, 46.0, 8.0, True),
    ("bottom wall is solid", 0, -46.0, 8.0, True),
    ("rim face is solid", 50, 0, Z_SPLIT - 0.1, True),
    ("outer corner is rounded (outside)", 53.5, 46.6, 6.0, False),
    ("outer corner is rounded (inside)", 51.0, 44.0, 6.0, True),
    ("land right edge: inside opening", wx - 0.2, AA_CY, z_land, False),
    ("land right edge: in material", wx + 0.2, AA_CY, z_land, True),
    ("land left edge: inside opening", -wx + 0.2, AA_CY, z_land, False),
    ("land left edge: in material", -wx - 0.2, AA_CY, z_land, True),
    ("land top edge: inside opening", 0, ytop - 0.2, z_land, False),
    ("land top edge: in material", 0, ytop + 0.2, z_land, True),
    ("land bottom edge: inside opening", 0, ybot + 0.2, z_land, False),
    ("land bottom edge: in material", 0, ybot - 0.2, z_land, True),
    ("window corner is rounded (top right)", wx - 0.1, ytop - 0.1, z_land, True),
    ("window corner is rounded (bottom left)", -wx + 0.1, ybot + 0.1, z_land, True),
    ("bevel mid-height right: open", wx + (WIN_BEVEL - z_mid) - 0.2, AA_CY, z_mid, False),
    ("bevel mid-height right: material", wx + (WIN_BEVEL - z_mid) + 0.2, AA_CY, z_mid, True),
    ("bevel mid-height top: open", 0, ytop + (WIN_BEVEL - z_mid) - 0.2, z_mid, False),
    ("bevel mid-height top: material", 0, ytop + (WIN_BEVEL - z_mid) + 0.2, z_mid, True),
    ("bevel mid-height bottom: open", 0, ybot - (WIN_BEVEL - z_mid) + 0.2, z_mid, False),
    ("bevel mid-height bottom: material", 0, ybot - (WIN_BEVEL - z_mid) - 0.2, z_mid, True),
    ("front opening right: open", wx + (WIN_BEVEL - z_fr) - 0.2, AA_CY, z_fr, False),
    ("front opening right: material", wx + (WIN_BEVEL - z_fr) + 0.2, AA_CY, z_fr, True),
]
for label, x, y, z, want in probes:
    got = f.isInside(Vector(x, y, z), 1e-6, True)
    check("probe: " + label, got == want, "point (%.2f, %.2f, %.2f) is %s, expected %s" % (
        x, y, z, "material" if got else "empty", "material" if want else "empty"))

print("ALL PASS" if not fails else "FAILURES (%d): %s" % (len(fails), ", ".join(fails)))
