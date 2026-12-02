from geometry import rounded
from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, Frame, front, top
from math import cos, radians, sin

DESCRIPTION = "A rocker switch sits in a rounded wall-plate housing with its paddle greyed and locked midway, and a slash badge at one corner."


def draw(s):
    p = front(s, 0, 0, 0)
    p.plate(rounded(0, 0, 80, 110, 10), 8)
    p.rect(20, 25, 40, 60, 4, DETAIL)
    for v in (8, 102):
        p.circle(40, v, 2.4, DETAIL)
    paddle = Frame(s, (24, 0, 55), (1, 0, 0), (0, sin(radians(10)), cos(radians(10))))
    paddle.plate([(0, 0), (32, 0), (32, 26), (0, 26)], 6)
    paddle2 = Frame(s, (24, 0, 55), (1, 0, 0), (0, sin(radians(-10)), -cos(radians(10))))
    paddle2.plate([(0, 0), (32, 0), (32, 26), (0, 26)], 6)
    paddle.line([(4, 18), (28, 18)], GUIDE, dashed=True)
    badge(s, "slash", 78, 6, 100, 12)
