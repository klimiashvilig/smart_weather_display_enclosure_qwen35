import os, sys
try:
    import FreeCAD
    import Part
except ImportError as e:
    print("FAIL: cannot import FreeCAD or Part:", e)
    sys.exit(1)
box = Part.makeBox(10, 10, 10)
print("FreeCAD version:", FreeCAD.Version()[:3])
print("valid:", box.isValid(), "volume:", box.Volume, "bbox:", box.BoundBox)
os.makedirs("out", exist_ok=True)
box.exportStep("out/smoke.step")
print("OK" if box.isValid() and abs(box.Volume - 1000.0) < 1e-6 else "FAIL: unexpected result")