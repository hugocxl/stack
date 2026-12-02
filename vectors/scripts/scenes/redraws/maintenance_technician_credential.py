from scenes.redraws._s4 import *

DESCRIPTION = "A technician's credential card hangs from the handle of a closed toolbox, printed with a wrench emblem."


def draw(s):
    s.box(0, 0, 0, 140, 66, 56, 4)
    s.box(-2, -2, 56, 144, 70, 12, 4)
    for x in (30, 110):
        s.box(x - 4, 28, 68, 8, 10, 14, 2)
    s.tube([(26, 33, 82), (114, 33, 82)], 3.2)
    f = F(0, 68, 0)
    rect(s, f, 56, 52, 28, 8, 2, EDGE)
    rect(s, f, 8, 8, 124, 36, 3, GUIDE)
    s.line([(60, 33, 82), (50, 72, 62)], DETAIL)
    s.line([(60, 33, 82), (70, 72, 62)], DETAIL)
    c = F(36, 72, 10)
    slab(s, c, squircle(48, 52, 4), 1.6, BOLD)
    rect(s, c, 18, 44, 12, 3, 1.5, DETAIL)
    path(s, c, [(10, 12), (30, 32)], BOLD)
    circle(s, c, 33, 35, 5, BOLD)
    lines(s, c, 8, 6, [30], 0)
