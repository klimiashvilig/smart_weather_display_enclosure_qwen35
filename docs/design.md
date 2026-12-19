# Weather Slab: Enclosure Design Document

*v0.1 · 13 December 2026 · Enclosure for the WeAct Studio 4.2″ e-paper weather display (ESP32 + SHT4x). Designed here, modeled in FreeCAD by Qwen from the prompt pack that follows this document.*

## 1. Summary

A thin slab, 108.0 × 94.2 × 14.5 mm: a front frame that becomes CNC aluminum, and a plastic rear cover. The slab hangs from a pivot behind it, so it appears to float above a flat foot, held by one slim fin. It tilts from vertical to 45° and stays where it is left. The e-paper module is held without any screw, glue or tape on it. USB-C enters on the left edge, three buttons sit on the right edge, and the SHT sensor breathes through four slots in the bottom edge. Nothing is visible on the front except the window.

Build path:

- **Phase 1:** everything 3D printed in PETG.
- **Phase 2:** front frame and foot in anodized CNC 6061 aluminum; the cover stays plastic so the radio works.
- **Variant B (section 11):** all-aluminum body with a plastic antenna band. Same interfaces, so it is one part swapped, not a redesign.

## 2. The display module

What I read: the repo’s 4.2″ STEP model (PCB only, no glass), the board-outline drawing, the product photo and the E042A87 panel specification.

| Item | Value | Source |
| --- | --- | --- |
| PCB | 91.8 × 89.8 mm, 1.69 mm thick (nominal 1.6), corner radius 2.8 | STEP |
| Mounting holes | 4 × Ø3.2, centers 2.8 mm from each edge (86.2 × 84.2 pattern) | STEP, drawing |
| Glass | 91.0 × 77.0 × 1.15 mm, centered on the PCB: 0.4 mm side margins, 6.4 mm top and bottom | spec, drawing |
| Active area | 84.8 × 63.6 mm (400 × 300 px) | spec |
| Glass border around it | 3.1 mm left, right and top; 10.3 mm on the flex-cable side | spec |
| Flex cable | exits at the bottom and passes through a 1.2 × 38.8 mm PCB slot to the back | STEP |
| Back side | inductor 2.0 mm; flex connector 1.0 mm; 8-pin 1.25 mm wafer connector 3.6 mm tall at the upper center, mating side facing the flex-cable edge; the 2×4 holes in the top margin are empty | STEP, drawing, datasheet |

Front view (looking at the display), not to scale:

```
 ┌───────────────────────────────────────┐ PCB 91.8 × 89.8
 │ o                                   o │ 6.4 margin: holes Ø3.2
 │ ┌───────────────────────────────────┐ │
 │ │ glass 91.0 × 77.0                 │ │
 │ │  ┌─────────────────────────────┐  │ │ 3.1 border
 │ │  │ active area 84.8 × 63.6     │  │ │
 │ │  └─────────────────────────────┘  │ │
 │ │       10.3 border (flex exit)     │ │
 │ └───────────────────────────────────┘ │
 │ o        flex slot, to the back     o │ 6.4 margin
 └───────────────────────────────────────┘
```

Four facts drive the design:

1. **Glass on the front, electronics on the back.** The front is flat, so the front frame can be a plain plate with a window; everything else goes in a bay behind the PCB.
2. **The PCB sets the size, not the glass.** The mounting holes sit in the 6.4 mm margins above and below the glass, so the enclosure must be as tall as the PCB.
3. **The picture is off-center.** The active area sits 3.6 mm above the PCB center, so a centered enclosure has a larger margin below the picture than above it.
4. **The back is nearly flat** apart from the 8-pin wafer connector (3.6 mm tall) at the upper center. Its plug enters from the side facing the flex-cable edge and needs about 5 mm of height, so the 7.1 mm bay holds it without extra depth.

## 3. Design philosophy: a quiet instrument

The e-paper is the only thing that should look designed. The enclosure holds it still and stays out of the way, as a good frame does for a print. Six rules follow.

