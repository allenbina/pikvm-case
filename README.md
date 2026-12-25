# pikvm-case

A 3D-printed case for a DIY PiKVM: Raspberry Pi 3 Model B, C779 HDMI capture board,
YD-RP2040 (Pico clone) and a 0.96" OLED screen.

**Status (2026-12-25):** the case is printed and assembled, and the PiKVM works in it. The hook holds it on a
laptop's lid. [See the photos](#photos).

## Start here

- [docs/dimensions.md](docs/dimensions.md): part sizes, where each came from, and what still needs measuring
- [docs/layout-ideas.md](docs/layout-ideas.md): every layout considered, with pros and cons
- [docs/history.md](docs/history.md): earlier designs, with pictures, and why each one changed
- [docs/pages/](docs/pages/): web pages to open in a browser: a 3D viewer of the case and a wiring guide
- [docs/sketches/](docs/sketches/): hand sketches and photos of the parts
- [docs/photos/](docs/photos/): photos of the finished case

## Design

A plate in the middle carries all the boards, and a top and a bottom cover close over it. The other layouts considered are in
[docs/layout-ideas.md](docs/layout-ideas.md).

- No hinge. Each cover has its own three screws into the plate, so either one comes off alone.
- Screws go straight into plastic, with no inserts.
- The HDMI input, the Pico's USB-C and the Pi's USB and Ethernet all exit one wall. Power is on the side next to it.
- The Pico has no mounting holes, so it snaps into a holder like the one in the Cosmos keyboard generator.
- The screen faces up. It sits on pegs under the lid, with a flat bar behind it.
- The covers are deep enough for jumper wires. Soldered wires would allow a case about 20 mm shorter.
- An optional hook hangs the case over a laptop's lid. It fits either cover.

Screws: short ones from a PC build kit, #6-32 (coarse thread, hex head) or M3 (fine thread). The bottom cover, top cover and hook
print files are for #6-32. On the built one, two #6-32 screws per board went straight through the board's own holes, so the four
printed clamps that come with the plate are spare.

| Screw | Hole it cuts into | Hole it passes through |
|---|---|---|
| #6-32 | 3.15 mm | 3.9 mm |
| M3 | 2.7 mm | 3.9 mm |

## Starting it

Start the PiKVM on the Pi's own power first. Once its screen is on, plug in the target computer's HDMI, then USB-C. The web page can take
a few minutes to load.

The built one once failed to start with both cables already plugged in, and started fine without them. The cause has not been found.
One suspect is power leaking in from the target computer, so check the diode between the Pi's 5V and the Pico first: the
[wiring guide](docs/pages/wiring-guide.html) shows which way it faces.

## Setup

The case is modeled in Python with [build123d](https://github.com/gumyr/build123d).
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

## Build the model

```powershell
.venv\Scripts\python cad\mockup.py
```

It takes about a minute, prints the case size and the result of every fit check, and writes two files:

- `out/mockup.html`: a 3D viewer. Open it in a browser.
- `out/mockup.step`: opens in Fusion and other CAD programs.

Positions and sizes are set at the top of [cad/mockup.py](cad/mockup.py).

## Print files

```powershell
.venv\Scripts\python cad\prints.py
```

This writes one STL per piece of the case to `out/print/`, already turned the right way up. Only the middle plate needs supports.

For Bambu Studio and an A1 mini with the 0.4 nozzle, this packs the pieces into project files with the settings included:

```powershell
.venv\Scripts\python cad\bambu.py
```

It writes these to `out/print/`, set up for SUNLU PLA+ 2.0. Add `PETG` for that plastic instead:

| Print | Time | Plastic | What to check |
|---|---|---|---|
| `plate-6-32` | 1 h 16 min | 31 g | All boards mount, and the ribbon and wires reach through their notches |
| `bottom-cover` | 1 h 12 min | 42 g | Closes over the wires, and the HDMI and USB-C plugs go all the way in |
| `screen-test` | 18 min | 5 g | The screen drops onto the pegs, and the window shows the whole picture |
| `top-cover` | 1 h 35 min | 46 g | Drops over the ports and wires. Includes the screen bar |
| `laptop-hook` | 32 min | 8 g | Slides over the laptop's lid |

For another printer or filament, change the preset names at the top of [cad/bambu.py](cad/bambu.py), or open the STLs and set it by hand.
Settings: 0.2 mm layers, 4 walls and 25% infill. The plate also gets supports from the bed only and a 4 mm brim, and the hook a brim.

### Optional fit tests

Only needed for other screws, another plastic or another printer. Make the pieces first, then the Bambu files by name:

```powershell
.venv\Scripts\python cad\prints.py 0- 2- 3- M3 1-clamps
```

```powershell
.venv\Scripts\python cad\bambu.py screw-test fit-tests plate-M3
```

| Name for `bambu.py` | STL files | What to check |
|---|---|---|
| `screw-test` | `0-screw-test` | Which hole grips without cracking. Front row #6-32: 3.0, 3.15, 3.3. Back row M3: 2.6, 2.7, 2.8 |
| `fit-tests` | `2-pico-holder-gap-*` | Which gap lets the Pico snap in and stay put. The plate uses 0.1 |
| `fit-tests` | `3-rim-plate-corner`, `3-rim-cover-corner-gap-*` | Which gap slides together without force or rattle. The case uses 0.2 |
| `plate-M3` | `1-middle-plate-M3`, `1-clamps` | The plate with holes for M3 screws |

Dots mark the sizes: one dot is the first size listed, three dots the last.

### Screws

The case takes 12: four for the boards, six for the covers and two for the screen bar. The hook takes two more. Use ones with 5 to
9 mm of thread, but no more than 7 for the screen bar. Turn them by hand and
stop when snug. When putting one back, turn it backward until it clicks into its old thread.
To change a gap, edit `FIT`, `RIM_GAP` or `HOLES` in `cad/mockup.py` and run both scripts again.

## Conventions

- Units are millimeters.
- Take part sizes from `docs/dimensions.md`. Do not build a tight fit on an "Estimate".
- Generated files (STL, STEP, renders) go in `out/`, which Git ignores.
- Slice with Bambu Studio or OrcaSlicer.
- Print a small test of any tight fit before the full case.

## Photos

### Before: the bare parts

![The Pi, HDMI board, Pico and screen joined by loose wires](docs/sketches/03-flat.jpeg)

### After: in the case, hanging on a laptop

![The case on the back of a laptop's lid, with its screen on](docs/photos/hanging-screen.jpg)

HDMI and USB-C plug in from below, next to the Pi's Ethernet and USB jacks:

![HDMI and USB-C plugged in below the Ethernet and USB jacks](docs/photos/ports.jpg)

The hook, held by two PC screws, and the microSD opening:

![The hook over the lid, seen from above](docs/photos/hook-from-above.jpg)

The side with the Pi's power:

![The side with the power, HDMI-out and audio openings](docs/photos/power-side.jpg)

All that shows from the front:

![The hook's lip over the top edge of the laptop](docs/photos/hook-from-the-front.jpg)
