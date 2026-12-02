from scenes.redraws._s4 import *

DESCRIPTION = "An eraser rests at the end of a cleaned leaf contour on a spiral sketchbook, rough strokes fading behind it."


def draw(s):
    s.box(0, 0, 0, 140, 110, 6, 3)
    p = G(0, 110, 6)
    for k in range(9):
        circle(s, p, 14 + k*14, 104, 3, EDGE)
    leaf = smooth([(24, 30), (40, 62), (70, 84), (100, 88), (90, 60), (60, 38), (24, 30)], 5)
    path(s, p, leaf, EDGE)
    path(s, p, [(24, 30), (90, 82)], DETAIL)
    for k in range(4):
        path(s, p, [(60 + k*8, 46 + k*7), (70 + k*8, 62 + k*7)], GUIDE, dashed=True)
    path(s, p, [(100, 88), (114, 92)], GUIDE, dashed=True)
    eraser(s, 98, 6, 6)
    for u, v in ((92, 96), (88, 90), (96, 102)):
        circle(s, p, u - 98 + 98, v - 70, 1, DETAIL)
