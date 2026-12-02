from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A week of meal-prep containers sits in two rows, each with divided compartments of grains, greens and protein, one lid set aside.'


def draw(s):
    for j, y in enumerate((0, 50)):
        for i in range(3):
            x = i*56
            b = block(s, x, y, 0, 50, 44, 16)
            if (i, j) == (2, 1):
                continue
            t = b.top
            t.rect(3, 3, 44, 38, 2, DETAIL)
            t.line([(26, 3), (26, 41)], DETAIL)
            t.line([(26, 22), (47, 22)], DETAIL)
            for k in range(5):
                t.circle(8 + (k % 3)*7, 12 + (k // 3)*10, 2, GUIDE)
            t.circle(36, 32, 5, GUIDE)
            t.line([(30, 10), (42, 16)], GUIDE)
    b = block(s, 112, 50, 0, 50, 44, 16, BOLD)
    close = tray(s, 112, 50, 0, 50, 44, 16)
    close()
    l = top(s, 124, 116, 0)
    l.raised(rr(50, 44, 4), 3)
