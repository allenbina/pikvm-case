"""Rough mockup of the middle-plate layout (layout 4 in docs/layout-ideas.md).

Not ready to print. The parts are simple blocks and most fits have no
tolerances yet. It is for checking size and collisions.

Run from the repo root:  .venv\\Scripts\\python cad\\mockup.py
Writes out/mockup.html (3D viewer) and out/mockup.step.

Axes: X = toward the front (USB/Ethernet/HDMI side), Y = from the Pi's power
edge toward its pin header, Z = up. The plate spans Z 0 to PLATE. The Pi's
corner is at X = Y = 0, so X and Y match the tables in docs/dimensions.md.
"""

import json
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path

from build123d import (Align, Axis, Box, Compound, Cone, Cylinder, Location, Plane,
                       Polygon, export_step, extrude, fillet, mirror)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out"

# --- case -----------------------------------------------------------------
WALL = 2.4
PLATE = 3.0
IN_X = (-3.0, 86.0)        # inside of the case: a sliver for the ribbon at the back
IN_Y = (-0.5, 67.0)        # Pi's ports at the wall, wires and posts opposite
# Deep enough for jumper wires. With wires soldered on, 26 and -17 are enough.
TOP_IN = 38.5              # inside of the top cover
BOT_IN = -27.0             # inside of the bottom cover
PLUG = 14.0                # GUESS: length of a jumper plug, standing on the pin strip
BEND = 5.8                 # wire bend above the Pi's plugs, read off photos
BEND_LOW = 3.0             # wire bend below the Pico's plugs, read off photos
# The outer half of each cover's wall is a rim that drops over the plate's
# edge, so the covers line themselves up.
RIM = 1.2                  # rim thickness
RIM_GAP = .2               # clearance between rim and plate, per side
SPLIT = 1.5                # height where the two rims almost meet
# Screws: the short ones from a PC build set (about 5 to 6 long), M3 or #6-32.
# Top cover: two from above on the pin header side, and one from the side,
# between the power and HDMI ports. Bottom cover: three from below.
HOLES = {"M3": 2.7, "6-32": 3.15}   # hole each one cuts its thread into
CLEAR = 3.9                # hole either one passes through
HEAD = 8.4                 # room for either head
HEAD_H = 3.0
POST_D = 10.4
LEG_D = 8.0
LEG_END = -14.5            # the plate's legs stand on posts in the bottom cover
POSTS = [(.25, 64.25), (83.25, 64.25)]
SIDE_X = 20.65             # leg under the ports, shared by the side screw
LEGS = POSTS + [(SIDE_X, 2.9)]
TAB = (16.6, 24.7)         # part of the top cover that the side screw holds
SIDE_Z = -3.5
# Notches in the plate's edge, closed by the covers' rims
RIBBON_NOTCH = (2, 21)     # along Y, in the back edge
CARD_NOTCH = (20.5, 40)    # finger room for the microSD card
WIRE_NOTCH = (20, 60)      # along X, in the pin header edge
WIRE_NOTCH_Y = 62.4
# Port openings on the Pi's power side: from X, to X, bottom, top
PORTS = [(4.1, 17.1, 5.5, 15.5),       # power: room for the plug body
         (24.2, 39.8, 7.8, 16),        # HDMI out
         (49.5, 57.5, 7.8, 15.6)]      # audio

HDMI_PLUG = (23, 13)       # openings for the plastic body of common cables, with room to spare
USBC_PLUG = (15, 9)
# Laptop hook: optional, an L that screws to the case's back end (the microSD end), which
# points up when the case hangs. It fits either cover: that picks which side power is on.
HOOK_SLOT = 13.0           # just over 1/2 inch; most laptop lids are 4 to 9 thick
HOOK_LIP = 10.0            # how far it reaches down over the front of the laptop's screen
HOOK_T = 4.0
HOOK_Y = (19, 59)
HOOK_SCREWS = (26, 52)     # along Y
HOOK_IN = 9.0              # screws sit this far in from the cover's outside face

