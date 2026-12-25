# Part dimensions

All sizes are in mm. The **Status** column says how far to trust each number:

- **Drawing**: printed on a dimensioned drawing.
- **DXF**: read from the shapes in the official DXF file.
- **Derived**: calculated from drawing numbers.
- **Scaled**: read off a drawing by proportion, so good to about 0.5 mm.
- **Estimate**: from a listing or a similar part. Do not design a tight fit around it.
- **Measured**: checked with calipers on the real part. Nothing has this status yet.
- **Fits**: the printed part made to this size fits the real board.
- **Photo**: read off a photo of the real part, so good to about 0.5 mm.

## Raspberry Pi 3 Model B v1.2

Source: official drawing, [PDF](https://datasheets.raspberrypi.com/rpi3/raspberry-pi-3-b-mechanical-drawing.pdf) and [DXF](https://pip-assets.raspberrypi.com/categories/520-raspberry-pi-3-model-b/documents/RP-008334-DS-1-raspberry-pi-3-b-mechanical-drawing.dxf).

Position origin: the board corner nearest the micro-USB power jack, seen from above.
X runs along the 85 mm edge toward the USB jacks. Y runs along the 56 mm edge toward the pin header.

| What | Value | Status |
|---|---|---|
| Board | 85 x 56, corner radius 3 | Drawing |
| Mounting holes | 4, diameter 2.75 (+/- 0.05), for M2.5 screws | Drawing |
| Hole spacing | 58 x 49 | Drawing |
| Hole centers (X, Y) | (3.5, 3.5) (61.5, 3.5) (3.5, 52.5) (61.5, 52.5) | Derived |
| Clear pad around each hole | diameter 6 | Drawing |

Connectors on the power edge (Y = 0):

| Connector | Center X | Width (DXF) | Height above board | Sticks out past edge (DXF) |
|---|---|---|---|---|
| Micro-USB power | 10.6 (Drawing) | 8 | not given, **measure** | 1.2 |
| HDMI out (unused) | 32 (Drawing) | 14.4 | 6.5 (Drawing) | 1.5 |
| Audio (unused) | 53.5 (Drawing) | 7 | 6 (Drawing) | 2.5 |

Connectors on the USB/Ethernet edge (X = 85):

| Connector | Center Y | Width (DXF) | Height above board | Sticks out past edge (DXF) |
|---|---|---|---|---|
| Ethernet | 10.25 (Drawing) | 15.5 | 13.5 (Drawing) | 2 |
| USB pair 1 | 29 (Drawing) | 14 | 16 (Drawing) | 2 |
| USB pair 2 | 47 (Drawing) | 14 | 16 (Drawing) | 2 |

Other parts:

| What | Value | Status |
|---|---|---|
| Camera connector (ribbon to the HDMI board) | X = 45, Y = 11.5, height 5.5 | Derived / Drawing |
| Pin header height, no wires fitted | 8.5 | Drawing |

The microSD card is under the board at the X = 0 end and needs an opening or finger room.
The DXF has a shape that looks like the card, 11 wide, centered on Y = 28 and sticking out 2.3. Check this on the real board.

## HDMI capture board: C779

Source: size drawing on [BliKVM's C779 page](https://www.blikvm.com/docs/device-guides/C779/).

| What | Value | Status |
|---|---|---|
| Board | 50 x 35, corner radius 3 | Drawing |
| Mounting holes | 4, diameter 2.75, for M2.5 screws | Drawing |
| Hole spacing | 43 x 28 | Drawing |
| Hole centers from each edge | 3.5 | Derived |
| HDMI jack height | about 6 | Photo |
| HDMI jack center, from the outer long edge | about 18.7 | Photo |
| HDMI jack overhang | about 2 | Photo |

## Pico clone: YD-RP2040

Source: metric size drawing, [PDF](https://github.com/initdc/YD-RP2040/blob/HEAD/YD-RP2040-Metric-SIZE.pdf) and [JPG](https://github.com/initdc/YD-RP2040/blob/HEAD/YD-RP2040-Metric-SIZE.jpg),
from [initdc/YD-RP2040](https://github.com/initdc/YD-RP2040) (an unofficial collection).
The board was identified from photos by its labels, buttons and layout. An official Pico model will not fit: that board is 51 x 21.

| What | Value | Status |
|---|---|---|
| Board | 53.34 x 22.86 | Drawing. Fits |
| Mounting holes | none | Drawing |
| Pin rows | 2 rows of 20, 17.78 apart, 48.26 long | Drawing |
| Pin row center to long edge | 2.54 | Derived |
| Board edge free for clips | about 1 per side | Estimate |
| USB-C position | centered on the 22.86 edge | Scaled |
| Board thickness | 1.57 | Listed by [Cosmos](https://github.com/rianadon/Cosmos-Keyboards) for this board. Fits |
| USB-C height and overhang | unknown | **Measure** |
| Pin length below the board | unknown | **Measure** |

The four debug pins stick out of the end opposite the USB-C jack.

## Screen: 0.96" OLED, 4-pin I2C

No drawing was found for this exact module. Makers sell this screen on boards from 26 to 33 wide, so the hole spacing was checked on a
photo of the real one, using its pins (2.54 apart) as a ruler.

| What | Value | Status |
|---|---|---|
| Board | 27.3 x 27.3 ([Winstar](https://www.winstar.com.tw/products/oled-module/graphic-oled-display/4-pin-oled.html)) | Estimate |
| Glass | 26.7 x 19.26 x 1.45 ([ER-OLED0.96-1](https://web.eng.fiu.edu/watsonh/intromicros/M14-I2C/ER-OLED0.96-1_Series_Datasheet.pdf)) | Estimate |
| Lit area | 21.74 x 10.86 (same in every listing) | Estimate |
| Lit area center, from the middle of the holes toward the pins | about 2.2 | Photo |
| Hole spacing | 23.6 x 23.6 ([Studio Pieters](https://www.studiopieters.nl/ssd1306-oled-display-complete-guide/)) | Photo. Fits |
| Hole diameter | about 1.9 | Photo. Fits 1.5 pegs |
| Pin spacing | 2.54 | Estimate |

## Never measured

The built case works without these. Measure them before making a tighter one.

- Pi: micro-USB jack height, and how far the microSD card sticks out
- Pico: USB-C height and overhang, and pin length below the board
- Ribbon cable: about 150 long, read off photos

## Sketches

See [layout-ideas.md](layout-ideas.md).

## Reference drawings

The drawings belong to their publishers, so this repo links to them instead of including copies.
Save local copies in `docs/drawings/`, which Git ignores.
