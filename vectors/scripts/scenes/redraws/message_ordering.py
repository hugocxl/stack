from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A kitchen-style order rail holds three message slips in sequence, the first marked with one dot and pulled forward.'


def draw(s):
    w = block(s, 0, 0, 0, 150, 6, 92)
    w.front.slots(6, 6, 0, 0)
    for i, x in enumerate((92, 54, 16)):
        n = 3 - i
        ink = BOLD if n == 1 else EDGE
        f = front(s, x, 7 + (3 if n == 1 else 0), 18 - (6 if n == 1 else 0))
        f.plate(rr(32, 58 + (6 if n == 1 else 0), 2), .8, ink)
        hh = 58 + (6 if n == 1 else 0)
        for k in range(n):
            f.circle(8 + k*6, hh - 10, 1.8, ink)
        f.rules(6, hh - 20, [20, 14, 18, 10], 5.5)
        f.line([(4, 6), (28, 6)], GUIDE)
    b = block(s, 4, 6, 70, 142, 8, 6)
    b.front.line([(3, 3), (139, 3)], DETAIL)
