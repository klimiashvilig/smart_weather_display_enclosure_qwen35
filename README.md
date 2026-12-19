# Weather Slab enclosure

These are FreeCAD scripts that build a 108 x 94.2 x 14.5 mm tilting enclosure for a WeAct 4.2 inch e-paper weather display. The full design specification lives in [docs/design.md](docs/design.md).

## Folder layout

- `docs/` — design documentation (`design.md`).
- `cad/` — one Python script per part, plus shared parameters.
- `prompts/` — prompt files for each build step.
- `out/` — generated STEP/STL exports (gitignored except `.gitkeep`).

## How to run

From the project root:

```
/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd cad/smoke_test.py
```

Note: `freecadcmd` / `FreeCADCmd` are not on `PATH` on this machine, and the system `python3` cannot import FreeCAD. The headless binary shipped inside the FreeCAD 1.1.1 app bundle above is the working command (verified with `cad/smoke_test.py`, which prints `OK`).