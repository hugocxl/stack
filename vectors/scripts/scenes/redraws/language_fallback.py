from scenes.redraws._s4 import *

DESCRIPTION = "A two-tier card holder stands with its upper slot empty and a fallback card resting in the slot below."


def draw(s):
    s.box(0, 0, 0, 130, 60, 8, 3)
    for k, (y, z) in enumerate(((10, 8), (40, 8))):
        pass
    s.box(0, 0, 8, 130, 14, 70, 2)
    s.box(0, 14, 34, 130, 8, 4, 1)
    s.box(0, 14, 38, 130, 3, 8, 1)
    rect(s, F(0, 14, 40), 10, 6, 110, 24, 2, BOLD, dashed=True)
    c = lean(10, 44, 8, 10)
    slab(s, c, squircle(110, 48, 3), 1.5)
    rect(s, c, 8, 30, 22, 12, 2, EDGE)
    lines(s, c, 36, 38, [50, 36], 6)
    lines(s, c, 8, 20, [80, 64, 70], 6)
    s.box(0, 50, 8, 130, 4, 10, 1)
