from scenes.redraws._s4 import *

DESCRIPTION = "A backup tape drive takes one cartridge, half inserted, from a short stack of numbered-free tape cartridges."


def draw(s):
    for i in range(3):
        s.box(120, 10 + i*0, i*14, 50, 56, 12, 3)
        top = G(120, 66, i*14 + 12)
    circle(s, top, 16, 34, 9, DETAIL)
    circle(s, top, 34, 34, 9, DETAIL)
    rect(s, top, 6, 6, 38, 12, 2, DETAIL)
    s.box(0, 0, 0, 100, 70, 34, 6)
    front = F(0, 70, 0)
    rect(s, front, 10, 12, 60, 10, 2, DETAIL)
    circle(s, front, 86, 17, 2.4, EDGE)
    rect(s, front, 78, 24, 14, 4, 1.5, DETAIL)
    s.box(14, 70, 14, 52, 26, 10, 2.5, BOLD)
    t = G(14, 96, 24)
    circle(s, t, 16, 14, 6, DETAIL)
    circle(s, t, 36, 14, 6, DETAIL)
