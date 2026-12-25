# Design history

How the case got to its current shape, oldest first. The layouts considered before the first model are in
[layout-ideas.md](layout-ideas.md), and the current design is in the [README](../README.md).

## 1. First model

A plate in the middle carries the Pi on top and the HDMI board and Pico underneath, with four corner screws through both covers.

![First model, see-through](history/01-first-model.jpg)

**Changed because** one set of screws held everything, so opening one side freed the other.

## 2. Rims and separate screws

Each cover got its own screws and a thin rim that drops over the plate, so the covers line themselves up. There is no room for a
post by the power and HDMI ports, so that side uses a screw from the side.

![Rims and the side screw, pulled apart](history/02-rims-and-side-screw.jpg)

## 3. First prints

The bare plate, plus small pieces to test the Pico holder, the screw holes and the rim.

![The first plate and the fit tests](history/03-first-prints.jpg)

**Learned:** the Pico fits well with 0.1 mm of clearance. No screws on hand fit the small M2.5 holes, and the ribbon had to twist.

## 4. HDMI board flipped, holes for PC screws

Turning the HDMI board over removed the twist. The holes grew to fit #6-32 and M3 screws from a PC build kit, and small clamps were
added because those screws looked too thick for the boards' holes.

![Version 2, pulled apart](history/04-flipped-hdmi-board.jpg)
![The Pi and its two clamps](history/04-clamps.jpg)

**Learned:** two screws per board went straight through the boards' own holes, so the clamps were not needed. This plate is the one
in use.

## 5. Deeper covers

The covers had been sized for soldered wires. Jumper plugs stand much taller, so the case grew from 48 to 70 mm.

![Side view: the red blocks are plugs and wires](history/05-deeper-covers.jpg)

The screen also moved over the Pi's pin header, so its plugs hang in the open space beside the Pi.

![The screen over the pin header](history/06-screen-over-header.jpg)

## 6. Holding the screen

No screws were small enough for the screen, so it sits on four pegs. The first bracket had feet, legs and six holes.

![The shaped bracket](history/07-shaped-screen-bracket.jpg)

**Changed because** it was overbuilt. A flat bar with two holes does the same job. The pegs also got thinner, after the hole size was
read off a photo.

![The flat bar](images/mockup-screen.jpg)

## 7. Hanging it on a laptop

The first hook was J-shaped and screwed to the bottom cover's large face.

![The J hook](history/08-j-hook.jpg)

**Changed because** screwing it to the end of the case makes it a simple L. That takes 8 g of plastic instead of 19, and the case
lies flat against the lid. Both covers have the holes, which lets the power port face either way.

![The L hook](history/09-l-hook.jpg)

## 8. Finished case

The top cover was printed and the case closed up on 2026-12-25, with the PiKVM working inside. The first start failed with the target
computer's HDMI and USB-C already plugged in, so the README now has a [starting order](../README.md#starting-it).

The hook fits over a laptop's lid and holds the case there.

![The finished case hanging on a laptop](photos/hanging-screen.jpg)

## Web pages

GitHub shows these as code. Download or clone the repo, then open them in a browser.

- [case-viewer.html](pages/case-viewer.html): the current case in 3D. Turn it, pull it apart and hide pieces.
- [case-viewer-version-2.html](pages/case-viewer-version-2.html): the same for version 2, with the shallower covers.
- [wiring-guide.html](pages/wiring-guide.html): how the Pico's power and sense wires connect, and how the clamps worked.
