from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s6 import Face, block, hcyl, panel, prism

DESCRIPTION = "A large-format view camera on a rail, its front lens standard shifted up and the rear ground glass gridded in bold."


def draw(s):
    block(s, 0, 0, 0, 14, 120, 6, 2)
    block(s, -4, 12, 6, 22, 10, 6)
    block(s, -4, 88, 6, 22, 10, 6)
    rear = panel(s, -16, 20, 12, 46, 50, 4, 2)
    rear.box(5, 6, 36, 38, 1, EDGE)
    for k in (1, 2):
        rear.line([(5 + 36*k/3, 6), (5 + 36*k/3, 44)], BOLD)
        rear.line([(5, 6 + 38*k/3), (41, 6 + 38*k/3)], BOLD)
    for i, (w, h, zz) in enumerate(((40, 42, 16), (36, 38, 20), (32, 34, 24), (28, 30, 28))):
        y0 = 24 + i*16
        prism(s, [(7 - w/2, y0, zz), (7 + w/2, y0, zz), (7 + w/2, y0, zz + h), (7 - w/2, y0, zz + h)], (0, 16, 0), EDGE)
    front = panel(s, -10, 92, 26, 34, 40, 4, 2)
    front.line([(0, -8), (0, 0)], GUIDE)
    hcyl(s, 7, 92, 46, 10, 10, "y")
    f = Face(s, (7, 102, 46), (1, 0, 0), (0, 0, 1))
    f.oval(0, 0, 6, 6, DETAIL)
    for x in (-10, 24):
        s.line([(x, 92, 12), (x, 92, 26)], EDGE)
