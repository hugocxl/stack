from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A desktop display draws a waterfall of four staggered trace spans hanging from one parent span, each with its own timing tick.'


def draw(s):
    sc, (w, h) = monitor(s, 0, 0, 0, 132, 84)
    sc.line([(6, h - 10), (w - 6, h - 10)], DETAIL)
    for i in range(6):
        sc.line([(10 + i*20, h - 12), (10 + i*20, h - 8)], DETAIL)
    spans = [(8, 100), (18, 40), (34, 30), (62, 46), (70, 22)]
    for i, (x, l) in enumerate(spans):
        y = h - 24 - i*11
        ink = BOLD if i == 3 else EDGE
        sc.raised(rr(l, 6, 2, x, y), 1.6, ink)
        if i:
            sc.line([(x, y + 6), (x - 4, y + 6), (x - 4, y + 11)], GUIDE) if False else sc.line([(x + 1, y + 6), (x + 1, y + 9)], GUIDE)
