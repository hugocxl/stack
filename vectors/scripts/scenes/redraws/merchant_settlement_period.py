from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A ring-bound payout calendar brackets a run of date cells that ends on a raised currency-marked settlement date.'


def draw(s):
    pg, (w, h) = tent_calendar(s, 0, 0, 0, 116, 90)
    pg.rect(0, h - 12, w, 10, 1.5, DETAIL)
    gw, gh = w/7, (h - 16)/4
    for i in range(7):
        for j in range(4):
            x, y = i*gw, j*gh
            if (i, j) == (5, 1):
                k = pg.raised(rr(gw - 2, gh - 2, 2, x + 1, y + 1), 1.8, BOLD)
                coin_mark(k, x + gw/2, y + gh/2, 4.6)
            else:
                pg.rect(x + 1, y + 1, gw - 2, gh - 2, 1.2, DETAIL)
    y = gh*2 - 1
    pg.line([(gw + 2, y - 2.5), (gw + 2, y), (gw*5 - 2, y), (gw*5 - 2, y - 2.5)], EDGE)
