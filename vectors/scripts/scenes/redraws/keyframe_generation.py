from scenes.redraws._s4 import *

DESCRIPTION = "A strip of film lies flat with sprocket holes along both edges, one frame raised as a generated keyframe."


def draw(s):
    W, D = 220, 56
    g = G(0, D, 0)
    slab(s, g, [(0, 0), (W, 0), (W, D), (0, D)], 1.2)
    for k in range(22):
        for v in (3, D - 7):
            rect(s, g, 4 + k*10, v, 5, 4, 1, DETAIL)
    for i in range(5):
        u = 8 + i*42
        if i == 2:
            rect(s, g, u, 12, 36, 32, 1, GUIDE, dashed=True)
            continue
        rect(s, g, u, 12, 36, 32, 1, DETAIL)
        photo(s, g, u + 3, 15, 30, 26, GUIDE, frame=False)
    k = G(8 + 2*42 - 4, D - 8, 22)
    s.box(8 + 2*42 - 4, 4, 18, 44, 40, 2.5, 2, BOLD)
    kt = G(8 + 2*42 - 4, 44, 20.5)
    photo(s, kt, 4, 4, 36, 32, EDGE)
    sparkle(s, kt, 36, 34, 6, BOLD)
    for u in (8 + 2*42, 8 + 2*42 + 36):
        s.line([(u, 44, 1.4), (u, 44, 17)], GUIDE, dashed=True)
