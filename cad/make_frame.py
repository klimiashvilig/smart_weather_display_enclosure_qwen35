# Runner for the front frame (P1): builds the frame, reports and exports it.
import os, sys
sys.path.insert(0, os.getcwd())
from cad.params import *
from cad.helpers import *
from cad.frame import build_frame

shape = build_frame()
report("frame", shape, expect_bbox=(-OUT_W / 2, -OUT_H / 2, 0, OUT_W / 2, OUT_H / 2, Z_SPLIT))
export("frame", shape)
