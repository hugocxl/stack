from scenes.redraws._s4 import *

DESCRIPTION = "A coin drops toward the slot of a glass savings jar that is already partly filled with stacked coins."


def draw(s):
    r, h = 40, 90
    turned(s, [(r - 4, 0), (r, 4), (r, h - 14), (r*.8, h - 4), (r*.8, h)], 0, 0, 0, steps=3)
    for (x, y, n) in ((-14, -10, 5), (12, -16, 7), (-4, 14, 4), (18, 8, 6)):
        for k in range(n):
            s.disk(x, y, 4 + k*4, 10, 10, 4)
    s.disk(0, 0, h, r*.8 + 2, r*.8 + 2, 6)
    top = G(0, 0, h + 6)
    rect(s, top, -14, -2.5, 28, 5, 2.5, EDGE)
    s.line([(r*cos(radians(45)), r*sin(radians(45)), 10), (r*cos(radians(45)), r*sin(radians(45)), h - 18)], GUIDE)
    c = F(-15, 0, h + 26)
    slab(s, c, oval(15, 15, 15, 15, count=48)[:-1], 4, BOLD)
    circle(s, c, 15, 15, 11, DETAIL)
    path(s, c, [(15, 7), (15, 23)], BOLD)
    path(s, c, [(7, 15), (23, 15)], BOLD)
