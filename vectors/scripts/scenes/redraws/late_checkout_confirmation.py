from scenes.redraws._s4 import *

DESCRIPTION = "A hotel door hanger printed with a clock and a check mark hangs from the lever handle of a door."


def draw(s):
    s.box(0, 0, 0, 80, 10, 130, 2)
    d = F(0, 10, 0)
    rect(s, d, 6, 6, 68, 118, 2, GUIDE)
    rose = F(0, 12, 0)
    slab(s, rose, oval(58, 90, 7, 7, count=40)[:-1], 2)
    s.tube([(58, 12, 90), (58, 22, 90)], 3)
    s.tube([(58, 22, 90), (30, 22, 90)], 3)
    s.box(56, 10, 52, 8, 2, 14, 2)
    h = F(34, 20, 8)
    w, top = 48, 64
    out = [(0, 0), (w, 0), (w, top)] + [(w/2 + 16*cos(radians(a)), top + 14 + 16*sin(radians(a))) for a in range(0, 181, 15)] + [(0, top)]
    hole = [(w/2 + 6.5*cos(radians(a)), top + 16 + 6.5*sin(radians(a))) for a in range(0, 360, 20)]
    slab(s, h, out, 1.4, BOLD)
    loop(s, h, hole, EDGE)
    clock_face(s, h, w/2, 40, 13, 60, 0, BOLD)
    rect(s, h, 8, 8, w - 16, 14, 2, DETAIL)
    mark(s, h, "check", w/2, 15, 5, EDGE)
