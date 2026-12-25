"""Print files: every piece of the case, and small fit tests.

Run from the repo root:  .venv\\Scripts\\python cad\\prints.py
Writes the pieces of the case. Add words to write the pieces with those in their
names instead, for example 7- for the top cover, or 0- 2- 3- M3 for the fit tests.
Writes one STL per piece to out/print/, already turned the right way up.
Small dots tell the test sizes apart: 1 dot = first size, 2 = second, 3 = third.
"""

import sys
from collections import Counter

from build123d import Compound, Location, export_stl

import mockup as m
from mockup import box, cut, cyl, join

DIR = m.OUT / "print"
PICO_FITS = (.1, .2, .3)
RIM_GAPS = (.15, .2, .3)
M3_HOLES = (2.6, 2.7, 2.8)
PC_HOLES = (3.0, 3.15, 3.3)      # #6-32
CASE = ("plate-6-32", "1-clamps", "4-", "5-", "6-", "7-")


def flip(s):
    return Location((0, 0, 0), (180, 0, 0)) * s


def clamps():
    """The four clamps, pins up."""
    row = []
    for i, c in enumerate(m.PI_CLAMPS + m.HD_CLAMPS):
        s = m.clamp(*c)
        b = s.bounding_box()
        row.append(Location((i * 17 - b.center().X, -b.center().Y, 0)) * s)
    return Compound(row)


def pico_test(fit, dots):
    x0, x1 = m.PICO_X - 2, m.PICO_X + m.PICO_L + 1.7
    y0, y1 = m.PICO_Y - m.RAIL, m.PICO_Y + m.PICO_W + m.RAIL
    p = box(x0, x1, y0, y1, 0, 2)
    p -= box(x0 + 10, x1 - 12, y0 + 5, y1 - 5, -1, 3)             # save plastic
    p -= box(83.5, 90, m.USBC_Y - 6.5, m.USBC_Y + 6.5, -1, 3)     # USB-C
    p = m.pico_holder(p, fit)
    return flip(cut(p, [cyl(x0 + 5, m.USBC_Y + (i - 1) * 4, -1, 3, 2)
                        for i in range(dots)]))


CORNER = (60, 100, 45, 80)      # the corner by the Pico, away from the ports


def rim_plate():
    """Corner of the plate."""
    p = m.inset(m.RIM + m.RIM_GAP, 0, m.PLATE) & box(*CORNER, -1, 5)
    return p - box(50, 79, 40, 60, -1, 5)


def rim_cover(gap, dots):
    """Matching corner of a cover, upside down, with its rim at the top."""
    z = m.PLATE
    c = m.inset(0, z, z + 8) - m.inset(m.WALL, z - 1, z + 6)
    c += m.inset(0, m.SPLIT + .1, z) - m.inset(m.RIM + m.RIM_GAP - gap, 0, z)
    c = (c & box(*CORNER, 0, 20)) - box(50, 79, 40, 60, 0, 20)
    return flip(cut(c, [cyl(82, 48 + i * 4, 0, 20, 2) for i in range(dots)]))


def screen_test():
    """The part of the top cover around the screen, outside face down."""
    return flip(m.top_cover() & box(8.5, 56.5, 33.2, 63.5, m.TOP_IN - 8, m.TOP_IN + 5))


def screw_test():
    """Front row #6-32, back row M3, smallest hole at the one-dot end."""
    s = box(-6, 34, -6, 18, 0, 2)
    for i, (a, b) in enumerate(zip(PC_HOLES, M3_HOLES)):
        x = i * 14
        s = join(s, [cyl(x, 0, 0, 11, m.LEG_D), cyl(x, 12, 0, 11, m.BOSS_D)])
        s = cut(s, [cyl(x, 0, 2, 12, a), cyl(x, 12, 2, 12, b)])
        s = cut(s, [cyl(x + (k - i / 2) * 3, 6.5, 1, 3, 1.6) for k in range(i + 1)])
    return s


def pieces():
    yield "0-screw-test", screw_test(), 1
    for screw in m.HOLES:
        yield f"1-middle-plate-{screw}", flip(m.plate(screw)), 1
    yield "1-clamps", clamps(), 4
    for i, f in enumerate(PICO_FITS, 1):
        yield f"2-pico-holder-gap-{f}", pico_test(f, i), 1
    yield "4-screen-test", screen_test(), 1
    yield "4-screen-bracket", m.bracket()[0], 1
    yield "5-bottom-cover", m.bottom_cover(), 1
    yield "6-laptop-hook", Location((0, 0, 0), (90, 0, 0)) * m.hook()[0], 1
    yield "7-top-cover", flip(m.top_cover()), 1
    yield "3-rim-plate-corner", rim_plate(), 1
    for i, g in enumerate(RIM_GAPS, 1):
        yield f"3-rim-cover-corner-gap-{g}", rim_cover(g, i), 1


def check(shape, solids):
    """Sound shape, closed mesh, and any flat overhangs that lack support."""
    v, t = shape.tessellate(.02, .2)
    pts = [tuple(round(c, 4) for c in p) for p in v]
    edges = Counter()
    for a, b, c in t:
        for e in ((a, b), (b, c), (c, a)):
            edges[tuple(sorted((pts[e[0]], pts[e[1]])))] += 1
    problems = []
    if not shape.is_valid or len(shape.solids()) != solids:
        problems.append(f"{len(shape.solids())} solids, valid={shape.is_valid}")
    if any(n % 2 for n in edges.values()):
        problems.append("mesh is not closed")
    over = [(round(f.center().Z, 1), round(f.area, 1)) for f in shape.faces()
            if f.geom_type.name == "PLANE" and f.normal_at().Z < -.7
            and f.center().Z > .01]
    return problems, over


def main():
    DIR.mkdir(parents=True, exist_ok=True)
    for name, s, solids in pieces():
        if not any(w in name for w in sys.argv[1:] or CASE):
            continue
        b = s.bounding_box()
        s = Location((-b.center().X, -b.center().Y, -b.min.Z)) * s
        z = s.bounding_box().size
        problems, over = check(s, solids)
        export_stl(s, str(DIR / f"{name}.stl"), tolerance=.02, angular_tolerance=.2)
        print(f"{name}: {z.X:.1f} x {z.Y:.1f} x {z.Z:.1f} mm, "
              f"{sum(q.volume for q in s.solids()) / 1000:.1f} cm3, "
              f"{'; '.join(problems) or 'ok'}")
        if over:
            print("   overhangs (height, mm2):", over)


if __name__ == "__main__":
    main()
