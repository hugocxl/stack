from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, draw_on, loop, rounded, slab, tube, turned, xy, xz

DESCRIPTION = "A closed gate on a sorting track sends a document past the branch to the approve stamp, away from the reject stamp."


def stamp(s, x, y, z):
    s.box(x, y, z, 26, 26, 8, 2.5)
    turned(s, [(4, 8), (4, 18), (8.5, 22), (8.5, 27), (5.5, 30)], x + 13, y + 13, z, steps=3)


def draw(s):
    s.box(0, 0, 0, 120, 84, 6, 5)
    z = 6
    stamp(s, 47, 2, z)
    s.box(44, 30, z, 4, 22, 6, 1)
    s.box(76, 30, z, 4, 22, 6, 1)
    s.box(4, 50, z, 40, 4, 6, 1)
    s.box(80, 50, z, 8, 4, 6, 1)
    slab(s, xz(48, 52, z), [(0, 0), (28, 0), (28, 9), (0, 9)], 2, BOLD)
    tube(s, [(50, 51, z + 9), (50, 51, z + 22)], 1.6, BOLD)
    s.box(8, 56, z, 32, 18, 3, 1.5)
    top = xy(8, 56, z + 3)
    for k, length in enumerate((22, 16, 20)):
        draw_on(s, top, [(4, 4 + 4.5*k), (4 + length, 4 + 4.5*k)], DETAIL)
    stamp(s, 90, 52, z)
    s.box(4, 76, z, 84, 4, 6, 1)
    badge(s, "check", 118, 82, 32, 10)
