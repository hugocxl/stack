from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A memory module stands in its socket, a row of chips on its board with one chip filled to capacity.'


def draw(s):
    slab(s, -6, -4, 0, 152, 14, 10, 3)
    for x in (-6, 140):
        block(s, x, -5, 10, 6, 16, 14)
    f = front(s, 0, 2, 8)
    f.plate([(0, 0), (60, 0), (60, 3), (64, 3), (64, 0), (140, 0), (140, 40), (0, 40)], 1.6)
    for i in range(46):
        if not 60 <= i*3 + 2 <= 64:
            f.line([(i*3 + 2, 1.5), (i*3 + 2, 6)], GUIDE)
    f.line([(0, 8), (140, 8)], DETAIL)
    for i in range(8):
        ink = BOLD if i == 5 else EDGE
        k = f.at(0, 0).key(6 + i*16.5, 13, 13, 20, 2.2, 1, ink)
        if i == 5:
            for v in range(4):
                k.line([(8 + i*16.5 - 2, 16 + v*4.5), (8 + i*16.5 + 8, 16 + v*4.5)], DETAIL)
    f.rect(4, 35, 20, 2, .8, GUIDE)
