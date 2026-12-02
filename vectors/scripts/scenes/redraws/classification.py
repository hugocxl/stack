from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, prism, top

DESCRIPTION = "A shape-sorter box has round, triangular and square holes, and a cube hovers over its matching square slot."


def tri(cx, cy, r):
    return [(cx + r*cos(radians(a)), cy + r*sin(radians(a))) for a in (90, 210, 330)]


def draw(s):
    blk(s, 0, 0, 0, 90, 56, 34, 3)
    lid = top(0, 0, 34)
    s.face([lid(u, v) for u, v in __import__('geometry').oval(20, 28, 10, 10, count=48)], DETAIL)
    s.face([lid(u, v) for u, v in [(39, 36), (47, 18), (55, 36)]], DETAIL)
    s.face([lid(u, v) for u, v in [(64, 19), (82, 19), (82, 37), (64, 37)]], BOLD)
    cyl(s, 10, 78, 0, 9, 14)
    prism(s, [(40, 84, 0), (60, 84, 0), (50, 84, 17)], (0, -16, 0))
    blk(s, 65, 20, 52, 16, 16, 16, 1.5, BOLD)
    s.line([(73, 28, 50), (73, 28, 36)], DETAIL, dashed=True)
