from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'On an open notebook, a raised image block lifts out of its dashed slot on the left page and travels along one arrow to the facing page.'


def draw(s):
    l, r = open_book(s, 0, 0, 0, 62, 84)
    l.rules(6, 76, [48, 40], 7)
    l.rect(8, 30, 44, 26, 2, BOLD, dashed=True)
    l.rules(6, 20, [50, 36], 7)
    r.rules(8, 76, [44, 36, 46], 7)
    r.rect(8, 20, 44, 26, 2, GUIDE)
    blk = top(s, -6, 58, 34)
    bk = blk.raised(rr(44, 26, 2), 3, BOLD)
    bk.line([(4, 4), (16, 16), (24, 9), (32, 18), (40, 4)], DETAIL)
    bk.circle(34, 20, 2.4, DETAIL)
    from scenes.redraws._kit import arrow
    arrow(s, [(18, 60, 34), (40, 60, 26), (60, 58, 12)], BOLD, 6)