1. **The paper is the product.** Matte metal, one color family, no logo and no fasteners on the front. The window shows the active area plus 0.5 mm and nothing else.
2. **One slab, one fin.** The object is two gestures: a thin rectangle and a vertical blade. No yoke, no cheeks, no kickstand.
3. **Turn the constraint into proportion.** The PCB forces extra margin at the bottom. Instead of hiding it, the side and top bezels are made equal (11.1 and 11.2 mm) and the bottom chin (18.4 mm) is the single deliberate asymmetry, as on an iMac.
4. **One radius family, one reveal.** Outer corners R8, inner cavity R3 (the PCB corner is R2.8), window R0.5. Every visible edge gets a 0.5 mm 45° chamfer that catches light. The seam between frame and cover is a 1 mm V-groove, not a gap.
5. **Honest materials.** Aluminum for structure and the front, plastic only where radio needs it. The cover interface is the same in plastic or aluminum.
6. **Serviceable, not glued.** Four screws open it. The module drops onto two pins and is clamped, never fastened.

Finish: natural silver anodize, bead-blasted, with bright chamfers; cover in a matching light grey. Dark grey is a later choice.

## 4. The design in one view

Slab 108.0 × 94.2 × 14.5 mm. On the stand: 120 × 100 mm footprint, 115 mm tall.

| Part | Phase 1 | Final |
| --- | --- | --- |
| P1 Front frame (tray with window, pins, ports) | PETG print | 6061 CNC, anodized |
| P2 Rear cover (plate, plug ring, posts) | PETG print | PETG or PA12; aluminum in Variant B |
| P3 Hinge ear, 2 identical (mirrored) | PETG print | 4 mm aluminum |
| P4 Foot with fin | PETG print + steel ballast | aluminum foot, 6 mm aluminum fin |

Hardware: M2.5 × 6 screws ×4 (cover); M2.5 × 5 button-head screws ×4 with heat-set inserts (ears); M4 × 16 button-head bolt, hex nut and wave washer (pivot); Ø3 × 6 dowel pins ×2 (aluminum frame; printed integral in Phase 1); 0.5 mm black foam, one ring and four pads; Ø12 rubber feet ×4; 80 × 50 × 3 steel plate; three printed button plungers.

Z-stack, measured from the front face toward the back:

| Layer | Z from | Z to |
| --- | --- | --- |
| Front plate (window land 0.6, 45° bevel 1.4) | 0.00 | 2.00 |
| Gap with foam ring | 2.00 | 2.35 |
| E-paper glass | 2.35 | 3.50 |
| Adhesive (assumed, measure) | 3.50 | 3.70 |
| PCB | 3.70 | 5.39 |
| Bay: display parts up to 3.6 tall (wafer connector), user electronics later | 5.39 | 12.50 |
| Cover plate | 12.50 | 14.50 |
| Hinge ears; pivot axis at Z = 22.5 | 14.50 | 28.50 |

## 5. Front frame (P1)

A shallow tray, 12.5 mm deep, open at the back.

- **Outline** 108.0 × 94.2, corners R8. **Plate** 2.0 mm. **Cavity** 92.2 × 90.2, corners R3 (PCB plus 0.2 per side), from the plate to the rim. Walls: 7.9 mm at the sides, 2.0 mm at top and bottom.
- **Window.** At the back of the plate the opening is 85.8 × 64.6 (active area + 0.5 per side), centered 3.6 mm above the frame center, corners R0.5, with a straight 0.6 mm land. Toward the front a 45° bevel, 1.4 mm deep, widens it to 88.6 × 67.4. The thin land sits right in front of the glass, so the picture is not clipped until about 28° off-axis (about 38° with a 0.3 mm CNC land). A plain 2 mm straight wall would clip from about 12°. The bevel is also the bright chamfer line around the paper. If the bevel is hard to model, fall back to two stepped rectangular cuts.
- **Bezels.** To the paper opening: 11.1 sides, 11.2 top, 18.4 chin. The flat face after the bevel is 9.7 / 9.8 / 17.0.
- **Edges.** 0.5 mm chamfer on the front outer edge and on the rim.
- **Internals** (section 6): four bosses, two pins, four cover-screw pilots.
- **Edge ports** (section 9): button bores, USB-C opening and bottom vents.

