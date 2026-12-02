from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, rounded, tube, xy

DESCRIPTION = "A signed form with its approval box ticked slides out of the top tier of a two-tier letter tray toward a delegate, an outward arrow badge at its edge."


def tier(s, z):
    s.box(0, 0, z, 80, 100, 3, 3)
    s.box(0, 0, z + 3, 3, 100, 12, 1)
    s.box(0, 0, z + 3, 80, 3, 12, 1)
    s.box(77, 0, z + 3, 3, 100, 12, 1)


def draw(s):
    tier(s, 0)
    for k in range(4):
        s.box(8, 8 + k*.4, 3 + k*1.2, 64, 84, 1.2, 1)
    for x in (4, 76):
        tube(s, [(x, 96, 3), (x, 96, 34)], 1.4)
    tier(s, 34)
    s.box(10, 30, 37, 62, 84, 1.2, 1, BOLD)
    form = xy(10, 30, 38.2)
    for k in range(6):
        draw_on(s, form, [(8, 70 - 7*k), (8 + (40 if k % 2 else 30), 70 - 7*k)], DETAIL)
    draw_on(s, form, loop(rounded(8, 14, 8, 8, 1.5)), BOLD)
    draw_on(s, form, [(9.5, 18), (11.5, 16), (15, 20.5)], BOLD)
    draw_on(s, form, [(22, 14), *[(24 + 3*k, 17 + (3 if k % 2 else -1)) for k in range(8)], (50, 16)], EDGE)
    s.box(0, 97, 37, 80, 3, 6, 1)
    badge(s, "arrow", 96, 118, 30, 10)
