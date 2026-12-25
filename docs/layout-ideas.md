# Layout ideas

Every layout considered so far, including the ones we may not use. **None is final yet.**

Case sizes are rough estimates in mm (width x depth x height), worked out from [dimensions.md](dimensions.md)
with 2 mm walls and room for posts and wires. Only layout 4 has been checked in CAD, as a rough mockup.
"Front" is the side where the Pi's USB and Ethernet jacks come out.

| Layout | Rough size | Printed pieces | Main problem |
|---|---|---|---|
| 1. Three layers | not estimated | 3 | More pieces than layout 2 for no gain |
| 2. Two layers | 95 x 100 x 38 | 2 | Ribbon and screen wires tie the lid to the base |
| 3. Flat | 130 x 95 x 28 | 2 | Large, and the power plug is boxed in |
| 4. Middle plate | 72 x 94 x 48 (mockup) | 3 plus 4 clamps | Plate needs supports |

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
- Bad: mounts on both faces of the plate cannot both print without supports. It prints upside down, with supports only between
  the Pi's side and the bed. The Pico holder prints without any.

To check on the real parts:

- Hang the HDMI board with its chips facing the plate. The ribbon then wraps around without a twist.
- The ribbon needs to be about 120 mm or longer, plus some slack.

Screen: it faces up, in the top cover, over the Pi's pin header, with its pins toward the outer wall. The plugs hang in the
open space beside the Pi. Its four wires tie the cover to the plate, so add a small plug.

### Mockup

These pictures show the earlier, shallower covers for soldered wires, and the screen's old spot.

![Closed, from the power and HDMI side](images/mockup-closed.jpg)
![Pulled apart](images/mockup-apart.jpg)

![Back, with the microSD opening](images/mockup-back.jpg)
![Underneath, bottom cover off](images/mockup-underneath.jpg)
![The Pi and its two clamps](images/mockup-pi-clamps.jpg)

Made by [cad/mockup.py](../cad/mockup.py) from simple blocks. No parts collide. The script also checks that each cover comes
off by itself, that the covers cannot slide sideways, that the Pi and HDMI board cannot move, that the microSD card slides out, and that the Pico is blocked in every direction. It includes the jumper
plugs, but wires are only blocks of space, and some heights are guesses, marked `GUESS` in the code.

How it goes together:

- The outer half of each cover's wall is a thin rim that drops over the edge of the plate, like a shoebox lid. The covers line
  themselves up. The gap between rim and plate is 0.2 per side.
- Each cover has its own three screws into the plate, so either one comes off without the other. All the boards stay on the plate.
  - Top: two from above, in the corners by the pin header, and one from the side, between the power and HDMI ports.
  - Bottom: three from below.
- PC screws do not fit through the boards' holes. Two corners of each board get a small clamp: its pin goes through the board's
  hole, and its screw goes into a post beside the board. The covers press on the other two corners.
- The Pi stands on 4 mm posts that are part of the plate. The HDMI board hangs on 7.5 mm posts, so its jack fits below the plate.
- The wall on the power side touches the Pi's edge, with openings for power, HDMI and audio. There is no room for posts there,
  which is why that side uses the sideways screw. Tongues on the bottom cover fill the openings below the jacks.
- Hooks under the plate were tried instead of the side screw. The cover would have to tilt on, and it jams against the USB jacks.
- The ribbon and the wires pass through notches in the edge of the plate, not holes. The covers' rims close them from outside.
- The microSD opening is 19.5 wide and about 14 tall, with a finger notch in the plate below the card. The card's end is about 3 in
  from the outside.
- The Pico snaps between two rails, past four small bumps. This copies the holder in the
  [Cosmos keyboard generator](https://github.com/rianadon/Cosmos-Keyboards), which lists this same board: 0.1 clearance per side,
  1.5 rails, bumps that stick in 0.75. Unlike Cosmos, the board hangs upside down here, so the bumps carry its weight.

- The screen has no screws of its own. It sits on four pegs under the lid, glass against the lid, and a U-shaped bracket behind it
  holds it there. The bracket takes two PC screws, in posts beside the screen. Use screws with 5 to 7 mm of thread there: longer
  ones reach the outside of the lid.

- An optional L-shaped hook hangs the case over a laptop's lid. It screws to the back end (the microSD end) with two PC screws, so
  the Ethernet, USB and HDMI end hangs down and the case lies flat against the lid. The slot is 13 wide and the lip reaches 10 down
  over the front.
- Both covers have holes for the hook. On the bottom cover the Pi's power port ends up on the right as you face the laptop, on the
  top cover on the left. The top cover then lies against the laptop, so it also has air slots in its pin header side.
- The HDMI (23 x 13) and USB-C (15 x 9) openings fit common cables' plug bodies with room to spare.

Watch out for:

- The screen's hole size (2.0), hole spacing (23.6) and lit area are read off photos or from a similar screen. Print `4-screen-*`
  before the top cover.
- Jumper plugs need deep covers: 38.5 inside above the plate's bottom face and 27 below it, for a case 70.3 tall. The plug length
  (14) is a guess and the bends are read off photos. With the wires soldered to the pins, 26 and 17 are enough (47.8 tall).
- The orange Pico wire has to go through the notch by the pin header, not around the USB-C end, or the cover pinches it.
- The ribbon (about 150, estimated from photos) stands in one tall loop under the lid, beside the screen.
- The Pi's power jack sits about 1.7 in from the outside. The opening is 13 x 10, so check that the plug body fits or stops short.
- The ribbon bends sharply at the back: there is about 1.5 mm between it and the wall.
- The top cover's posts have walls of about 1 mm around the screw head channel.
- The HDMI jack's height (6) and position are read off photos.
- With the covers off, only the clamps hold the boards. Do not push hard on plugs then.
- The corner by the audio and Ethernet jacks has no top screw. The rim keeps it in line, but nothing pulls it down.

### Versions

1. Printed 2026-12-23/24. The Pico fits well at 0.1 clearance. No available screw fit the M2.5 holes, and the ribbon needed a twist.
2. HDMI board flipped, Pi posts built in, clamps and holes for PC screws. Printed and assembled 2026-12-24, and the PiKVM works.
   The HDMI board's screws went straight through its own holes, so its two clamps are spare. The Pi was then screwed down the same way, at the two corners by the pin header. The two clamp posts by the Pi
   came out with their screw holes covered by one thin layer, which has to be poked through.
3. Next: deeper covers, so the jumper wires fit. The plate does not change.

## Small test prints to do first

The first four apply to every layout. Pieces 1, 2, 3 and 5 are made by [cad/prints.py](../cad/prints.py), see the [README](../README.md#test-prints):

1. Pico holder, with clearances of 0.1, 0.2 and 0.3 per side.
2. Screw posts, with three hole sizes for each screw.
3. A short piece of rim and plate edge, with gaps of 0.15, 0.2 and 0.3.
4. The screen window and its four holes.
5. For layout 4: the bare plate with its holes, to check the ribbon and wire paths.