## 6. How the module is attached

**Front side.** Four Ø6.4 × 1.7 mm bosses rise from the plate’s underside at the PCB hole positions (±43.1, ±42.1), merging with the walls. The PCB sits on them with the glass facing the plate. Two Ø2.9 pins, on one diagonal only (top-left and bottom-right), pass through the PCB holes and locate it to about ±0.1 mm. Two pins rather than four avoids binding from hole-pitch error; the other two bosses only support. The glass floats 0.35 mm behind the plate, sealed by a 0.5 mm black foam ring (outer 90.4 × 76.4 centered on the glass, inner edge = the window) that blocks stray light and dust and absorbs tolerance. Nothing presses on the glass.

**Back side.** Four Ø5.6 posts on the cover’s inner face come down to the PCB’s back at the same four positions, each with a 0.5 mm foam pad and a Ø3.3 × 2.0 recess that takes the pin tip. Closing the cover clamps the PCB between bosses and posts.

**Cover to frame.** Four M2.5 × 6 screws at (±50, ±30), through the cover into the 7.9 mm side walls (heat-set inserts when printed, tapped when aluminum). A 1.6 mm plug ring on the cover sits inside the cavity mouth and locates it; the screws only clamp.

Assembly order: foam ring on the plate, module onto the pins, pads on the PCB, wiring, cover on, four screws, then bolt the ears to the fin.

## 7. Rear cover (P2)

- Plate 108.0 × 94.2 × 2.0, R8, 0.5 mm chamfers, same outline as the frame.
- Plug ring on the inner face: outer 91.9 × 89.9 (cavity minus 0.15 per side), 1.6 wall, 2.0 tall.
- Four posts, as in section 6.
- Four Ø2.7 holes with Ø4.8 × 1.2 counterbores for the cover screws; four Ø2.7 holes at (±11.5, ±8) for the ear screws, whose button heads stand 1.8 mm proud on the inner face (reserved zone K3).
- No hinge parts on the cover. They are separate (P3) because lugs on one face of a plate with a ring and posts on the other cannot be printed without heavy supports.

## 8. Stand and tilt

Considered: a **rear kickstand** is simple, but the leg is a visible add-on and the slab’s bottom edge sits on the desk, which blocks that edge. A **yoke** (arms either side of the slab) is strong but adds visual weight at the sides and hides the bezel. **Chosen: the floating slab on a fin.** From the front you see the slab and a flat plate; the fin is hidden. Both side edges and the bottom edge stay free.

- **Pivot.** Axis along X, 8 mm behind the cover’s rear face, at the slab’s mid-height. Two hinge ears (P3) screw to the cover and straddle the fin with a 6.4 mm gap. Each ear is a 12 × 26 × 4 foot with a 4.5 mm lug rising 10 mm; the lug carries the Ø4.2 pivot hole at Z = 22.5. One ear takes the M4 × 16 button-head bolt in a Ø8.2 × 2.2 counterbore, the other a captured hex nut in a 7.2 AF × 3.3 pocket. Adjust friction by turning the bolt; a wave washer holds the preload. Target 60 to 120 N·mm: holds at any angle, moves with one finger. The slab’s center of mass is about 15 mm in front of the pivot (about 40 N·mm of gravity torque), so friction has margin.
- **Range.** 0° (vertical) to 45° back. At 0° the fin’s front edge is 1.0 mm behind the cover, so the slab cannot lean forward past about −1°: the 0° stop is built in. At 45° the slab’s lower edge swings about 36 mm forward and still clears the foot. At 0° the bottom edge is 12.9 mm above the foot.
- **Fin.** 6.0 mm thick (X). Profile in the Y–Z plane: front edge vertical at Y = +7 from the foot up to the pivot level; an R7 head around the pivot at Z = 60; rear edge sloping down to Y = −23 at the foot (30 mm base); R6 fillet at the foot. Phase 1 prints it as one piece with the foot. Phase 2 splits it into a 6 mm aluminum plate on the foot (tab and two screws), designed then.
- **Foot.** 120 × 100 × 8, R10, 0.8 chamfer on the top edge. It extends 38 mm behind the pivot line and 62 mm in front, so the tipping margin is large even at 45°. Underside: four Ø12 × 1.0 pockets for rubber feet at (±50, −26) and (±50, +50); an 80 × 50 × 3 pocket at (0, +10) for a steel ballast plate (about 95 g).
- **Cable.** USB-C is on the left edge with its axis parallel to the pivot axis, so pulling the cable cannot tilt the slab. The cable drops behind the foot.
- **Buttons.** They sit on the right edge and also press along the pivot axis, so pressing one cannot tilt the slab. That is why none sits on the top or bottom edge.

