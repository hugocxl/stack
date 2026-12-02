from scenes.redraws._s4 import *

DESCRIPTION = "A key-switch panel has three lock cylinders; two are shut behind padlocked covers and only the middle one takes the inserted key."


def draw(s):
    s.box(0, 0, 0, 170, 22, 90, 4)
    f = F(0, 22, 0)
    rect(s, f, 6, 6, 158, 78, 3, DETAIL)
    for i, u in enumerate((32, 85, 138)):
        rose = F(0, 24, 0)
        slab(s, rose, oval(u, 46, 15, 15, count=48)[:-1], 2)
        cyl = F(0, 27, 0)
        slab(s, cyl, oval(u, 46, 9, 9, count=40)[:-1], 3, BOLD if i == 1 else EDGE)
        path(s, cyl, [(u, 41), (u, 51)], EDGE)
        if i == 1:
            s.box(u - 1.2, 27, 42, 2.4, 14, 8, .5, BOLD)
            bow = R(u + 1.6, 66, 32)
            slab(s, bow, squircle(28, 28, 10), 3.2, BOLD)
            circle(s, bow, 21, 14, 3.6, EDGE)
            continue
        s.box(u - 20, 27, 26, 40, 4, 40, 3)
        cv = F(u - 20, 31, 26)
        rect(s, cv, 4, 4, 32, 32, 2, DETAIL)
        s.box(u - 4, 31, 14, 8, 3, 14, 1.5)
        padlock(s, u - 11, 36, 4, 22, 18, 5)
    for u in (32, 85, 138):
        circle(s, f, u, 14, 2.2, BOLD if u == 85 else DETAIL)
