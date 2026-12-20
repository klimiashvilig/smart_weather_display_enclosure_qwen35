# Runner for the hinge ears (P2): builds both ears, reports and exports them.
import os, sys
sys.path.insert(0, os.getcwd())
from cad.params import *
from cad.helpers import *
from cad.ear import build_ear

right = build_ear(1)
left = build_ear(-1)
report("ear_right", right, expect_bbox=(EAR_GAP / 2, -LUG_Y / 2, D_TOTAL, EAR_GAP / 2 + EAR_FOOT_W, LUG_Y / 2, D_TOTAL + EAR_FOOT_T + LUG_H))
report("ear_left", left, expect_bbox=(-EAR_GAP / 2 - EAR_FOOT_W, -LUG_Y / 2, D_TOTAL, -EAR_GAP / 2, LUG_Y / 2, D_TOTAL + EAR_FOOT_T + LUG_H))
export("ear_right", right)
export("ear_left", left)
