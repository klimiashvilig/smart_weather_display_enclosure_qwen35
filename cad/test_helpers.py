import os, sys, math
sys.path.insert(0, os.getcwd())   # run from the project root
from cad.params import *
from cad.helpers import *

fails = []

def check(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok or not detail else "  -> " + detail))
    if not ok:
        fails.append(name)

def near(a, b, tol=0.01):
    return abs(a - b) <= tol

def shape_ok(name, s, volume, bbox, tol=0.01):
    b = s.BoundBox
    got = (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)
    good = s.isValid() and near(s.Volume, volume, tol) and all(near(g, e, tol) for g, e in zip(got, bbox))
    check(name, good, "volume %.3f (want %.3f), bbox %s (want %s)" % (s.Volume, volume, tuple(round(v, 3) for v in got), bbox))

# ---- params sanity ----
check("params: H_BOSS", near(H_BOSS, 1.70))
check("params: Z_PCB_F", near(Z_PCB_F, 3.70))
check("params: Z_PCB_B", near(Z_PCB_B, 5.39))
check("params: D_TOTAL and PIV_Z", near(D_TOTAL, 14.5) and near(PIV_Z, 22.5))
check("params: window", near(WIN_W, 85.8) and near(WIN_H, 64.6) and near(WIN_LAND, 0.6))
check("params: POST_L", near(POST_L, 6.76))

# ---- helpers ----
shape_ok("block", block(0, 10, 0, 10, 0, 10), 1000.0, (0, 0, 0, 10, 10, 10))
shape_ok("rbox sharp offset", rbox(20, 10, 2, 5, r=0, cx=3, cy=-1), 600.0, (-7, -6, 2, 13, 4, 5))
shape_ok("rbox rounded", rbox(10, 10, 0, 10, r=2), 1000.0 - 40.0 * (4.0 - math.pi), (-5, -5, 0, 5, 5, 10))
shape_ok("cyl along Z", cyl(4, (0, 0, 0), (0, 0, 10)), math.pi * 4 * 10, (-2, -2, 0, 2, 2, 10))
shape_ok("cyl along X", cyl(4, (1, 2, 3), (11, 2, 3)), math.pi * 4 * 10, (1, 0, 1, 11, 4, 5))
shape_ok("cyl along Y", cyl(4, (1, 2, 3), (1, 12, 3)), math.pi * 4 * 10, (-1, 2, 1, 3, 12, 5))

cut = cut_all(block(0, 10, 0, 10, 0, 10), [cyl(4, (5, 5, -1), (5, 5, 11)), block(8, 12, -1, 11, 4, 6)])
shape_ok("cut_all", cut, 1000.0 - math.pi * 4 * 10 - 40.0, (0, 0, 0, 10, 10, 10))
check("cut_all with no tools", near(cut_all(block(0, 1, 0, 1, 0, 1), []).Volume, 1.0))

fused = fuse_all([block(0, 10, 0, 10, 0, 10), block(5, 15, 0, 10, 0, 10)])
shape_ok("fuse_all", fused, 1500.0, (0, 0, 0, 15, 10, 10))

top_edges = lambda e: e.BoundBox.ZMin > 9.99
cube = block(0, 10, 0, 10, 0, 10)
ch = chamfer_edges(cube, 0.5, top_edges)
shape_ok("chamfer_edges", ch, 1000.0 - (20 * 0.25 - (4.0 / 3.0) * 0.125), (0, 0, 0, 10, 10, 10))
bad = chamfer_edges(cube, 50.0, top_edges)
shape_ok("chamfer_edges failure keeps original", bad, 1000.0, (0, 0, 0, 10, 10, 10))
nomatch = chamfer_edges(cube, 0.5, lambda e: False)
shape_ok("chamfer_edges no match keeps original", nomatch, 1000.0, (0, 0, 0, 10, 10, 10))
fl = fillet_edges(cube, 1.0, top_edges)
check("fillet_edges removes material", fl.isValid() and fl.Volume < 1000.0 - 1.0)

check("report passes on correct expectations",
      report("t_ok", cube, (0, 0, 0, 10, 10, 10), 1000.0) is True)
check("report fails on wrong volume",
      report("t_bad", cube, (0, 0, 0, 10, 10, 10), 999.0) is False)

step, stl = export("_test_export", cube)
check("export writes step and stl", os.path.getsize(step) > 100 and os.path.getsize(stl) > 100)
for p in (step, stl):
    if os.path.exists(p):
        os.remove(p)

print("ALL PASS" if not fails else "FAILURES (%d): %s" % (len(fails), ", ".join(fails)))
