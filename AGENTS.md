# Working rules (read first in every session)
Project: FreeCAD (Python) model of a tilting e-paper weather display enclosure.
Full design: docs/design.md. Reference only; do not re-read it unless a prompt tells you to.
- Units are millimeters. Every dimension lives in cad/params.py. Part scripts contain no numeric dimension literals.
- Use the Part module only. No Sketcher, PartDesign, Draft or GUI calls. Scripts must run headless.
- One script per part in cad/. Each builds one solid and prints: isValid, volume, bounding box. Then it exports out/<name>.step and out/<name>.stl.
- Apply fillets and chamfers last, selected by edge geometry, inside try/except. If one fails, keep the plain solid and print a warning.
- Never edit cad/params.py or docs/design.md unless a prompt says so.
- If a requirement cannot be met, stop and report it. Do not invent dimensions.
- After each prompt: run the script, show its printed output, then make one commit named "P<n>: <short title>".
- Every cad script starts with: import os, sys / sys.path.insert(0, os.getcwd()) / from cad.params import * / from cad.helpers import *. Run scripts from the project root with the FreeCAD command written in README.md.
- Use the functions in cad/helpers.py (block, rbox, cyl, cut_all, fuse_all, chamfer_edges, fillet_edges, report, export). Do not re-implement them inside part scripts.
