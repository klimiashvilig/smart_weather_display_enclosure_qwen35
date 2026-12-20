# Runner for the rear cover (P2): builds the cover, reports and exports it.
import os, sys
sys.path.insert(0, os.getcwd())
from cad.params import *
from cad.helpers import *
from cad.cover import build_cover

shape = build_cover()
report("cover", shape, expect_bbox=(-OUT_W / 2, -OUT_H / 2, Z_SPLIT - POST_L, OUT_W / 2, OUT_H / 2, D_TOTAL))
export("cover", shape)
