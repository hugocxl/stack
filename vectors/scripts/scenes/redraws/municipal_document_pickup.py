from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A civic pickup locker bank has one door swung open, a tabbed document folder standing inside the lit compartment.'


def draw(s):
    b = block(s, 0, 0, 0, 120, 44, 110)
    f = b.front
    cells = [(x, y) for x in range(4) for y in range(4)]
    for i, j in cells:
        x, y = 4 + i*28.5, 4 + j*26
        if (i, j) == (2, 1):
            continue
        f.rect(x, y, 26, 23, 1.5, EDGE)
        f.rect(x + 20, y + 9, 2.4, 6, 1, DETAIL)
    x, y = 4 + 2*28.5, 4 + 26
    f.face([(x, y), (x + 26, y), (x + 26, y + 23), (x, y + 23)])
    f.line([(x + 1.5, y + 1.5), (x + 1.5, y + 21.5), (x + 24.5, y + 21.5)], GUIDE)
    fd = front(s, x + 4, 40, y + 2)
    fd.plate([(0, 0), (18, 0), (18, 15), (12, 15), (11, 18), (4, 18), (3, 15), (0, 15)], 1, BOLD)
    fd.rules(3, 10, [12, 8], 4)
    lf = F(s, (x, 44 + 24, y), (0, -1, 0), (0, 0, 1))
    lf.plate(rr(24, 23, 1), 1.6, BOLD)
    lf.rect(3, 8, 2.4, 6, 1, DETAIL)
    b.side.rect(8, 60, 28, 30, 2, DETAIL)
    b.side.rect(12, 70, 20, 16, 1, GUIDE)
