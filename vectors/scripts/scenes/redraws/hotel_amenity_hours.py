from math import cos, radians, sin

from scenes.redraws._kit import coin
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, post

DESCRIPTION = "A hotel pool with a tiled floor, lane rope and chrome ladder has a slatted lounger on its deck and a post clock showing the opening hours."


def lounger(s, x, y):
    for dx in (2, 50):
        for dy in (2, 22):
            post(s, x + dx, y + dy, 0, 10, 1.2)
    s.box(x, y, 10, 40, 24, 2.4, 1)
    for k in range(1, 8):
        s.line([(x + k*5, y + 1, 12.4), (x + k*5, y + 23, 12.4)], DETAIL)
    back = lambda u, v: (x + 40 + v*.5, y + u, 12 + v*.87)
    s.face([back(u, v) for u, v in [(0, 0), (24, 0), (24, 26), (0, 26)]], EDGE)
    for k in range(1, 5):
        s.line([back(1, k*5), back(23, k*5)], DETAIL)


def draw(s):
    W, D = 150, 110
    s.box(0, 0, 0, W, D, 8, 2)
    x0, y0, x1, y1 = 12, 12, 110, 98
    s.line([(x0, y0, 8), (x1, y0, 8), (x1, y1, 8), (x0, y1, 8), (x0, y0, 8)], EDGE)
    s.line([(x0 + 3, y0 + 3, 8), (x1 - 3, y0 + 3, 8), (x1 - 3, y1 - 3, 8)], DETAIL)
    s.line([(x0, y0, 8), (x0, y0, 0.5), (x1, y0, 0.5)], DETAIL)
    s.line([(x0, y0, 0.5), (x0, y1, 0.5)], DETAIL)
    for x in range(x0 + 14, x1, 14):
        s.line([(x, y0, .5), (x, y1 - 30, .5)], GUIDE)
    for y in range(y0 + 14, y1, 14):
        s.line([(x0, y, .5), (x1 - 40, y, .5)], GUIDE)
    s.line([(x0, 55, 7), (x1, 55, 7)], DETAIL)
    for x in range(x0 + 4, x1, 6):
        s.line([(x, 55, 7), (x + 2, 55, 7)], EDGE)
    for x in (60, 74):
        s.tube([(x, 14, 1), (x, 14, 18), (x, 10, 22), (x, 6, 18), (x, 6, 8)], 1.3)
    for z in (5, 10, 15):
        s.line([(60, 14, z), (74, 14, z)], EDGE)
    lounger(s, 116, 14)
    lounger(s, 116, 66)
    s.tube([(140, 6, 8), (140, 6, 76)], 2)
    coin(s, 140, 10, 92, 16, depth=4)
    face = lambda u, v: (140 + u, 10.02, 92 + v)
    for k in range(12):
        a = radians(90 - k*30)
        s.line([face(12*cos(a), 12*sin(a)), face(14*cos(a), 14*sin(a))], DETAIL)
    s.line([face(0, 0), face(0, 10)], BOLD)
    s.line([face(0, 0), face(7, -3.5)], BOLD)
