from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, draw_on, slab, tube, turned, xy, xz

DESCRIPTION = "A closed gate on a sorting track sends a document past the branch to the approve stamp, away from the reject stamp."


def stamp(s, x, y, z):
    s.box(x, y, z, 20, 20, 6, 2)
    turned(s, [(3, 6), (3, 14), (6.5, 17), (6.5, 21), (4, 23)], x + 10, y + 10, z, steps=3)


def draw(s):
    s.box(0, 0, 0, 152, 92, 6, 5)
    z = 6
    stamp(s, 66, 8, z)
    s.box(61, 30, z, 3, 30, 4, 1)
    s.box(88, 30, z, 3, 30, 4, 1)
    s.box(8, 58, z, 53, 3, 4, 1)
    s.box(91, 58, z, 34, 3, 4, 1)
    slab(s, xz(64, 60.5, z), [(0, 0), (24, 0), (24, 7), (0, 7)], 1.5, BOLD)
    tube(s, [(66, 60, z + 7), (66, 60, z + 16)], 1.3, BOLD)
    s.box(14, 63, z, 26, 14, 2.4, 1.5)
    top = xy(14, 63, z + 2.4)
    draw_on(s, top, [(4, 4), (20, 4)], DETAIL)
    draw_on(s, top, [(4, 8), (15, 8)], DETAIL)
    stamp(s, 128, 59, z)
    s.box(8, 80, z, 117, 3, 4, 1)
    badge(s, "check", 150, 84, 26, 8)
