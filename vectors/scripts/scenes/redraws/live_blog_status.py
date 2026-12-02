from scenes.redraws._s4 import *

DESCRIPTION = "A wall-mounted on-air lamp box glows with a live dot between broadcast arcs."


def draw(s):
    s.box(0, 0, 0, 150, 30, 70, 8)
    f = F(0, 30, 0)
    rect(s, f, 8, 8, 134, 54, 6, EDGE)
    circle(s, f, 75, 35, 7, BOLD)
    circle(s, f, 75, 35, 3, BOLD)
    for r_ in (16, 26):
        path(s, f, arc(75, 35, r_, 40, -40, 10), BOLD if r_ == 16 else EDGE)
        path(s, f, arc(75, 35, r_, 140, 220, 10), BOLD if r_ == 16 else EDGE)
    for u in (30, 120):
        s.box(u - 4, -16, 30, 8, 16, 8, 2)
