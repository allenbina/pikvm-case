# pikvm-case

A 3D-printed case for a DIY PiKVM: Raspberry Pi 3 Model B, C779 HDMI capture board,
YD-RP2040 (Pico clone) and a 0.96" OLED screen.

**Status (2026-12-24):** planning. There are measurements, sketches and a rough block mockup. The first middle plate was printed and the Pico fits. The second version, with the HDMI board flipped and holes for PC screws, is printed and in use. The bottom cover and laptop hook are ready to print; the top cover waits for the screen test print.

## Start here

- [docs/dimensions.md](docs/dimensions.md): part sizes, where each came from, and what still needs measuring
- [docs/layout-ideas.md](docs/layout-ideas.md): every layout considered, with pros and cons
- [docs/sketches/](docs/sketches/): hand sketches and photos of the parts

## Design so far

The leading layout is the **middle plate**, with the screen facing up. It is not final. All the ideas are compared in [docs/layout-ideas.md](docs/layout-ideas.md).

Decided for any layout:

- No hinge.
- Screws go straight into plastic posts, with no inserts.
- The top and bottom covers each have their own screws into the middle plate.
- The screen sits on pegs under the lid, held by a bracket with two PC screws.

Proposed, not confirmed:

- HDMI, Pico USB and the Pi's USB/Ethernet all exit one wall.
- Openings on that wall are slots open at the edge, because the Pi's jacks stick out past its board.
- The Pico has no mounting holes, so it snaps into a holder like the one in the Cosmos keyboard generator.
- The Pico keeps its pins. The covers are deep enough for jumper wires; soldered wires would allow a case 20 mm shorter.

Screws: short ones from a PC build kit, #6-32 (coarse thread, hex head) or M3 (fine thread). Both are too thick for the 2.75 mm
holes in the Pi and HDMI board, so printed clamps hold the boards and the screws go in beside them.

| Screw | Hole it cuts into | Hole it passes through |
|---|---|---|
| #6-32 | 3.15 mm | 3.9 mm |
| M3 | 2.7 mm | 3.9 mm |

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

## Build the mockup

```powershell
.venv\Scripts\python cad\mockup.py
```

It takes about 20 seconds, prints the case size, any collisions and whether each cover comes off, and writes two files:

- `out/mockup.html`: a 3D viewer. Open it in a browser.
- `out/mockup.step`: opens in Fusion and other CAD programs.

Positions and sizes are set at the top of [cad/mockup.py](cad/mockup.py).

## Test prints

```powershell
.venv\Scripts\python cad\prints.py
```

This writes one STL per piece to `out/print/`, already turned the right way up. Only the middle plate needs supports.

For Bambu Studio and an A1 mini with the 0.4 nozzle, this packs the pieces into project files with the settings included:

```powershell
.venv\Scripts\python cad\bambu.py
```

It writes `screw-test`, `plate-6-32`, `plate-M3`, `screen-test`, `bottom-cover`, `laptop-hook` and `fit-tests` files, each for PLA and PETG, to `out/print/`. For another printer, change
the preset names at the top of [cad/bambu.py](cad/bambu.py), or open the STLs and set it by hand.

Settings: 0.2 mm layers, 4 walls, 25% infill (the plate also gets supports from the bed only, and a 4 mm brim), and the same plastic and printer as the final case.

| Files | What to check |
|---|---|
| `0-screw-test` | Which hole grips without cracking. Front row #6-32: 3.0, 3.15, 3.3. Back row M3: 2.6, 2.7, 2.8 |
| `1-middle-plate-*`, `1-clamps` | All boards mount, the ribbon and wires reach through their notches |
| `2-pico-holder-gap-*` | Which gap lets the Pico snap in and stay put. The plate uses 0.1 |
| `4-screen-test`, `4-screen-bracket` | The screen drops onto the pegs, the window shows the whole picture, and the bracket holds it |
| `5-bottom-cover` | Closes over the wires, and the HDMI and USB-C plugs go all the way in |
| `6-laptop-hook` | Slides over the laptop's lid. Screws with 5 to 9 mm of thread |
| `3-rim-plate-corner`, `3-rim-cover-corner-gap-*` | Which gap slides together without force or rattle. The case uses 0.2 |

Dots mark the sizes: one dot is the first size listed, three dots the last.

The plate takes ten screws: four for the clamps and six for the covers. Use ones with 5 to 9 mm of thread. Turn them by hand and
stop when snug. When putting one back, turn it backward until it clicks into its old thread.
To change a gap, edit `FIT`, `RIM_GAP` or `HOLES` in `cad/mockup.py` and run both scripts again.

## Conventions

- Units are millimeters.
- Take part sizes from `docs/dimensions.md`. Do not build a tight fit on an "Estimate".
- Generated files (STL, STEP, renders) go in `out/`, which Git ignores.
- Slice with Bambu Studio or OrcaSlicer.
- Print a small test of any tight fit before the full case.
