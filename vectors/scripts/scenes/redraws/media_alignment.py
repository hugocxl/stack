from scenes.redraws._s4 import *

DESCRIPTION = "Two framed pictures hang on a wall panel, their top edges lined up under a spirit level laid across them."


def draw(s):
    w = F(0, 0, 0)
    slab(s, w, [(0, 0), (190, 0), (190, 130), (0, 130)], 4)
    for x, wd, h, kind in ((14, 70, 56, 0), (100, 76, 72, 1)):
        top = 98
        f = F(x, 6, top - h)
        s.box(x, 0, top - h, wd, 6, h, 1.5)
        rect(s, f, 5, 5, wd - 10, h - 10, 1, DETAIL)
        if kind == 0:
            photo(s, f, 8, 8, wd - 16, h - 16, EDGE, frame=False)
        else:
            loop(s, f, [(wd/2 - 8, h/2 - 10), (wd/2 - 8, h/2 + 10), (wd/2 + 10, h/2)], EDGE)
        s.line([(x + wd/2, 1, top + 12), (x + 8, 1, top), (x + wd - 8, 1, top)], GUIDE)
    s.box(10, 6, 98, 172, 10, 10, 2, BOLD)
    lv = F(10, 16, 98)
    rect(s, lv, 76, 2.5, 20, 5, 2.5, EDGE)
    path(s, lv, [(86, 2.5), (86, 7.5)], DETAIL)
    s.line([(14, 10, 2), (14, 10, 96)], GUIDE, dashed=True)
