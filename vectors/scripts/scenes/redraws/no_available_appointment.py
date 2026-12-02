from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A desk tent calendar has every slot already struck through, leaving one dashed appointment cell and no free time.'


def draw(s):
    pg, (w, h) = tent_calendar(s, 0, 0, 0, 118, 92)
    pg.rect(0, h - 12, w, 10, 1.5, DETAIL)
    gw, gh = w/6, (h - 16)/4
    for i in range(6):
        for j in range(4):
            x, y = i*gw, j*gh
            if (i, j) == (2, 1):
                pg.rect(x + 1, y + 1, gw - 2, gh - 2, 1.2, BOLD, dashed=True)
            else:
                pg.rect(x + 1, y + 1, gw - 2, gh - 2, 1.2, DETAIL)
                pg.line([(x + 3, y + 3), (x + gw - 3, y + gh - 3)], GUIDE)
