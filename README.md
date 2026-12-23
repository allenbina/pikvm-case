# pikvm-case

A 3D-printed case for a DIY PiKVM: Raspberry Pi 3 Model B, C779 HDMI capture board,
YD-RP2040 (Pico clone) and a 0.96" OLED screen.

**Status (2026-12-23):** planning. There are measurements and sketches, but no CAD model yet.

## Start here

- [docs/dimensions.md](docs/dimensions.md): part sizes, where each came from, and what still needs measuring
- [docs/layout-ideas.md](docs/layout-ideas.md): every layout considered, with pros and cons
- [docs/sketches/](docs/sketches/): hand sketches and photos of the parts

## Design so far

The layout is **not chosen yet**. All the ideas are compared in [docs/layout-ideas.md](docs/layout-ideas.md).

Decided for any layout:

- No hinge.
- Corner posts run all the way down, and the cover screws straight into them, with no inserts.
- The screen is held with screws.

Proposed, not confirmed:

- HDMI, Pico USB and the Pi's USB/Ethernet all exit one wall.
- Openings on that wall are slots open at the edge, because the Pi's jacks stick out past its board.
- The Pico has no mounting holes, so it sits in a snug tray with two edge clips and a wall behind it.
- The Pico keeps its pins, with wires soldered to them.

Screw holes to try first (print a test post before the full case):

| Use | Screw | Hole | Post width |
|---|---|---|---|
| Lid | M3 | 2.6-2.8 mm | 8 mm |
| Pi and HDMI board | M2.5 | 2.1-2.2 mm | 6-7 mm |

## Setup

The case will be modeled in Python with [build123d](https://github.com/gumyr/build123d).
Everything installs into `.venv` inside this folder, which Git ignores. Do not install into the system Python.

Tested on 2026-12-23 on Windows 11 with Python 3.13 and build123d 0.15.0. The environment takes about 600 MB.

You need Python 3.12 or newer (the existing `.venv` uses 3.13). From the repo root in PowerShell:

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -c "from build123d import Box; print(Box(1, 2, 3).volume)"
```

Skip the first line if `.venv` already exists. The last line should print a volume of about 6.

On macOS or Linux (not tested), use `python3 -m venv .venv` and `.venv/bin/python`.

## Conventions

- Units are millimeters.
- Take part sizes from `docs/dimensions.md`. Do not build a tight fit on an "Estimate".
- Generated files (STL, STEP, renders) go in `out/`, which Git ignores.
- Slice with Bambu Studio or OrcaSlicer.
- Print a small test of any tight fit before the full case.
