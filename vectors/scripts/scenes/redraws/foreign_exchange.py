from math import cos, radians, sin

from scenes.redraws._kit import arrow
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, coins, oval, seg

DESCRIPTION = "A round turntable carries two coin stacks of different currencies across from each other, curved arrows tracing the swap."


def draw(s):
    s.disk(0, 0, 0, 56, 56, 6)
    s.disk(0, 0, 6, 50, 50, 3)
    s.line([(a, b, 9) for a, b in oval(0, 0, 8, 8, count=40)], DETAIL)
    coins(s, -26, -18, 9, 13, 8)
    coins(s, 26, 18, 9, 13, 5, ink=BOLD)
    z = 9.2
    arrow(s, [(40*cos(radians(a)), 40*sin(radians(a)), z) for a in range(-110, -20, 6)], EDGE, 5)
    arrow(s, [(40*cos(radians(a)), 40*sin(radians(a)), z) for a in range(70, 160, 6)], EDGE, 5)
    for x, y, h, ink, mark in ((-26, -18, 8, EDGE, "s"), (26, 18, 5, BOLD, "e")):
        top = 9 + h*2.6
        if mark == "s":
            s.line([(x + 3, y - 4, top), (x - 3, y - 2, top), (x + 3, y + 2, top), (x - 3, y + 4, top)], DETAIL)
            s.line([(x, y - 6, top), (x, y + 6, top)], DETAIL)
        else:
            s.line([(x + 4*cos(radians(t)), y + 4*sin(radians(t)), top) for t in range(40, 321, 20)], BOLD)
            s.line([(x - 5, y - 1, top), (x + 1, y - 1, top)], BOLD)
            s.line([(x - 5, y + 1.6, top), (x + 1, y + 1.6, top)], BOLD)
