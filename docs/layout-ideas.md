# Layout ideas

Every layout considered so far, including the ones we may not use. **None is final yet.**

Case sizes are rough estimates in mm (width x depth x height), worked out from [dimensions.md](dimensions.md)
with 2 mm walls and room for posts and wires. They have not been checked in CAD.
"Front" is the side where the Pi's USB and Ethernet jacks come out.

| Layout | Rough size | Printed pieces | Main problem |
|---|---|---|---|
| 1. Three layers | not estimated | 3 | More pieces than layout 2 for no gain |
| 2. Two layers | 95 x 100 x 38 | 2 | Ribbon and screen wires tie the lid to the base |
| 3. Flat | 130 x 95 x 28 | 2 | Large, and the power plug is boxed in |
| 4. Middle plate | 75 x 100 x 46 | 3 | Plate has mounts on both faces |

## Starting thoughts: which way things face

- HDMI and the Pico's USB come out of the same side: [photo](sketches/00-ports-same-side.jpeg)
- The screen faces out of the power side: [photo](sketches/00-screen-on-power-side.jpeg)

## 1. Three layers

[Sketch](sketches/01-three-layer.jpeg). Pi and Pico at the bottom, HDMI board in the middle, screen on top.
Replaced by layout 2, which puts the HDMI board and screen on one lid.

## 2. Two layers

[Sketch](sketches/02-two-layer.jpeg). A deep box holds the Pi and Pico side by side. The HDMI board and screen screw to the
underside of a flat lid, which screws into four corner posts.

- Good: two simple pieces, both printable without supports.
- Bad: opening it means handling a lid attached by the ribbon and four wires.
- Bad: the HDMI board sits over the 16 mm tall USB jacks, which sets the height.

## 3. Flat

[Photo](sketches/03-flat.jpeg). Everything lies side by side on one base, with a cover on top.

- Good: the easiest to print, wire and repair. Nothing is stacked.
- Bad: the largest footprint.
- Bad: with its HDMI jack at the front, the HDMI board fills the area beside the Pi's power edge. The power jack ends up about
  35 mm inside the case, so it needs a deep notch or an internal extension.
- Bad: the screen cannot sit where the photo shows it, because the power plug needs that space. It would move to the cover.

## 4. Middle plate

[Photo of the parts](sketches/04-middle-plate-parts.jpeg) and [sketch](sketches/04-middle-plate-sketch.jpeg).
A flat plate in the middle carries the Pi on top and the HDMI board and Pico underneath. A top and a bottom cover close it.

- Good: the parts match in size. The HDMI board and Pico side by side are 57.9 wide, and the Pi is 56.
- Good: all the electronics stay on one plate, so both covers come off freely if the screen is not on one of them.
- Good: the power jack stays at the case wall.
- Good: the Pi's pin header is on the same side as the Pico, so the wires go around that one edge.
- Good: the ribbon wraps around the back edge. By the drawing it misses the microSD card.
- Bad: it is the tallest.
- Bad: mounts on both faces of the plate cannot both print without supports. Fix: print the Pi's posts on the plate, and use
  separate small spacers for the boards underneath.

To check on the real parts:

- Hang the HDMI board with its chips facing down. The ribbon should then wrap around without a twist.
- The ribbon needs to be about 120 mm or longer.

Screen options:

- In the top cover, behind the USB jacks. Easy to read, but its four wires tie the cover to the plate. A small plug fixes that.
- Upright on a wall, fixed to the plate. This keeps the covers free but needs more space.

## Small test prints to do first

These apply to every layout:

1. Pico tray with edge clips, in a few tolerances.
2. One screw post for each screw size.
3. The screen window and its four holes.
4. For layout 4: the bare plate with its holes, to check the ribbon and wire paths.
