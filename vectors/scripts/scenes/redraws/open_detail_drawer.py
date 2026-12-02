from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A desktop display highlights one profile row while a raised detail drawer slides in from its right edge with the profile's fields."


def draw(s):
    sc, (w, h) = monitor(s, 0, 0, 0, 140, 86)
    for i in range(6):
        y = h - 14 - i*12
        ink = EDGE if i == 2 else DETAIL
        sc.circle(10, y + 4, 3, ink)
        sc.line([(17, y + 4), (60, y + 4)], ink)
        if i == 2:
            sc.rect(4, y - 1, 90, 10, 2, BOLD)
    d = sc.raised(rr(46, h - 4, 2, w - 48, 2), 3, BOLD)
    d.circle(w - 25, h - 18, 8, EDGE)
    avatar(d, w - 25, h - 23, 12, EDGE)
    for k in range(4):
        d.rect(w - 44, h - 42 - k*9, 38, 6, 1.5, DETAIL)
