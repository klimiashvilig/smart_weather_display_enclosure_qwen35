# Single source of truth for every dimension. Units: mm.
# Slab frame: origin = front-face centre (= PCB centre); X right, Y up, Z toward the back.
# Foot/fin (P4) use their own frame, described where they are defined.

# --- display module (WeAct 4.2 in; STEP + drawings) ---
PCB_W, PCB_H, PCB_T, PCB_R = 91.8, 89.8, 1.69, 2.8
HOLE_D, HOLE_X, HOLE_Y = 3.2, 43.1, 42.1          # holes at (+-HOLE_X, +-HOLE_Y)
GLASS_W, GLASS_H, GLASS_T = 91.0, 77.0, 1.15
AA_W, AA_H, AA_CY = 84.8, 63.6, 3.6               # active-area centre is 3.6 above PCB centre
ADH_T = 0.2                                       # glass adhesive: ASSUMED, measure

# --- Z stack (front face = 0) ---
PLATE_T, GAP_T, Z_SPLIT, COVER_T = 2.0, 0.35, 12.5, 2.0
H_BOSS  = GLASS_T + ADH_T + GAP_T                 # 1.70
Z_PCB_F = PLATE_T + H_BOSS                        # 3.70
Z_PCB_B = Z_PCB_F + PCB_T                         # 5.39
D_TOTAL = Z_SPLIT + COVER_T                       # 14.5

# --- front frame (P1) ---
OUT_W, OUT_H, OUT_R = 108.0, 94.2, 8.0
CAV_W, CAV_H, CAV_R = 92.2, 90.2, 3.0
WIN_CLR, WIN_BEVEL, WIN_R = 0.5, 1.4, 0.5         # 45 deg bevel opens the window toward the front
WIN_LAND = PLATE_T - WIN_BEVEL                    # 0.6, straight part at the back of the plate
WIN_W, WIN_H = AA_W + 2 * WIN_CLR, AA_H + 2 * WIN_CLR   # 85.8 x 64.6 at the back, centre (0, AA_CY)
BOSS_D, PIN_D = 6.4, 2.9                          # bosses at all 4 holes; pins only at (-HOLE_X,+HOLE_Y) and (+HOLE_X,-HOLE_Y)
PIN_TOP_Z = Z_PCB_B + 0.5
SCR_X, SCR_Y, SCR_PILOT, SCR_DEPTH = 50.0, 30.0, 2.1, 6.0   # cover screws M2.5, drilled from the rim toward the front
EDGE_CH = 0.5

# --- interfaces (provisional until the boards are chosen) ---
MID_Z = 8.5
BTN_Y = (18.0, 6.0, -6.0)                         # three buttons in the right wall (X = +OUT_W/2), bores along X
BTN_D, BTN_CB_D, BTN_CB_DEPTH = 4.2, 5.8, 1.6
USB_Y = -16.0                                     # USB-C in the left wall (X = -OUT_W/2), axis along X
USB_THRU = (9.8, 3.9)                             # (Y size, Z size)
USB_FUNNEL = (14.0, 6.5, 4.0)                     # (Y size, Z size, depth)
VENT_X, VENT_N, VENT_W, VENT_L, VENT_PITCH, VENT_Z0 = 30.0, 4, 1.2, 5.5, 3.0, 6.0   # bottom wall slots, through Y

# --- rear cover (P2) ---
PLUG_CLR, PLUG_WALL, PLUG_H = 0.15, 1.6, 2.0
POST_D, POST_RECESS_D, POST_RECESS_L = 5.6, 3.3, 2.0
POST_L = Z_SPLIT - Z_PCB_B - 0.35                 # 6.76 (0.5 foam pad compressed to 0.35)
COV_SCR_CLR, COV_SCR_CB_D, COV_SCR_CB_H = 2.7, 4.8, 1.2
EAR_SCR_X, EAR_SCR_Y = 11.5, 8.0                  # ear screw holes at (+-X, +-Y)

# --- hinge ears (P3): one per side, mirrored in X ---
EAR_GAP, LUG_T, LUG_Y, LUG_H = 6.4, 4.5, 26.0, 10.0
EAR_FOOT_W, EAR_FOOT_T = 12.0, 4.0
PIV_Z, PIV_D = D_TOTAL + 8.0, 4.2                 # pivot axis along X at Y=0, Z=22.5
EAR_CB_D, EAR_CB_DEPTH = 8.2, 2.2                 # bolt-head counterbore, outer face of one lug
EAR_NUT_AF, EAR_NUT_DEPTH = 7.2, 3.3              # hex nut pocket (across flats), outer face of the other lug
EAR_INSERT_D, EAR_INSERT_DEPTH = 3.6, 3.5         # heat-set insert holes in the foot, from the cover side

# --- foot and fin (P4): own frame, X right, Y toward the viewer, Z up, foot top at Z=0 ---
FOOT_W, FOOT_D, FOOT_T, FOOT_R, FOOT_Y0 = 120.0, 100.0, 8.0, 10.0, -38.0   # foot spans Y -38..+62, Z -8..0
FOOT_CH = 0.8
PIV_H, FIN_T, FIN_FRONT_Y, FIN_BASE_Y, FIN_HEAD_R = 60.0, 6.0, 7.0, -23.0, 7.0
FIN_FILLET = 6.0
FEET_D, FEET_DEPTH = 12.0, 1.0
FEET_POS = ((-50.0, -26.0), (50.0, -26.0), (-50.0, 50.0), (50.0, 50.0))    # (X, Y), underside pockets
BALLAST_W, BALLAST_H, BALLAST_DEPTH, BALLAST_CY = 80.0, 50.0, 3.0, 10.0    # underside pocket, centred at (0, BALLAST_CY)

# --- stand-ins for the interference check (P9); boxes are (x0, x1, y0, y1, height above the PCB back face) ---
WAFER_BOX    = (-7.35, 7.35, 19.7, 25.1, 3.6)
INDUCTOR_BOX = (-21.3, -16.3, -15.4, -10.4, 2.0)
FLEXCONN_BOX = (-29.4, -15.4, -27.0, -23.2, 1.0)

# --- keep-out zones (x0, x1, y0, y1, height above the PCB back face) ---
K1 = (-30.0, 10.0, -41.0, -8.0, 2.6)              # display parts
K2 = (-8.0, 8.0, 13.0, 25.5, 5.0)                 # wafer connector and plug
K3_HALF_X, K3_HALF_Y, K3_DEPTH = 13.0, 10.0, 1.8  # ear screw heads, below the cover inner face

# --- consistency checks: fail loudly if someone edits a value and breaks the design ---
def _near(a, b, tol=1e-6): return abs(a - b) <= tol
assert _near(WIN_LAND + WIN_BEVEL, PLATE_T)
assert _near(CAV_W - PCB_W, 0.4) and _near(CAV_H - PCB_H, 0.4)
assert _near(Z_PCB_B + POST_L + 0.35, Z_SPLIT)
assert _near(D_TOTAL, 14.5) and _near(PIV_Z, 22.5)
assert HOLE_X < PCB_W / 2 and HOLE_Y < PCB_H / 2
assert PLUG_CLR > 0 and CAV_W - 2 * PLUG_CLR > 0
