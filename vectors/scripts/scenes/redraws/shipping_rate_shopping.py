from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, cylinder, front, top

DESCRIPTION = "Two parcels from different carriers stand side by side, each with a hanging price tag and a stack of coins showing its unequal rate."


def tag(s, x, y, z, ink):
    f = front(s, x, y, z)
    f.plate([(0, 0), (26, 0), (26, 30), (13, 38), (0, 30)], 1, ink)
    f.circle(13, 30, 2, DETAIL)
    f.rules(4, 18, [18, 12], 5)


def draw(s):
    s.box(0, 0, 0, 60, 50, 50, 1.5)
    s.box(90, 0, 0, 50, 40, 40, 1.5)
    for x, w, d in ((0, 60, 50), (90, 50, 40)):
        s.line([(x + w/2, 0, 0 + (50 if w == 60 else 40)), (x + w/2, d, 50 if w == 60 else 40)], DETAIL)
    tag(s, 12, 54, 14, EDGE)
    tag(s, 100, 44, 6, BOLD)
    for k in range(4):
        cylinder(s, 30, 96, k*3.4, 10, 3.4)
    cylinder(s, 120, 86, 0, 10, 3.4, BOLD)
