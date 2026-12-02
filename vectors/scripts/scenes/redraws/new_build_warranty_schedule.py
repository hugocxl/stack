from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A desk tent calendar headed by a new house marks three covered warranty milestones as ringed date cells across its months.'


def draw(s):
    pg, (w, h) = tent_calendar(s, 0, 0, 0, 120, 92)
    house_mark(pg, 4, h - 16, 12, EDGE)
    pg.rules(22, h - 8, [40, 28], 5)
    gw, gh = w/7, (h - 22)/4
    for i in range(7):
        for j in range(4):
            x, y = i*gw, j*gh
            if (i, j) in ((1, 3), (3, 2), (5, 0)):
                pg.raised(rr(gw - 2, gh - 2, 2, x + 1, y + 1), 1.6, BOLD).circle(x + gw/2, y + gh/2, 3, BOLD)
            else:
                pg.rect(x + 1, y + 1, gw - 2, gh - 2, 1.2, DETAIL)
