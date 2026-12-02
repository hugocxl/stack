from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, leg, turned

DESCRIPTION = "An hourglass in a wooden frame runs its sand down, a measured buffer of time between two blocks."


def draw(s):
    blk(s, 0, 0, 0, 44, 44, 5, 2)
    for x, y in ((5, 5), (39, 5), (5, 39)):
        leg(s, x, y, 5, 66, 1.6)
    turned(s, [(15, 0), (15, 3), (12, 14), (6, 22), (2.4, 26), (6, 30), (12, 38), (15, 49), (15, 52)], 22, 22, 6)
    turned(s, [(10, 0), (5, 5), (.2, 8)], 22, 22, 6, BOLD)
    s.ellipse(22, 22, 48, 9, 9, BOLD)
    s.line([(22, 22, 32), (22, 22, 14)], BOLD, dashed=True)
    leg(s, 39, 39, 5, 66, 1.6)
    blk(s, 0, 0, 66, 44, 44, 5, 2)
