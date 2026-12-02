from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE

DESCRIPTION = "A sidewalk corner dips into a wide curb ramp, a tactile paving pad of domes at its foot before the zebra crossing."


def draw(s):
    for k in range(5):
        y = 76 + k*12
        s.face([(34, y, 0), (82, y, 0), (82, y + 6, 0), (34, y + 6, 0)], DETAIL)
    s.box(0, 0, 0, 34, 50, 9, 2)
    s.box(82, 0, 0, 40, 50, 9, 2)
    s.box(34, 0, 0, 48, 34, 9, 1)
    for x in (34, 82):
        s.face([(x, 34, 0), (x, 34, 9), (x, 50, 0)], EDGE)
    s.face([(34, 34, 9), (82, 34, 9), (82, 50, 0), (34, 50, 0)], EDGE)
    s.face([(36, 52, .2), (80, 52, .2), (80, 66, .2), (36, 66, .2)], BOLD)
    for i in range(10):
        for j in range(3):
            s.ellipse(39.5 + i*4.4, 55 + j*4.6, .3, 1.2, 1.2, DETAIL)
    for x in range(6, 120, 14):
        s.line([(x, 0, 9), (x, 30, 9)], GUIDE)
