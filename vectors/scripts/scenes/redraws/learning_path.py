from scenes.redraws._s4 import *

DESCRIPTION = "A stepping-stone track runs along the ground through four milestone platforms to a finish flag."


def draw(s):
    pts = [(0, 0), (80, 0), (80, -70), (160, -70), (160, -140)]
    items = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for k in range(1, 4):
            t = k/4
            items.append((x0 + (x1 - x0)*t, y0 + (y1 - y0)*t, "step"))
    for i, (x, y) in enumerate(pts[:-1]):
        items.append((x, y, "stone" + str(i)))
    items.append((*pts[-1], "flag"))
    for x, y, kind in sorted(items, key=lambda q: q[0] + q[1]):
        if kind == "step":
            s.disk(x, y, 0, 6, 6, 2)
        elif kind == "flag":
            s.box(x - 16, y - 16, 0, 32, 32, 6, 4)
            flag(s, x, y, 6, 56, 28, EDGE)
        else:
            ink = BOLD if kind == "stone2" else EDGE
            s.disk(x, y, 0, 16, 16, 6, ink)
            s.ellipse(x, y, 6, 10, 10, DETAIL)
