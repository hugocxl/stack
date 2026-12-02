from scenes.redraws._s4 import *

DESCRIPTION = "An instant camera ejects a fresh print from its front slot, a sparkle forming on the new picture."


def draw(s):
    s.box(0, 0, 0, 88, 56, 66, 9)
    s.box(10, 8, 66, 22, 18, 5, 2)
    front = F(0, 56, 0)
    rect(s, front, 60, 46, 18, 12, 2, DETAIL)
    rect(s, front, 8, 8, 72, 6, 2, DETAIL)
    lens = F(0, 66, 0)
    slab(s, lens, oval(40, 38, 17, 17, count=60)[:-1], 10)
    circle(s, lens, 40, 38, 11, DETAIL)
    circle(s, lens, 40, 38, 5, EDGE)
    s.disk(70, 14, 66, 6, 6, 4)
    s.box(12, 56, 9, 64, 50, 1.4, 1, BOLD)
    p = G(12, 106, 10.4)
    rect(s, p, 5, 13, 54, 32, 1.5, DETAIL)
    photo(s, p, 5, 13, 54, 32, GUIDE, frame=False)
    sparkle(s, p, 32, 30, 8, BOLD)