## 9. Interfaces reserved for the electronics

The ESP and SHT boards are not designed yet. The enclosure fixes where things enter and reserves volume; every value here is a provisional parameter.

| Item | Location (slab frame) | Provisional size |
| --- | --- | --- |
| USB-C | left wall, Y = −16, Z = 8.5, axis along X | throat 9.8 × 3.9; funnel 14 × 6.5 × 4 deep for overmolded plugs |
| Buttons ×3 | right wall, Y = +18, +6, −6, Z = 8.5 | Ø4.2 bores, Ø5.8 × 1.6 counterbore, printed plungers |
| Sensor vents | bottom wall, X = 25.5, 28.5, 31.5, 34.5, Z = 6 to 12 | 4 slots, 1.2 wide × 6.0 long |
| K1 display parts | X −30 to +10, Y −41 to −8 | 2.6 mm above the PCB back |
| K2 wafer connector and plug | X ±8, Y +13 to +25.5; cable leaves toward −Y | 5 mm above the PCB back (connector 3.6, plug about 5) |
| K3 ear screw heads | X ±13, Y ±10 | 1.8 mm below the cover’s inner face |
| Antenna zone | X +8 to +36, Y +30 to +43 | keep 10 mm clear of the side wall |

The user’s electronics (ESP32, SHT pigtail, later a battery) sit in the bay behind the PCB. Above K1 there is 4.5 mm of height. Adding 4 mm to the bay later (a parameter) takes a flat 500 mAh cell. The sensor goes on a short pigtail near the vents, far from the display parts in the lower left. The 8-wire cable from the wafer connector leaves downward and crosses the bay center under the ear screw heads (K3). A carrier plate that clips to the cover will be designed once the boards are chosen.

## 10. Materials and manufacturing

**Phase 1 print.** PETG (or ASA), 0.2 mm layers, 4 perimeters, 30% gyroid; 100% infill for the foot. Orientation: frame front-face down (the window bevel is then a self-supporting 45° slope and the front face prints smooth); cover inner face up (rear face down); ears foot-down; foot bottom-down with the fin standing. Slip fits +0.2 per side, pin fits −0.1.

**Phase 2 aluminum.** 6061-T6, about 112 × 98 × 14 stock. Setup 1: back pocket, R3 corners (Ø6 end mill). Setup 2: flip; face, cut the window through, bevel with a 90° chamfer mill, 0.5 mm edge chamfers. Then tap M2.5, bore the buttons, mill the USB opening and slot the vents. The 2.0 mm floor under a 92 × 90 pocket is the risky step: use a sacrificial or vacuum fixture and finish the pocket last. Bead blast and Type II anodize.

**Radio.** Wi-Fi at 2.4 GHz does not pass through aluminum, so the cover is plastic and the antenna sits behind a radio-transparent back. The fin and foot are behind the cover’s center, away from the antenna zone.

## 11. Variant B: all aluminum

