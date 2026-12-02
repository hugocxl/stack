from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'Two matching contact cards lie squared up on a desk, clamped together by one binder clip.'


def draw(s):
    for k, dx in ((1, 10), (0, 0)):
        c = top(s, dx, 70 + dx*.8, k*2.2)
        c.raised(rr(104, 62, 4), 2.2, EDGE)
    c = top(s, 0, 70, 4.4)
    c.rect(8, 22, 26, 30, 3, DETAIL)
    avatar(c, 21, 28, 20, EDGE)
    c.rules(42, 46, [44, 32, 38], 7)
    c.line([(8, 10), (96, 10)], GUIDE)
    b = block(s, 42, 4, 0, 26, 8, 7, BOLD)
    b.top.line([(2, 4), (24, 4)], DETAIL)
    for x in (46, 64):
        s.tube([(x, 6, 7), (x, 2, 12), (x, -10, 16), (x, -14, 12)], .9, BOLD)
    s.tube([(46, -14, 12), (64, -14, 12)], .9, BOLD)
