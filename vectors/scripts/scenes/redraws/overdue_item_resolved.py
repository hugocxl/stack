from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A closed library book shows its date-due card pulled from the pocket, an expired date crossed out and a fresh return check stamped beside it.'


def draw(s):
    b = slab(s, 0, 0, 0, 90, 120, 18, 3)
    b.front.line([(4, 6), (86, 6)], GUIDE)
    b.front.line([(4, 12), (86, 12)], GUIDE)
    b.side.line([(4, 9), (116, 9)], GUIDE)
    t = b.top
    t.rect(6, 6, 78, 108, 2, DETAIL)
    t.rect(14, 12, 40, 30, 1, EDGE)
    c = t.at(18, 26, 0)
    cd = c.raised(rr(32, 56, 1), .8, BOLD)
    cd.rect(3, 40, 26, 8, 1, DETAIL)
    for k in range(4):
        cd.line([(3, 34 - k*7), (29, 34 - k*7)], GUIDE)
    cd.line([(5, 26), (14, 30)], DETAIL)
    cd.line([(5, 30), (14, 26)], BOLD)
    cd.circle(22, 18, 6, BOLD)
    cd.line([(19, 18), (21.4, 15.6), (25, 20.4)], BOLD)