# --- part positions -------------------------------------------------------
PI_Z = PLATE + 4.0         # Pi sits on 4 mm posts
PI_T = 1.6                 # GUESS: board thickness
PI_HOLES = [(3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5)]
HD_X, HD_Y = 35.5, 0.0     # HDMI board corner (50 x 35)
HD_T = 1.6
HD_JACK = 6.0              # GUESS: height of its HDMI jack
HD_GAP = 7.5               # its chips face the plate, so the jack fits here
PICO_X, PICO_Y = 30.66, 36.8
PICO_L, PICO_W = 53.34, 22.86
PICO_T = 1.57              # Cosmos lists this for the same board
PICO_GAP = 4.0             # room for the USB-C jack above the board
# Pico holder numbers used by Cosmos (github.com/rianadon/Cosmos-Keyboards)
FIT, RAIL, BUMP, BUMP_H = .1, 1.5, .75, 1.0
OLED_X, OLED_Y = 18.85, 34.7   # over the pin header, so its plugs hang beside the Pi (read off photos)
OLED = 27.3
OLED_T = 1.6               # GUESS: screen board thickness
OLED_HOLES = 23.6 / 2      # hole centers, from the middle of the board
OLED_HOLE = 2.0            # hole diameter, read off a photo
LIT = 1.7                  # lit area sits this far toward the pins, read off a photo
# The screen hangs on four pegs, and a bracket behind it holds it there
STAND = 1.6                # shoulder of each peg: room for the glass
PEG = 1.8
BR_PAD, BR_T = 1.5, 2.4    # the bracket's feet (they clear the parts on the board), and its thickness
BR_SCREWS = [(OLED_X + OLED / 2 + a, OLED_Y + OLED / 2 - 4) for a in (-19, 19)]
# --- clamps ---------------------------------------------------------------
# PC screws are too thick for the boards' 2.75 holes. Two corners of each board
# get a printed clamp: a pin through the board's hole, and a screw beside the
# board. The covers press on the other two corners.
CLAMP = 2.2                # thickness
PIN_D, PIN_HOLE = 2.5, 2.9
BOSS_D = 7.2
SQUEEZE = .3               # screw posts stop this far short, so the clamp presses
PAD_GAP = .2               # between the covers' pads and the boards
HD_HOLES = [(HD_X + a, HD_Y + b) for a in (3.5, 46.5) for b in (3.5, 31.5)]
# hole in the board, screw, and the arm between them
PI_CLAMPS = [((3.5, 52.5), (10.2, 60.2), [(.6, 6.4, 52.5, 58.6), (3.5, 10.2, 56.6, 58.6)]),
             ((61.5, 52.5), (64.2, 60.2), [(58.6, 64.4, 52.5, 60.2)])]
HD_CLAMPS = [((39, 3.5), (31.6, 4.0), [(31.6, 39, .5, 6.1)]),
             ((39, 31.5), (31.6, 31.2), [(31.6, 39, 28.6, 34)])]


def box(x0, x1, y0, y1, z0, z1):
    return Location((x0, y0, z0)) * Box(x1 - x0, y1 - y0, z1 - z0,
                                        align=(Align.MIN,) * 3)


def cyl(x, y, z0, z1, d):
    return Location((x, y, z0)) * Cylinder(
        d / 2, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN))


