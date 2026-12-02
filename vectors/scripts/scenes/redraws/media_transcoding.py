from scenes.redraws._s4 import *

DESCRIPTION = "A wide film band feeds into a transcoding casing and leaves it as three narrower bands of different widths."


def draw(s):
    g = G(0, 0, 10)
    s.face([(0, -40, 10), (70, -40, 10), (70, 40, 10), (0, 40, 10)], EDGE)
    for k in range(6):
        rect(s, g, 4 + k*11, 34, 6, 4, 1, DETAIL)
        rect(s, g, 4 + k*11, -38, 6, 4, 1, DETAIL)
        rect(s, g, 4 + k*11, -24, 9, 52, 1, GUIDE) if k % 2 == 0 else None
    for i, (y0, w) in enumerate(((-42, 30), (0, 18), (30, 10))):
        ink = BOLD if i == 0 else EDGE
        s.face([(150, y0, 10), (220, y0, 10), (220, y0 + w, 10), (150, y0 + w, 10)], ink)
        for k in range(5):
            s.line([(156 + k*13, y0 + 2, 10), (156 + k*13, y0 + w - 2, 10)], DETAIL)
    s.box(60, -54, 0, 100, 108, 46, 6)
    f = F(60, 54, 0)
    rect(s, f, 8, 18, 30, 10, 3, DETAIL)
    for k in range(3):
        circle(s, f, 60 + k*12, 23, 3, DETAIL)
    top = G(60, 54, 46)
    for k in range(6):
        path(s, top, [(20, 20 + k*12), (80, 20 + k*12)], GUIDE)
