from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = "A desk tent calendar has one date cell outlined around a mentor's portrait and a clock mark."


def draw(s):
    pg, (w, h) = tent_calendar(s, 0, 0, 0, 116, 90)
    pg.rect(0, h - 12, w, 10, 1.5, DETAIL)
    gw, gh = w/6, (h - 16)/4
    for i in range(6):
        for j in range(4):
            x, y = i*gw, j*gh
            if (i, j) == (3, 1):
                pg.raised(rr(gw - 2, gh - 2, 2, x + 1, y + 1), 1.6, BOLD)
                head_mark(pg.at(0, 0, 1.6), x + gw/2, y + 3, gh - 6, EDGE)
            else:
                pg.rect(x + 1, y + 1, gw - 2, gh - 2, 1.2, DETAIL if (i + j) % 3 else GUIDE)
