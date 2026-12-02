from scenes.redraws._s4 import *

DESCRIPTION = "Two L-shaped cropping guides lie on a landscape print, marking a tighter frame inside it."


def draw(s):
    p = sheet(s, 0, 0, 0, 132, 92, fold=0, depth=1.6)
    photo(s, p, 6, 6, 120, 80, DETAIL)
    rect(s, p, 22, 16, 82, 58, .5, GUIDE, dashed=True)
    g = G(0, 92, 1.6)
    for corner in ((20, 14, 1, 1), (106, 76, -1, -1)):
        u, v, du, dv = corner
        L, t = 40, 7
        pts = [(u, v), (u + du*L, v), (u + du*L, v + dv*t), (u + du*t, v + dv*t), (u + du*t, v + dv*L), (u, v + dv*L)]
        if du*dv > 0 and du < 0:
            pts = pts[::-1]
        if du > 0:
            pts = pts[::-1]
        slab(s, lambda a, b: (g(a, b)[0], g(a, b)[1], g(a, b)[2] + 3), pts, 3, BOLD)
