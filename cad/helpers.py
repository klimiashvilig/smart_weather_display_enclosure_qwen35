import os
import FreeCAD
import Part
from FreeCAD import Vector

OUT_DIR = "out"


def block(x0, x1, y0, y1, z0, z1):
    """Axis-aligned box from min/max coordinates."""
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, Vector(x0, y0, z0))


def _vertical_edges(solid):
    """Edges whose two vertices share X and Y and differ in Z."""
    out = []
    for e in solid.Edges:
        vs = e.Vertexes
        if len(vs) == 2:
            dx = abs(vs[0].X - vs[1].X)
            dy = abs(vs[0].Y - vs[1].Y)
            dz = abs(vs[0].Z - vs[1].Z)
            if dx < 1e-9 and dy < 1e-9 and dz > 1e-9:
                out.append(e)
    return out


def rbox(w, h, z0, z1, r=0.0, cx=0.0, cy=0.0):
    """Rounded-rectangle prism: footprint w (X) by h (Y), centred at (cx, cy),
    spanning z0 to z1. Vertical corner edges rounded with radius r; r=0 gives
    a sharp box."""
    s = Part.makeBox(w, h, z1 - z0, Vector(cx - w / 2.0, cy - h / 2.0, z0))
    if r > 0:
        s = s.makeFillet(r, _vertical_edges(s))
    return s


def cyl(d, p0, p1):
    """Cylinder of diameter d whose axis runs from point p0 to point p1."""
    a = Vector(*p0)
    b = Vector(*p1)
    dv = b.sub(a)
    height = dv.Length
    dv.normalize()
    return Part.makeCylinder(d / 2.0, height, a, dv)


def cut_all(base, tools):
    """Subtract every shape in tools from base with ONE boolean operation."""
    tools = list(tools)
    if not tools:
        return base
    return base.cut(tools)


def fuse_all(shapes):
    """Union of a list of shapes."""
    shapes = list(shapes)
    if not shapes:
        raise ValueError("fuse_all: empty list of shapes")
    if len(shapes) == 1:
        return shapes[0]
    return shapes[0].fuse(shapes[1:])


def chamfer_edges(shape, size, pick):
    """Chamfer every edge e with pick(e) True. Never raises: on no match,
    failure or invalid result, print one WARNING line and return shape."""
    try:
        edges = [e for e in shape.Edges if pick(e)]
        if not edges:
            print("WARNING: chamfer_edges: no edge matched; returning original shape")
            return shape
        result = shape.makeChamfer(size, edges)
        if not result.isValid():
            print("WARNING: chamfer_edges: result invalid; returning original shape")
            return shape
        return result
    except Exception as ex:
        print("WARNING: chamfer_edges failed (%s); returning original shape" % ex)
        return shape


def fillet_edges(shape, radius, pick):
    """Fillet every edge e with pick(e) True. Never raises: on no match,
    failure or invalid result, print one WARNING line and return shape."""
    try:
        edges = [e for e in shape.Edges if pick(e)]
        if not edges:
            print("WARNING: fillet_edges: no edge matched; returning original shape")
            return shape
        result = shape.makeFillet(radius, edges)
        if not result.isValid():
            print("WARNING: fillet_edges: result invalid; returning original shape")
            return shape
        return result
    except Exception as ex:
        print("WARNING: fillet_edges failed (%s); returning original shape" % ex)
        return shape


def report(name, shape, expect_bbox=None, expect_volume=None, tol=0.01):
    """Print validity, volume and bounding box; check optional expectations
    within tol. Return True only if the shape is valid and every given
    expectation holds."""
    b = shape.BoundBox
    got = (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)
    print("%s: valid=%s volume=%.3f bbox=(%.3f, %.3f, %.3f)-(%.3f, %.3f, %.3f)"
          % (name, shape.isValid(), shape.Volume,
             b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax))
    ok = shape.isValid()
    if expect_bbox is not None:
        if all(abs(g - e) <= tol for g, e in zip(got, expect_bbox)):
            print("  bbox PASS")
        else:
            print("  bbox FAIL, expected %s" % (tuple(expect_bbox),))
            ok = False
    if expect_volume is not None:
        if abs(shape.Volume - expect_volume) <= tol:
            print("  volume PASS")
        else:
            print("  volume FAIL, expected %.3f" % expect_volume)
            ok = False
    return ok


def export(name, shape):
    """Write out/<name>.step and out/<name>.stl, print both paths, return
    (step_path, stl_path)."""
    os.makedirs(OUT_DIR, exist_ok=True)
    step_path = os.path.join(OUT_DIR, name + ".step")
    stl_path = os.path.join(OUT_DIR, name + ".stl")
    shape.exportStep(step_path)
    shape.exportStl(stl_path)
    print(step_path)
    print(stl_path)
    return (step_path, stl_path)