Aluminum can be radio-transparent only through a non-metal window. Variant B keeps everything above except the cover: it becomes an aluminum plate with the same outline, plug ring, posts and screw holes, plus a 10 mm plastic band across the top rear (a stepped slot with a glued plastic insert, like a phone’s antenna band). The antenna sits behind the band: the module’s own antenna, or a stick-on FPC antenna on the ESP32-UE’s U.FL connector. The ears now load a metal plate, so the hinge is stiffer. Before committing, measure RSSI at 5 m with the printed cover and then the aluminum one; accept it if the loss is under about 6 dB. The printed cover reserves the band zone, so the two covers are interchangeable.

## 12. Parameters (single source of truth)

```python
# mm. Slab frame: origin = front-face centre (= PCB centre); X right, Y up, Z toward the back.
# --- module (WeAct 4.2in, STEP + drawings) ---
PCB_W, PCB_H, PCB_T = 91.8, 89.8, 1.69
HOLE_D, HOLE_X, HOLE_Y = 3.2, 43.1, 42.1       # holes at (+-HOLE_X, +-HOLE_Y)
GLASS_W, GLASS_H, GLASS_T = 91.0, 77.0, 1.15
AA_W, AA_H, AA_CY = 84.8, 63.6, 3.6            # active-area centre is 3.6 above PCB centre
ADH_T = 0.2                                     # glass adhesive: ASSUMED, measure
# --- Z stack (front face = 0) ---
PLATE_T, GAP_T, Z_SPLIT, COVER_T = 2.0, 0.35, 12.5, 2.0
H_BOSS  = GLASS_T + ADH_T + GAP_T               # 1.70
Z_PCB_F = PLATE_T + H_BOSS                      # 3.70
Z_PCB_B = Z_PCB_F + PCB_T                       # 5.39
D_TOTAL = Z_SPLIT + COVER_T                     # 14.5
# --- front frame (P1) ---
OUT_W, OUT_H, OUT_R = 108.0, 94.2, 8.0
CAV_W, CAV_H, CAV_R = 92.2, 90.2, 3.0
WIN_CLR, WIN_LAND, WIN_BEVEL = 0.5, 0.6, 1.4    # 45 deg bevel opens the window toward the front
WIN_W, WIN_H = AA_W + 2*WIN_CLR, AA_H + 2*WIN_CLR   # 85.8 x 64.6 at the back, centre (0, AA_CY), corner R0.5
BOSS_D, PIN_D = 6.4, 2.9                        # pins only at (-HOLE_X,+HOLE_Y) and (+HOLE_X,-HOLE_Y); top at Z_PCB_B+0.5
SCR_X, SCR_Y, SCR_PILOT, SCR_DEPTH = 50.0, 30.0, 2.1, 6.0   # cover screws M2.5, drilled from the rim toward the front
EDGE_CH = 0.5
# --- interfaces (provisional) ---
MID_Z = 8.5
BTN_Y = (18.0, 6.0, -6.0); BTN_D, BTN_CB_D, BTN_CB_DEPTH = 4.2, 5.8, 1.6   # bores along X through the right wall
USB_Y = -16.0; USB_THRU = (9.8, 3.9); USB_FUNNEL = (14.0, 6.5, 4.0)       # left wall; sizes are (Y, Z, depth)
VENT_X, VENT_N, VENT_W, VENT_L, VENT_PITCH, VENT_Z0 = 30.0, 4, 1.2, 6.0, 3.0, 6.0   # bottom wall, through Y
# --- rear cover (P2) ---
PLUG_CLR, PLUG_WALL, PLUG_H = 0.15, 1.6, 2.0
POST_D, POST_RECESS_D, POST_RECESS_L = 5.6, 3.3, 2.0
POST_L = Z_SPLIT - Z_PCB_B - 0.35              # 6.76 (0.5 foam pad compressed to 0.35)
COV_SCR_CLR, COV_SCR_CB_D, COV_SCR_CB_H = 2.7, 4.8, 1.2
EAR_SCR_X, EAR_SCR_Y = 11.5, 8.0                # ear screws at (+-X, +-Y), from inside the cover
# --- hinge ears (P3): one per side, mirrored in X ---
EAR_GAP, LUG_T, LUG_Y, LUG_H = 6.4, 4.5, 26.0, 10.0
EAR_FOOT_W, EAR_FOOT_T = 12.0, 4.0
PIV_Z, PIV_D = D_TOTAL + 8.0, 4.2               # pivot axis along X at Y=0, Z=22.5
# --- foot and fin (P4): own frame, X right, Y toward viewer, Z up, foot top at Z=0 ---
FOOT_W, FOOT_D, FOOT_T, FOOT_R, FOOT_Y0 = 120.0, 100.0, 8.0, 10.0, -38.0   # foot spans Y -38..+62
PIV_H, FIN_T, FIN_FRONT_Y, FIN_BASE_Y, FIN_HEAD_R = 60.0, 6.0, 7.0, -23.0, 7.0
```

