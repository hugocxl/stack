from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A banknote slides under a bank teller's glass screen through the counter tray, its speaking grille above."


def draw(s):
    slab(s, 0, 0, 0, 150, 60, 30, 3)
    g = front(s, 6, 28, 30)
    g.plate([(0, 0), (52, 0), (52, 10), (86, 10), (86, 0), (138, 0), (138, 84), (0, 84)], 2.4, EDGE)
    g.rect(4, 14, 130, 66, 2, GUIDE)
    g.circle(69, 50, 12, DETAIL)
    for a in range(0, 360, 45):
        g.circle(69 + 6*cos(radians(a)), 50 + 6*sin(radians(a)), 1, DETAIL)
    g.circle(69, 50, 1, DETAIL)
    t = top(s, 50, 52, 28)
    t.line([(0, 0), (0, 40)], DETAIL)
    t.line([(50, 0), (50, 40)], DETAIL)
    n = top(s, 46, 76, 30)
    nt = n.raised(rr(60, 38, 1.2), .8, BOLD)
    nt.rect(3, 3, 54, 32, 1, DETAIL)
    nt.circle(30, 19, 9, EDGE)
    coin_mark(nt, 30, 19, 4.6, BOLD)
    nt.circle(10, 10, 2.4, DETAIL)
    nt.circle(50, 28, 2.4, DETAIL)
