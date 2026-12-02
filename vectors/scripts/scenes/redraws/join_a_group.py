from scenes.redraws._s4 import *

DESCRIPTION = "Three chairs face a shared activity board on an easel, and a fourth chair is pulled up at the end of the row."


def draw(s):
    for x in (30, 90):
        s.tube([(x, -100, 0), (x, -92, 90)], 1.8)
    s.tube([(60, -120, 0), (60, -98, 70)], 1.8)
    b = lean(10, -90, 26, 8)
    slab(s, b, squircle(100, 70, 3), 3)
    rect(s, b, 6, 6, 88, 58, 2, DETAIL)
    for i, (u, v) in enumerate(((24, 44), (50, 30), (74, 46))):
        circle(s, b, u, v, 7, EDGE)
    path(s, b, [(31, 42), (43, 32)], DETAIL)
    path(s, b, [(57, 32), (67, 44)], DETAIL)
    s.box(10, -86, 22, 100, 6, 3, 1)
    for i in range(3):
        chair(s, -10 + i*44, 0, 0, 30, 28, 24, 24, face="-y")
    chair(s, 128, 6, 0, 30, 28, 24, 24, face="-y", ink=BOLD)
