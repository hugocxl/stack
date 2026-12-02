from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, Frame, lean
from math import cos, radians, sin

DESCRIPTION = "A standing reservation pad on its easel back lists two confirmed rows and one waiting row, with a clock badge on the waiting row."


def draw(s):
    t = radians(16)
    back = Frame(s, (0, -2*110*sin(t), 0), (1, 0, 0), (0, sin(t), cos(t)))
    back.plate([(0, 0), (90, 0), (90, 110), (0, 110)], 2)
    p = lean(s, 0, 0, 0, 16)
    p.plate([(0, 0), (90, 0), (90, 110), (0, 110)], 6)
    for k in range(5):
        p.circle(14 + k*15.5, 104, 2.4, EDGE)
    p.rect(8, 84, 44, 8, 1.5, EDGE)
    for i in range(3):
        v = 66 - i*20
        p.rect(8, v - 6, 12, 12, 2, EDGE if i < 2 else BOLD)
        if i < 2:
            p.glyph("check", 14, v, 4.4, EDGE)
        p.rules(26, v + 2, [44, 30], 5, DETAIL)
    badge(s, "clock", 92, 4, 26, 12)
