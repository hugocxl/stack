from scenes.redraws._s4 import *

DESCRIPTION = "A key ring carries a short chain ending in a small photo fob that previews where it leads."


def draw(s):
    s.tube([(20*cos(radians(a)), 20*sin(radians(a)), 2) for a in range(0, 361, 10)], 1.8)
    chain(s, 18, 0, 0, 2, 30, 14, 2.4)
    f = F(60, 4, 0)
    slab(s, f, squircle(70, 54, 5), 5, BOLD)
    rect(s, f, 6, 6, 58, 42, 2, DETAIL)
    photo(s, f, 9, 9, 52, 36, EDGE, frame=False)
    s.ring(60, 0, 50, 5, 5, 3, 2)
