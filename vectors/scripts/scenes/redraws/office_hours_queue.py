from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A take-a-number ticket dispenser on its stand feeds a strip of queue tickets, the first one pulled forward.'


def draw(s):
    slab(s, -14, -14, 0, 28, 28, 4, 4)
    post(s, 0, 0, 4, 70, 2.4)
    b = slab(s, -22, -16, 70, 44, 32, 40, 10)
    b.front.rect(6, 26, 32, 8, 2, DETAIL)
    b.front.circle(22, 30, 2, EDGE)
    b.front.rect(12, 6, 20, 3, 1.4, EDGE)
    for k in range(3):
        t = front(s, -12, 17, 64 - k*14)
        t.plate(rr(24, 13, .8), .5, BOLD if k == 2 else EDGE)
        t.line([(4, 6.5), (14, 6.5)], DETAIL)
        t.circle(19, 6.5, 1.6, DETAIL)
        t.line([(0, 13), (24, 13)], GUIDE, dashed=True)
    from scenes.redraws._kit import arrow
    arrow(s, [(18, 20, 40), (34, 20, 40)], BOLD, 5)
