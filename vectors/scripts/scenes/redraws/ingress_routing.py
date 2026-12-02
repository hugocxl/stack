from scenes.redraws._s4 import *

DESCRIPTION = "Two painted lanes merge on the road before a barrier gate whose striped boom stands raised to let traffic in."


def draw(s):
    s.box(20, -44, 0, 160, 88, 3, 3)
    g = G(0, 0, 3)
    for y in (-24, 24):
        path(s, g, smooth([(28, y), (52, y), (80, y*.35), (100, 0)], 4), EDGE)
    path(s, g, [(100, 0), (150, 0)], DETAIL)
    arrow2d(s, g, [(150, 0), (172, 0)], EDGE, 7)
    for y in (-40, 40):
        path(s, g, [(24, y), (176, y)], DETAIL)
    s.box(104, -82, 0, 40, 32, 70, 3)
    f = F(104, -50, 0)
    rect(s, f, 6, 36, 28, 26, 2, DETAIL)
    circle(s, f, 20, 49, 6, EDGE)
    for k in range(4):
        path(s, f, [(7, 8 + k*4), (25, 8 + k*4)], DETAIL)
    side = R(144, -50, 0)
    rect(s, side, 4, 6, 20, 46, 2, GUIDE)
    s.box(102, -84, 70, 44, 36, 4, 2)
    s.disk(124, -66, 74, 6, 6, 4)
    turned(s, [(5, 0), (5, 6), (.1, 9)], 124, -66, 78, BOLD, steps=2)
    s.box(119, -50, 38, 10, 8, 14, 2)
    pivot = (124, -42, 45)
    a = radians(38)
    L = 120
    tip = (124, -42 + L*cos(a), 45 + L*sin(a))
    s.tube([pivot, tip], 3.4, BOLD)
    for k in range(1, 8, 2):
        t0, t1 = k/8, (k + 1)/8
        s.line([(124, -42 + L*cos(a)*t0, 45 + L*sin(a)*t0), (124, -42 + L*cos(a)*t1, 45 + L*sin(a)*t1)], BOLD)
    s.box(118, 46, 3, 12, 10, 34, 2)
    s.box(116, 44, 37, 16, 14, 4, 2)
