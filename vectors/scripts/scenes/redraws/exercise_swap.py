from scenes.redraws._kit import coin
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, oval

DESCRIPTION = "A two-tier dumbbell rack has one dumbbell lifted out of its cradle on the top shelf."


def dumbbell(s, x, z, r, y0=-5, y1=15, ink=EDGE):
    coin(s, x, y0 + 3, z, r, depth=3, ink=ink)
    s.tube([(x, y0 + 3, z), (x, y1 - 3, z)], r*.28, ink)
    coin(s, x, y1, z, r, depth=3, ink=ink)
    s.line([(x + a, y1 + .02, z + b) for a, b in oval(0, 0, r*.35, r*.35, count=30)], DETAIL)


def draw(s):
    s.box(-52, -8, 0, 6, 26, 36, 1.2)
    s.box(-46, -6, 10, 92, 22, 3, 1)
    for x in (-36, -18, 0, 18, 36):
        dumbbell(s, x, 18.5, 5.5)
    s.box(46, -8, 0, 6, 26, 36, 1.2)
    s.box(-52, -8, 36, 104, 26, 4, 1.2)
    s.line([(-50, 18, 37.5), (50, 18, 37.5)], DETAIL)
    for x in (-38, -20, 20, 38):
        dumbbell(s, x, 47, 7)
    # The empty cradle of the lifted dumbbell.
    for y in (-2, 12):
        s.line([(-5, y, 40), (0, y, 37.5), (5, y, 40)], DETAIL)
    s.line([(0, 5, 52), (0, 5, 66)], GUIDE, dashed=True)
    dumbbell(s, 0, 76, 7, ink=BOLD)
