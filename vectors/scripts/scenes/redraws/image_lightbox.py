from scenes.redraws._s4 import *

DESCRIPTION = "A large framed picture lifts out of its empty slot above a light box laid with inset thumbnails."


def draw(s):
    s.box(0, 0, 0, 150, 104, 12, 5)
    top = G(0, 104, 12)
    for r in range(3):
        for c in range(4):
            u, v = 10 + c*34, 8 + r*30
            if (c, r) == (1, 2) or (c, r) == (2, 2):
                continue
            rect(s, top, u, v, 28, 22, 1.5, DETAIL)
            photo(s, top, u + 3, v + 3, 22, 16, GUIDE, frame=False)
    rect(s, top, 44, 68, 62, 22, 1.5, GUIDE, dashed=True)
    for u in (44, 106):
        s.line([(u, 104 - 90, 13), (u, 104 - 90, 26)], GUIDE, dashed=True)
    f = F(28, 104 - 86, 28)
    slab(s, f, squircle(96, 66, 3), 4, BOLD)
    rect(s, f, 6, 6, 84, 54, 1.5, DETAIL)
    photo(s, f, 9, 9, 78, 48, EDGE, frame=False)
