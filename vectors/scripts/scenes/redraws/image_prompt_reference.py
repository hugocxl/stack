from scenes.redraws._s4 import *

DESCRIPTION = "A reference photo and a written prompt card are pinned side by side on a cork board."


def draw(s):
    for x in (12, 112):
        s.box(x, -12, 0, 12, 18, 4, 2)
    b = F(0, 0, 4)
    slab(s, b, squircle(136, 90, 4), 6)
    rect(s, b, 6, 6, 124, 78, 2, DETAIL)
    p = F(16, .8, 22)
    slab(s, p, squircle(56, 44, 1.5), .8, BOLD)
    photo(s, p, 4, 4, 48, 36, EDGE)
    c = F(80, .8, 16)
    slab(s, c, squircle(44, 52, 1.5), .8)
    lines(s, c, 6, 40, [30, 24, 32, 18, 26], 6.5)
    for (x, z), ink in (((44, 62), BOLD), ((102, 64), EDGE)):
        s.tube([(x, 1, z), (x, 7, z)], .8)
        s.disk(x, 7, z - 0.01, 0.1, 0.1, 0.02)
        head = F(x, 9, z)
        slab(s, head, oval(0, 0, 3.4, 3.4, count=24)[:-1], 3, ink)
