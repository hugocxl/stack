from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A row of rising metric columns on a base stops just beneath a guard rail held on two posts.'


def draw(s):
    b = slab(s, 0, 0, 0, 150, 48, 6, 5)
    for x in (8, 138):
        post(s, x, 8, 6, 66, 2)
    for i, hgt in enumerate((24, 34, 30, 44, 50, 54)):
        c = block(s, 22 + i*19, 16, 6, 13, 16, hgt, BOLD if i == 5 else EDGE)
        c.front.line([(3, 3), (10, 3)], GUIDE)
    s.tube([(8, 8, 66), (138, 8, 66)], 2.4, BOLD)
    for x in (40, 72, 104):
        s.tube([(x, 8, 66), (x, 8, 62)], 1)
