from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import badge, block, front, side, turned

DESCRIPTION = "A reporter's handheld microphone wears a square station flag cube, beside a clock badge for the pending credential."


def draw(s):
    s.tube([(30, 30, 0), (30, 30, 62)], 5, EDGE)
    turned(s, [(5.6, 0), (6, 2), (5, 4)], 30, 30, -2)
    block(s, 16, 16, 48, 28, 28, 26, 2)
    f = front(s, 16, 44, 48)
    f.box(5, 5, 18, 16, 2, BOLD)
    f.line([(10, 13), (18, 13)], BOLD)
    sd = side(s, 44, 44, 48)
    sd.box(5, 5, 18, 16, 2, DETAIL)
    turned(s, [(5, 74), (8, 76), (10, 82), (10, 88), (7.5, 95), (.1, 98)], 30, 30, 0)
    for k in range(1, 4):
        s.line([(30 + 10*__import__("math").cos(a/57.3), 30 + 10*__import__("math").sin(a/57.3), 78 + k*4) for a in range(-50, 141, 10)], DETAIL)
    badge(s, "clock", 70, 50, 20, 13)