## 13. Modeling plan for Qwen

Every prompt will state the part’s purpose and local frame, paste only the parameters it uses, list features in build order with one boolean step each, and end with an acceptance check that the script prints. Conventions: FreeCAD Python, Part module only (no Sketcher, PartDesign or Draft); millimeters; each part script builds one solid, checks isValid, prints volume and bounding box, and exports STEP and STL; chamfers and fillets are applied last, selected by edge geometry, inside try/except so a failure leaves the plain solid; no dimension literals outside params.py.

| # | Prompt | Acceptance check |
| --- | --- | --- |
| P0 | params.py and helpers: rounded box, cylinder, slot, cut-all; smoke test | a 10 × 10 × 10 R2 box prints its expected volume |
| P1 | Frame body: outline, cavity, plate | bounding box 108.0 × 94.2 × 12.5; valid solid |
| P2 | Frame window: land cut, bevel frustum | a probe point inside the window is outside the solid; one in the bezel is inside |
| P3 | Frame internals: 4 bosses, 2 pins, 4 screw pilots | volume gain matches the hand calculation |
| P4 | Frame ports: 3 button bores, USB throat and funnel, 4 vent slots | no cut breaks through the rim or plate |
| P5 | Frame chamfers (optional, try/except) | solid stays valid; volume drops slightly |
| P6 | Cover: plate, plug ring, 4 posts with recesses, 8 holes | bounding box 108.0 × 94.2 × 8.76 |
| P7 | Hinge ear (one part; mirror for the second) | pivot hole center at Y 0, Z 22.5 in the slab frame; gap to the other ear 6.4 |
| P8 | Foot with fin: plate, fin profile, head, pockets | bounding box 120 × 100 × 75 |
| P9 | Assembly with dummy PCB, glass and wafer connector; interference check; renders at 0° and 45° | pairwise overlaps under 0.01 mm³ except intended contacts |

## 14. Verify before cutting metal

1. **Measure the real module** with calipers: PCB-back to glass-front thickness (expected 3.04 including adhesive), glass offset along the 91.8 mm direction (assumed centered), PCB thickness, wafer connector height (expected 3.6 mm) and its mating direction. Boss and post heights follow from the parameters.
2. **Print the front frame first** and drop the module in: checks window margin, pin fit and the off-axis view.
3. **Tune hinge friction** with the wave washer until the slab holds at every angle and moves with one finger.
4. **Decide the bay depth** once the ESP and SHT boards are chosen (4.5 mm above K1 today), and how the 8-wire cable to the wafer connector is routed.
5. **Baseline RSSI** with the printed cover, before deciding on Variant B.
6. **Choose the finish** (silver or dark grey) before Phase 2.

## Sources

WeActStudio.EpaperModule repository: 4.2″ board STEP, board-shape PDF and product image; the E042A87 panel specification in its Doc folder. Board options from the earlier project documents (weather\_display\_design\_v2.md, project-description.md).
