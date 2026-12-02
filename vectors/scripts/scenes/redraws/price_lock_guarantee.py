from math import cos, radians, sin
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, prism

DESCRIPTION = "A padlock lies on the counter with its bold shackle locked through the eyelet of a paper price tag."


def draw(s):
    tag = [(62, -44, 0), (94, -44, 0), (94, 6, 0), (86, 16, 0), (70, 16, 0), (62, 6, 0)]
    prism(s, tag, (0, 0, 1), EDGE)
    for k, w in enumerate((22, 16, 20)):
        s.line([(67, -36 + k*7, 1.05), (67 + w, -36 + k*7, 1.05)], DETAIL)
    s.line([(67, -12, 1.05), (89, -12, 1.05)], BOLD)
    s.ring(78, 8, 1, 4.6, 4.6, .6, 1.6)
    pts = [(66, 44, 6), (66, 10, 6)]
    pts += [(78 - 12*cos(radians(a)), 10 - 12*sin(radians(a)), 6) for a in range(10, 171, 10)]
    pts += [(90, 10, 6), (90, 44, 6)]
    s.tube(pts, 3, BOLD)
    block(s, 58, 40, 0, 40, 34, 4, 7)
    top = block(s, 58, 40, 4, 40, 34, 14, 7)
    top.oval(20, 18, 3.4, 3.4, EDGE)
    top.line([(20, 21), (20, 27)], EDGE)
    top.box(4, 4, 32, 26, 5, DETAIL)