def drill(x, y, z0, z1, d):
    """Blind hole from z0 to z1 with a pointed end, so it prints without support."""
    up = 1 if z1 > z0 else -1
    tip = Location((x, y, z1), (0 if up > 0 else 180, 0, 0)) * Cone(
        d / 2, .1, d / 2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return cyl(x, y, min(z0, z1), max(z0, z1), d) + tip


def head_channel(x, y, z0, z1, end):
    """Screw head channel from z0 to z1, then the screw's hole on to end. The two
    thin steps between them let the printer bridge the shelf without support."""
    up = 1 if z1 > z0 else -1
    a, b, r = z1 + up * .2, z1 + up * .4, CLEAR / 2
    span = lambda p, q: (min(p, q), max(p, q))
    c = cyl(x, y, *span(z0, z1), HEAD) + cyl(x, y, *span(z1 - up * .1, end), CLEAR)
    c += box(x - r, x + r, y - 5, y + 5, *span(z1 - up * .1, a)) & cyl(x, y, *span(z1 - up, end), HEAD)
    return c + box(x - r, x + r, y - r, y + r, *span(z1 - up * .1, b))


def rounded(x0, x1, y0, y1, z0, z1, r):
    b = box(x0, x1, y0, y1, z0, z1)
    return fillet(b.edges().filter_by(Axis.Z), r)


def cut(shape, tools):
    for t in tools:
        shape = shape - t
    return shape


def join(shape, tools):
    for t in tools:
        shape = shape + t
    return shape


OUTER = (IN_X[0] - WALL, IN_X[1] + WALL, IN_Y[0] - WALL, IN_Y[1] + WALL)


def shell(z0, z1, in0, in1):
    return rounded(*OUTER, z0, z1, 4) - rounded(*IN_X, *IN_Y, in0, in1, 2)


def inset(d, z0, z1):
    """The case outline, shrunk by d."""
    return rounded(OUTER[0] + d, OUTER[1] - d, OUTER[2] + d, OUTER[3] - d,
                   z0, z1, 4 - d)


def side_hole(d, y0, y1):
    return Location((SIDE_X, y0, SIDE_Z), (-90, 0, 0)) * Cylinder(
        d / 2, y1 - y0, align=(Align.CENTER, Align.CENTER, Align.MIN))


def top_cover(screw="6-32"):
    t = shell(PLATE, TOP_IN + WALL, PLATE, TOP_IN)
    t += inset(0, SPLIT + .1, PLATE) - inset(RIM, SPLIT, PLATE)
    t = join(t, [cyl(x, y, PLATE, TOP_IN, POST_D) for x, y in POSTS])
    t = cut(t, [head_channel(x, y, TOP_IN + 3, PLATE + 2.2, PLATE - 1) for x, y in POSTS])
    # tab for the side screw
    # screen: window, four pegs, and two posts for the bracket's screws
    cx, cy = OLED_X + OLED / 2, OLED_Y + OLED / 2
    t -= box(cx - 12, cx + 12, cy + LIT - 6.5, cy + LIT + 6.5, TOP_IN - 1, TOP_IN + 3)
    for x, y in peg_spots():
        t += cyl(x, y, TOP_IN - STAND, TOP_IN, 3.2)
        t += cyl(x, y, TOP_IN - STAND - OLED_T - 1.2, TOP_IN - STAND, PEG)
    back = TOP_IN - STAND - OLED_T - BR_PAD
    t = join(t, [cyl(x, y, back + SQUEEZE, TOP_IN, LEG_D) for x, y in BR_SCREWS])
    t = cut(t, [cyl(x, y, back - 1, TOP_IN + .8, HOLES[screw]) for x, y in BR_SCREWS])
    # front openings run down to the edge, so the cover drops over the jacks
    front = (IN_X[1] - 1, IN_X[1] + WALL + 1)
    pz = PI_Z + PI_T
    for y, w, hgt in ((10.25, 15.5, 13.5), (29, 14, 16), (47, 14, 16)):
        t -= box(*front, y - w / 2 - .6, y + w / 2 + .6, 0, pz + hgt + .6)
    # the HDMI and USB-C cables' plugs reach up past the bottom edge
    for y, (w, h), z in PLUGS:
        t -= box(*front, y - w / 2, y + w / 2, -1, z + h / 2)
    for a, b, _, top in PORTS:
        t -= box(a, b, OUTER[2] - 1, IN_Y[0] + .2, 0, top)
    # tab for the side screw
    t += box(*TAB, OUTER[2], IN_Y[0], -7.8, PORTS[0][2])
    t -= side_hole(CLEAR, OUTER[2] - 1, IN_Y[0] + 1)
    # ribs that press on the Pi's two corners by the ports
    for a, b in ((1, 4), (58.4, 64.6)):
        t += box(a, b, IN_Y[0] - .1, 2.9, PI_Z + PI_T + PAD_GAP, TOP_IN + .1)
    # microSD card
    t -= box(OUTER[0] - 1, IN_X[0] + .5, *CARD_NOTCH, 0, 16)
    t = hook_posts(t, TOP_IN, TOP_IN + WALL - HOOK_IN, screw)
    # air slots in the pin header side, for when the lid's own slots face a laptop
    for i in range(5):
        t -= box(20 + i * 6, 22.5 + i * 6, IN_Y[1] - .5, OUTER[3] + 1, 12, 30)
    # air slots beside the screen
    for i in range(5):
        t -= box(10, 50, 5 + i * 5.5, 7.5 + i * 5.5, TOP_IN - 1, TOP_IN + 3)
    return t


def hook_posts(cover, inside, z, screw):
    """Screw holes for the laptop hook in a cover's back end. The posts behind them
    reach the cover's floor, so they print without support."""
    x = IN_X[0]
    for y in HOOK_SCREWS:
        cover += box(x - .1, x + 5, y - 4, y + 4, min(z, inside), max(z, inside))
        cover += Location((x - .1, y, z), (0, 90, 0)) * Cylinder(4, 5.1, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return cut(cover, [Location((OUTER[0] - 1, y, z), (0, 90, 0)) * Cylinder(
        HOLES[screw] / 2, 7.2, align=(Align.CENTER, Align.CENTER, Align.MIN)) for y in HOOK_SCREWS])


def peg_spots():
    cx, cy, h = OLED_X + OLED / 2, OLED_Y + OLED / 2, OLED_HOLES
    return [(cx + a, cy + b) for a in (-h, h) for b in (-h, h)]


def bracket():
    """U-shaped, open toward the screen's plugs. Its feet press on the corners."""
    cx, cy = OLED_X + OLED / 2, OLED_Y + OLED / 2
    feet = TOP_IN - STAND - OLED_T
    z0, z1 = feet - BR_PAD - BR_T, feet - BR_PAD
    b = box(cx - 14.3, cx + 14.3, cy - 14.3, cy - 1, z0, z1)
    b = join(b, [box(cx + s * 11.55 - 2.75, cx + s * 11.55 + 2.75, cy - 2, cy + 14.3, z0, z1)
                 for s in (-1, 1)])
    b += box(cx - 19, cx + 19, cy - 8, cy, z0, z1)
    b = join(b, [cyl(x, y, z0, z1, 8) for x, y in BR_SCREWS])
    b = join(b, [cyl(x, y, z1, feet, 5) for x, y in peg_spots()])
    b = cut(b, [cyl(x, y, z0 - 1, z1 + 1, CLEAR) for x, y in BR_SCREWS])
    b = cut(b, [cyl(x, y, z0 - 1, feet + 1, 2.4) for x, y in peg_spots()])
    heads = Compound([cyl(x, y, z0 - HEAD_H, z0, 8) for x, y in BR_SCREWS])
    return b, heads


def bottom_cover(screw="6-32"):
    b = shell(BOT_IN - WALL, 0, BOT_IN, 0)
    b += inset(0, 0, SPLIT - .1) - inset(RIM, -1, SPLIT)
    b = join(b, [cyl(x, y, BOT_IN, LEG_END, POST_D) & rounded(*IN_X, *IN_Y, BOT_IN, LEG_END, 2)
                 for x, y in LEGS])
    # pads that press on the HDMI board's two corners by its jack
    b += box(79, 85.4, IN_Y[0] - .1, 6, BOT_IN - .1, -HD_GAP - HD_T - PAD_GAP)
    b += cyl(*HD_HOLES[3], BOT_IN - .1, -HD_GAP - HD_T - PAD_GAP, 6)
    b = cut(b, [head_channel(x, y, BOT_IN - 3, LEG_END - 2.1, LEG_END + 1) for x, y in LEGS])
    b = hook_posts(b, BOT_IN, BOT_IN - WALL + HOOK_IN, screw)
    front = (IN_X[1] - 1, IN_X[1] + WALL + 1)
    for y, (w, h), z in PLUGS:
        b -= box(*front, y - w / 2, y + w / 2, z - h / 2, 2)
    # room for the top cover's tab
    b -= box(TAB[0] - .3, TAB[1] + .3, OUTER[2] - 1, IN_Y[0] + .1, -8.1, 2)
    # tongues that close the port openings below each jack
    for x0, x1, z, _ in PORTS:
        lo, hi = x0 + .3, x1 - .3
        if lo < TAB[0] < hi:
            hi = TAB[0] - .3
        if lo < TAB[1] < hi:
            lo = TAB[1] + .3
        b += box(lo, hi, OUTER[2], OUTER[2] + RIM, 0, z)
    return b


HDMI_Y = HD_Y + 18.7       # jack center, read off a photo
CSI_Y = HD_Y + 17.5        # ribbon socket center, read off a photo
USBC_Y = PICO_Y + PICO_W / 2
PLUGS = [(HDMI_Y, HDMI_PLUG, -HD_GAP + HD_JACK / 2), (USBC_Y, USBC_PLUG, -PICO_GAP + 1.6)]


def hook(on_top=False):
    """Laptop hook in place on a cover, and its screw heads. One part fits both."""
    face, top = BOT_IN - WALL, OUTER[0]
    low = face - HOOK_SLOT
    s = box(top - HOOK_T, top, *HOOK_Y, low - HOOK_T, face + HOOK_IN + 8)
    s += box(top - HOOK_T, top + HOOK_LIP, *HOOK_Y, low - HOOK_T, low)
    for x, z, rad in ((top, low, .8), (top - HOOK_T, low - HOOK_T, 4),
                      (top + HOOK_LIP, low, 1.5), (top + HOOK_LIP, low - HOOK_T, 1.5)):
        s = fillet([e for e in s.edges().filter_by(Axis.Y)
                    if abs(e.center().X - x) < .01 and abs(e.center().Z - z) < .01], rad)
    def rod(y, x0, x1, d):
        return Location((x0, y, face + HOOK_IN), (0, 90, 0)) * Cylinder(
            d / 2, x1 - x0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s = cut(s, [rod(y, top - HOOK_T - 1, top + 1, CLEAR) for y in HOOK_SCREWS])
    heads = Compound([rod(y, top - HOOK_T - HEAD_H, top - HOOK_T, 8) for y in HOOK_SCREWS])
    if on_top:
        middle = Plane.XY.offset((BOT_IN + TOP_IN) / 2)
        s, heads = mirror(s, about=middle), mirror(heads, about=middle)
    return s, heads


def plate(screw="6-32"):
    d = HOLES[screw]
    p = inset(RIM + RIM_GAP, 0, PLATE)
    p -= box(OUTER[0] - 1, -.4, *RIBBON_NOTCH, -1, PLATE + 1)
    p -= box(OUTER[0] - 1, 4, *CARD_NOTCH, -1, PLATE + 1)
    p -= box(TAB[0] - .3, TAB[1] + .3, OUTER[2], IN_Y[0] + .2, -1, PLATE + 1)
    p -= box(*WIRE_NOTCH, WIRE_NOTCH_Y, OUTER[3] + 1, -1, PLATE + 1)
    p -= box(83.5, 90, USBC_Y - 6.5, USBC_Y + 6.5, -1, PLATE + 1)
    # board posts, screw posts beside the boards, and holes for the clamp pins
    zp, zh = PI_Z + PI_T - SQUEEZE, -HD_GAP - HD_T + SQUEEZE
    p = join(p, [cyl(x, y, PLATE, PI_Z, 6) for x, y in PI_HOLES])
    p = join(p, [cyl(x, y, -HD_GAP, 0, 6) for x, y in HD_HOLES])
    p = join(p, [cyl(*s, PLATE, zp, BOSS_D) for _, s, _ in PI_CLAMPS])
    p = join(p, [cyl(*s, zh, 0, BOSS_D) for _, s, _ in HD_CLAMPS])
    p = cut(p, [cyl(*h, -1, PI_Z + 1, PIN_HOLE) for h, _, _ in PI_CLAMPS])
    p = cut(p, [cyl(*h, -HD_GAP - 1, -HD_GAP + 4, PIN_HOLE) for h, _, _ in HD_CLAMPS])
    p = cut(p, [drill(*s, zp + .1, 1.8, d) for _, s, _ in PI_CLAMPS])
    p = cut(p, [drill(*s, zh - .1, -.4, d) for _, s, _ in HD_CLAMPS])
    # legs: the top screws bite from above, the bottom screws from below
    # trimmed to clear the bottom cover's walls by 0.2
    inside = rounded(IN_X[0] + .2, IN_X[1] - .2, IN_Y[0] + .2, IN_Y[1] - .2,
                     LEG_END, 0, 1.8)
    p = join(p, [cyl(x, y, LEG_END, 0, LEG_D) & inside for x, y in POSTS])
    # square leg under the ports, kept clear of the ribbon
    p += box(SIDE_X - 4, SIDE_X + 4, IN_Y[0] + .2, 5.7, LEG_END, 0)
    p -= side_hole(d, IN_Y[0], 4.6)
    p = cut(p, [drill(x, y, PLATE + 1, -3, d) for x, y in POSTS])
    p = cut(p, [drill(x, y, LEG_END - 1, LEG_END + 7, d) for x, y in LEGS])
    return pico_holder(p, FIT)


def pico_holder(p, fit):
    """Add the Pico holder to a plate. fit = clearance per side."""
    # Pico holder, after the one in the Cosmos keyboard generator: the board
    # snaps between two rails, past four small bumps.
    zt, zb = -PICO_GAP, -PICO_GAP - PICO_T - fit
    x0, x1 = PICO_X, PICO_X + PICO_L
    y0, y1 = PICO_Y, PICO_Y + PICO_W
    for edge, out in ((y0, -1), (y1, 1)):
        face = edge + out * fit                        # rail face
        back = edge + out * RAIL
        p += box(x0, 79, min(face, back), max(face, back), zb - BUMP_H, 0)
        lip = edge - out
        p += box(x0, 79, min(back, lip), max(back, lip), zt, 0)     # seat
        for x in (x0 + 3, 76):
            p += cyl(x, face, zb - BUMP_H, zb, 2 * BUMP)
    for a, b in ((y0 - 1, y0 + 4.4), (y1 - 4.4, y1 + 1)):
        p += box(x0 - 2, x0 - fit, a, b, zb - .5, 0)   # back stop
        p += box(x1 + fit, x1 + 1.7, a, b, zb - .5, 0)      # front stop
    return p


def clamp(hole, screw, arm):
    """Flat on Z 0 with its pin pointing up, the way it prints."""
    c = cyl(*hole, 0, CLAMP, 6) + cyl(*screw, 0, CLAMP, BOSS_D)
    c = join(c, [box(*a, 0, CLAMP) for a in arm])
    c -= cyl(*screw, -1, CLAMP + 1, CLEAR)
    return c + cyl(*hole, CLAMP, CLAMP + PI_T + 2.4, PIN_D)


def clamps():
    """Clamps and their screw heads in place: Pi, then HDMI board."""
    top, low = PI_Z + PI_T, -HD_GAP - HD_T
    placed = [mirror(clamp(*c), about=Plane.XY) for c in PI_CLAMPS]
    on_pi = [Location((0, 0, top + CLAMP)) * c for c in placed]
    on_hd = [Location((0, 0, low - CLAMP)) * clamp(*c) for c in HD_CLAMPS]
    heads = [cyl(*s, top + CLAMP, top + CLAMP + HEAD_H, 8) for _, s, _ in PI_CLAMPS]
    heads_hd = [cyl(*s, low - CLAMP - HEAD_H, low - CLAMP, 8) for _, s, _ in HD_CLAMPS]
    return [Compound(c) for c in (on_pi, heads, on_hd, heads_hd)]


def pi():
    z = PI_Z + PI_T
    board = cut(rounded(0, 85, 0, 56, PI_Z, z, 3),
                [cyl(x, y, 0, 20, 2.75) for x, y in PI_HOLES])
    jacks = Compound([box(65.7, 87, 2.5, 18, z, z + 13.5),
                      box(69.3, 87, 22, 36, z, z + 16),
                      box(69.3, 87, 40, 54, z, z + 16),
                      box(6.6, 14.6, -1.2, 4.7, z, z + 3),       # height GUESS
                      box(24.8, 39.2, -1.5, 10.7, z, z + 6.5),
                      box(50, 57, 0, 12.5, z, z + 6),
                      box(50.5, 56.5, -2.5, 0, z, z + 6)])
    black = Compound([box(7, 58, 50, 55, z, z + 2.5),            # pin header
                      box(43.5, 47.5, .3, 22.7, z, z + 5.5),     # camera
                      box(1.5, 5.5, 16.8, 39.2, z, z + 5.5),     # display
                      box(20, 34, 24.5, 38.5, z, z + 9),         # heatsinks,
                      box(55.4, 64.4, 29.2, 38.2, z, z + 7)])    # heights GUESS
    pins = Compound([box(8 + i * 2.54, 8.64 + i * 2.54, y, y + .64, z + 2.5, z + 8.5)
                     for i in range(20) for y in (50.9, 53.45)])
    card = box(-2.3, 12, 22.5, 33.5, PI_Z - 1.5, PI_Z)
    plugs = box(7, 58, 50, 55, z + 2.5, z + 2.5 + PLUG + BEND)
    return board, jacks, black, pins, card, plugs


def hdmi():
    z = -HD_GAP
    b = rounded(HD_X, HD_X + 50, HD_Y, HD_Y + 35, z - HD_T, z, 3)
    b = cut(b, [cyl(x, y, z - 3, 1, 2.75) for x, y in HD_HOLES])
    jack = box(HD_X + 38, 87, HDMI_Y - 7.5, HDMI_Y + 7.5, z, z + HD_JACK)
    csi = box(HD_X + 1, HD_X + 7, CSI_Y - 10.5, CSI_Y + 10.5, z, z + 3)
    return b, jack, csi


def pico():
    z = -PICO_GAP
    b = box(PICO_X, PICO_X + PICO_L, PICO_Y, PICO_Y + PICO_W, z - PICO_T, z)
    usb = box(78.5, 86, USBC_Y - 4.5, USBC_Y + 4.5, z, z + 3.2)
    rows = [PICO_Y + 2.54, PICO_Y + PICO_W - 2.54]
    strips = Compound([box(PICO_X + 1.3, PICO_X + 52, y - 1.27, y + 1.27, z - 4.1, z - PICO_T)
                       for y in rows])
    pins = Compound([box(PICO_X + 2.22 + i * 2.54, PICO_X + 2.86 + i * 2.54,
                         y - .32, y + .32, z - 10.1, z - 4.1)
                     for i in range(20) for y in rows])
    plugs = Compound([box(PICO_X + 1.3, PICO_X + 52, y - 1.27, y + 1.27,
                          z - 4.1 - PLUG - BEND_LOW, z - 4.1) for y in rows])
    return b, usb, strips, pins, plugs


def oled():
    x, y, z = OLED_X, OLED_Y, TOP_IN - STAND
    b = box(x, x + OLED, y, y + OLED, z - OLED_T, z)
    b = cut(b, [cyl(*p, z - 3, z + 1, OLED_HOLE) for p in peg_spots()])
    glass = box(x + .4, x + OLED - .4, y + OLED / 2 - 9.5, y + OLED / 2 + 9.5, z, z + 1.5)
    pins = Compound([box(x + OLED / 2 - 4.1 + i * 2.54, x + OLED / 2 - 3.5 + i * 2.54,
                         y + OLED - 1.84, y + OLED - 1.2, z - 10, z - 1.6)
                     for i in range(4)])
    plugs = box(x + OLED / 2 - 5.1, x + OLED / 2 + 5.1, y + OLED - 2.8, y + OLED - .2,
                z - 4.1 - PLUG - BEND, z - 4.1)
    return b, glass, pins, plugs


def ribbon():
    """15-pin, 16 mm wide cable as flat strips. Returns the shape and length."""
    t, w = .3, 16
    y0, y1 = 11.5 - w / 2, CSI_Y - w / 2
    ztop, zbot = TOP_IN - 2, -HD_GAP + 1.3     # one tall loop, just under the lid
    back, end = -1.5, HD_X + 1
    # the sockets do not line up, so the bottom run goes slightly sideways
    low = Polygon((back, y0), (end, y1), (end, y1 + w), (back, y0 + w), align=None)
    parts = [box(45, 45 + t, y0, y0 + w, PI_Z + PI_T + 5.5, ztop),
             box(back, 45 + t, y0, y0 + w, ztop, ztop + t),
             box(back, back + t, y0, y0 + w, zbot, ztop),
             Location((0, 0, zbot)) * extrude(low, t)]
    length = (3.5 + 45 - back + ztop - zbot + ((end - back) ** 2 + (y1 - y0) ** 2) ** .5
              + 2 * 4)                   # 4 mm goes into each connector
    return Compound(parts), length


def build():
    pb, pj, pk, pp, card, pw = pi()
    hb, hj, hc = hdmi()
    cb, cu, cs, cp, cw = pico()
    ob, og, op, ow = oled()
    br, br_heads = bracket()
    hk, hk_heads = hook()
    rib, rib_len = ribbon()
    pi_clamps, pi_heads, hd_clamps, hd_heads = clamps()
    gold, steel, black = "#d2b45a", "#b9bec6", "#22252b"
    # name, group, color, shape
    parts = [
        ("Top cover", "Top cover", "#5b8def", top_cover()),
        ("Screen board", "Screen", "#1f4fa3", ob),
        ("Screen glass", "Screen", "#0b0d14", og),
        ("Screen pins", "Screen", gold, op),
        ("Screen plugs and wires", "Screen", "#c8281e", ow),
        ("Screen bracket", "Screen bracket", "#f2c14e", br),
        ("Screen bracket screw heads", "Screen bracket", steel, br_heads),
        ("Pi plugs and wires", "Raspberry Pi", "#c8281e", pw),
        ("Pico plugs and wires", "Pico", "#c8281e", cw),
        ("Pi board", "Raspberry Pi", "#1f8a4c", pb),
        ("Pi jacks", "Raspberry Pi", steel, pj),
        ("Pi connectors", "Raspberry Pi", black, pk),
        ("Pi pins", "Raspberry Pi", gold, pp),
        ("microSD card", "Raspberry Pi", "#7a4fd0", card),
        ("Pi clamps", "Pi clamps", "#f2c14e", pi_clamps),
        ("Pi clamp screw heads", "Pi clamps", steel, pi_heads),
        ("HDMI clamps", "HDMI clamps", "#f2c14e", hd_clamps),
        ("HDMI clamp screw heads", "HDMI clamps", steel, hd_heads),
        ("Middle plate", "Middle plate", "#f08a3c", plate()),
        ("Ribbon cable", "Ribbon cable", "#f4f4f4", rib),
        ("HDMI board", "HDMI board", "#0f7a5a", hb),
        ("HDMI jack", "HDMI board", gold, hj),
        ("HDMI ribbon socket", "HDMI board", "#e8e2d0", hc),
        ("Pico board", "Pico", "#2d3038", cb),
        ("Pico USB-C", "Pico", steel, cu),
        ("Pico pin strips", "Pico", "#f5d928", cs),
        ("Pico pins", "Pico", gold, cp),
        ("Bottom cover", "Bottom cover", "#5b8def", bottom_cover()),
        ("Laptop hook", "Laptop hook", "#f2c14e", hk),
        ("Laptop hook screw heads", "Laptop hook", steel, hk_heads),
    ]
    return parts, rib_len


def volume(shape):
    if shape is None:
        return 0
    if hasattr(shape, "volume"):
        return shape.volume
    return sum(s.volume for s in shape)


def collisions(parts):
    """Every pair of parts from different groups that share space."""
    hits = []
    for (n1, g1, _, a), (n2, g2, _, b) in combinations(parts, 2):
        if g1 == g2:
            continue
        ba, bb = a.bounding_box(), b.bounding_box()
        if any(p >= q for p, q in (
                (ba.min.X, bb.max.X), (bb.min.X, ba.max.X),
                (ba.min.Y, bb.max.Y), (bb.min.Y, ba.max.Y),
                (ba.min.Z, bb.max.Z), (bb.min.Z, ba.max.Z))):
            continue
        v = sum(volume(s.intersect(t)) for s in a.solids() for t in b.solids())
        if v > .01:
            hits.append((n1, n2, round(v, 2)))
    return hits


def moved(part, x=0, y=0, z=0):
    name, group, color, shape = part
    return name, group, color, Location((x, y, z)) * shape


def named(parts):
    by = {p[0]: p for p in parts}
    fixed = [p for p in parts if p[1] not in (
        "Top cover", "Screen", "Screen bracket", "Bottom cover", "Laptop hook")]
    return by, fixed


def check_top(parts):
    """Top cover lifts straight off"""
    by, fixed = named(parts)
    return [(z,) + h for z in (1, 4, 10, 18)
            for n in ("Top cover", "Screen board", "Screen pins", "Screen plugs and wires",
                      "Screen bracket", "Screen bracket screw heads")
            for h in collisions([moved(by[n], z=z)] + fixed + [by["Bottom cover"]])
            if n in h[:2]]


def check_bottom(parts):
    """Bottom cover drops straight off"""
    by, fixed = named(parts)
    return [(z,) + h for z in (1, 4, 9, 15)
            for h in collisions([moved(by["Bottom cover"], z=-z)] + fixed + [by["Top cover"]])
            if "Bottom cover" in h[:2]]


def check_aligned(parts):
    """Covers cannot slide sideways on the plate"""
    by, _ = named(parts)
    return [(n, d) for n in ("Top cover", "Bottom cover")
            for d in (dict(x=.4), dict(x=-.4), dict(y=.4), dict(y=-.4))
            if not collisions([moved(by[n], **d), by["Middle plate"]])]


def check_small(parts):
    """microSD card slides out, and the Pico is held in every direction"""
    by, _ = named(parts)
    bad = [h for x in (2, 6, 14) for h in collisions(
        [moved(by["microSD card"], x=-x)] + [by[n] for n in (
            "Top cover", "Middle plate", "Bottom cover", "Ribbon cable")])
        if "microSD card" in h[:2]]
    return bad + [("Pico loose", d) for d in (
        dict(x=.6), dict(x=-.6), dict(y=.6), dict(y=-.6), dict(z=.6), dict(z=-.6))
        if not collisions([moved(by["Pico board"], **d), by["Middle plate"]])]


def check_overlap(parts):
    """Nothing collides"""
    return collisions(parts)


def check_held(parts):
    """Pi and HDMI board are held in every direction"""
    by, _ = named(parts)
    return [(n, d) for n in ("Pi board", "HDMI board")
            for d in (dict(x=.6), dict(x=-.6), dict(y=.6), dict(y=-.6), dict(z=.6), dict(z=-.6))
            if not collisions([moved(by[n], **d), by["Middle plate"],
                                   by["Pi clamps"], by["HDMI clamps"]])]


def check_screen(parts):
    """Screen is held in every direction"""
    by, _ = named(parts)
    return [d for d in (
        dict(x=.6), dict(x=-.6), dict(y=.6), dict(y=-.6), dict(z=.6), dict(z=-.6))
        if not collisions([moved(by["Screen board"], **d), by["Top cover"], by["Screen bracket"]])]


def check_hook(parts):
    """Laptop hook fits either cover, its screws line up, and a 12 mm lid fits"""
    by, _ = named(parts)
    bad = []
    for name, on_top in (("Bottom cover", False), ("Top cover", True)):
        hk, _ = hook(on_top)
        face, out = (TOP_IN + WALL, 1) if on_top else (BOT_IN - WALL, -1)
        z = face - out * HOOK_IN
        lid = box(OUTER[0] + .1, 150, -40, 110, *sorted((face + out * .1, face + out * 12.1)))
        others = [by[n] for n in ("Top cover", "Bottom cover", "microSD card")]
        bad += [(name, "lid hits hook")] if volume(hk.intersect(lid)) > .01 else []
        bad += [(name, "hook hits", o[0]) for o in others if volume(hk.intersect(o[3])) > .01]
        # finger and card path out of the microSD opening
        path = box(-60, OUTER[0], *CARD_NOTCH, 0, 16)
        bad += [(name, "covers the card")] if volume(hk.intersect(path)) > .01 else []
        for y in HOOK_SCREWS:
            pin = Location((OUTER[0] - HOOK_T - 5, y, z), (0, 90, 0)) * Cylinder(
                1.5, HOOK_T + 5 + 6, align=(Align.CENTER, Align.CENTER, Align.MIN))
            ring = Location((OUTER[0], y, z), (0, 90, 0)) * Cylinder(
                3, 6, align=(Align.CENTER, Align.CENTER, Align.MIN))
            blocked = volume(pin.intersect(hk)) + volume(pin.intersect(by[name][3]))
            bad += [(name, "screw blocked", y)] if blocked > .01 else []
            bad += [(name, "no plastic to bite", y)] if volume(ring.intersect(by[name][3])) < 100 else []
    return bad


CHECKS = [check_hook, check_screen, check_held, check_overlap, check_top, check_bottom, check_aligned, check_small]


def run_check(i):
    return CHECKS[i](build()[0])


def main():
    pool = ProcessPoolExecutor(len(CHECKS))      # each check in its own process
    jobs = [pool.submit(run_check, i) for i in range(len(CHECKS))]
    parts, rib_len = build()
    whole = Compound([p[3] for p in parts]).bounding_box().size
    case = [p[3] for p in parts if "cover" in p[0] or p[0] == "Middle plate"]
    size = Compound(case).bounding_box().size
    print(f"Case size (W x D x H): {size.Y:.1f} x {size.X:.1f} x {size.Z:.1f} mm")
    print(f"With jacks sticking out: {whole.Y:.1f} x {whole.X:.1f} x {whole.Z:.1f} mm")
    print(f"Ribbon path: about {rib_len:.0f} mm")
    for name, _, _, s in parts:
        if name in ("Top cover", "Bottom cover", "Middle plate"):
            print(f"{name}: {len(s.solids())} solid, valid={s.is_valid}, "
                  f"{s.volume / 1000:.0f} cm3")
    OUT.mkdir(exist_ok=True)
    data = []
    for name, group, color, s in parts:
        s.label = name
        v, t = s.tessellate(.15, .3)
        data.append({"name": name, "group": group, "color": color,
                     "v": [round(c, 2) for p in v for c in (p.X, p.Y, p.Z)],
                     "t": [i for tri in t for i in tri]})
    export_step(Compound(label="pikvm-case mockup", children=[p[3] for p in parts]),
                str(OUT / "mockup.step"))
    html = (Path(__file__).parent / "viewer.html").read_text(encoding="utf-8")
    (OUT / "mockup.html").write_text(
        html.replace("/*PARTS*/[]", json.dumps(data, separators=(",", ":"))),
        encoding="utf-8")
    print("Wrote", OUT / "mockup.html")
    for check, job in zip(CHECKS, jobs):
        problems = job.result()
        print(f"{check.__doc__}: {'NO' if problems else 'yes'}")
        for p in problems:
            print("  ", *p)


if __name__ == "__main__":
    main()
