from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import circle, ground, line, rrect

DESCRIPTION = "A backup tape cartridge shows its two reels through a top window beside a labelled spine, a padlock badge guarding the snapshot."


def draw(s):
    s.box(0, 0, 0, 100, 96, 20, 4)
    top = ground(0, 96, 20)
    rrect(s, top, 12, 30, 76, 48, 4, EDGE)
    for u in (32, 68):
        circle(s, top, u, 54, 16, DETAIL)
        circle(s, top, u, 54, 6, EDGE)
        for k in range(6):
            from math import cos, radians, sin
            a = radians(60*k)
            line(s, top, [(u + 6*cos(a), 54 + 6*sin(a)), (u + 9*cos(a), 54 + 9*sin(a))], DETAIL)
    line(s, top, [(32, 38), (68, 38)], EDGE)
    rrect(s, top, 12, 8, 54, 14, 2, DETAIL)
    line(s, top, [(16, 15), (44, 15)], DETAIL)
    s.box(4, 96, 4, 22, 2, 10, 1, DETAIL)
    s.box(74, 96, 4, 22, 2, 10, 1, DETAIL)
    badge(s, "lock", 108, 30, 34, 13)
