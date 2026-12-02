from scenes.redraws._s4 import *

DESCRIPTION = "A film canister lies with its lid off and a reel inside, a library citation card tucked under it."


def draw(s):
    c = G(80, 120, 0)
    slab(s, c, squircle(110, 70, 3), 1)
    lines(s, c, 50, 58, [50, 40], 7, EDGE)
    lines(s, c, 50, 34, [52], 7, DETAIL)
    lines(s, c, 50, 22, [36], 7, BOLD)
    lines(s, c, 62, 12, [40], 7, DETAIL)
    s.disk(40, 40, 0, 46, 46, 10)
    s.disk(40, 40, 10, 41, 41, 3)
    top = G(40, 40, 13)
    circle(s, top, 0, 0, 8, EDGE)
    for a in range(0, 360, 60):
        circle(s, top, 24*cos(radians(a)), 24*sin(radians(a)), 7, DETAIL)
    circle(s, top, 0, 0, 36, DETAIL)
