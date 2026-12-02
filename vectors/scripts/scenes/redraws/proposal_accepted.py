from geometry import BOLD
from scenes.redraws._s6 import circle, panel, slab, spanel

DESCRIPTION = "A desk tray holds three proposals, the chosen one lifted out on top with a bold approval stamp."


def draw(s):
    slab(s, 0, 0, 0, 84, 100, 2, 2)
    panel(s, 0, 2, 0, 84, 14, 2)
    spanel(s, 2, 100, 0, 98, 14, 2)
    for k in range(3):
        f = slab(s, 6, 8 + k*3, 2 + k*1.6, 72, 86, .8)
        f.rows(8, 70, (40,), 5)
    panel(s, 0, 100, 0, 84, 8, 2)
    spanel(s, 84, 100, 0, 98, 14, 2)
    t = slab(s, 30, 36, 16, 72, 90, .8, 0, BOLD)
    t.rows(8, 80, (40, 50, 46, 30), 6)
    t.rows(8, 50, (54, 50), 6)
    t.loop([(52 + a, 20 + b) for a, b in circle(11)], BOLD)
    t.glyph("check", 52, 20, 7, BOLD)
