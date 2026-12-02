from scenes.redraws._s4 import *

DESCRIPTION = "A mechanical threshold dial on a base plate is turned to its set limit, a bold stop marking the end of the scale."


def draw(s):
    g = dial(s, 0, 0, 0, 34, 14, pointer=-90, ticks=12)
    a = radians(200 - 220*.8)
    s.box(46*cos(a) - 3, 46*sin(a) - 3, 5, 6, 6, 10, 1.5, BOLD)
    top = G(0, 0, 19)
    for k in range(16):
        b = radians(k*22.5)
        path(s, G(0, 0, 0), [], DETAIL) if False else None
    for b in range(-45, 136, 15):
        s.line([(34*cos(radians(b)), 34*sin(radians(b)), 7), (34*cos(radians(b)), 34*sin(radians(b)), 16)], DETAIL)
    s.box(-3, -30, 19, 6, 26, 3, 1.5, BOLD)
    path(s, g, arc(0, 0, 40, 200, 200 - 220*.8, 20), DETAIL)
