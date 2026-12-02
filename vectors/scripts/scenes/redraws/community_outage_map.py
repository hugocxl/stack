from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, front, leg, rod_x, rr, seg, warning
from scenes.redraws._sf import house

DESCRIPTION = "A block of three houses shares a power line from one pole, the dark house beside it flagged with a warning triangle."


def draw(s):
    blk(s, -10, -10, -4, 150, 70, 4, 3)
    for k, x in enumerate((0, 46, 92)):
        ink = BOLD if k == 1 else EDGE
        wall = house(s, x, 0, 0, 36, 32, 24, 14, 3)
        for u in (5, 23):
            rr(s, wall, u, 9, 8, 8, .8, ink if k == 1 else DETAIL)
            if k != 1:
                seg(s, wall, [(u + 4, 9), (u + 4, 17)], DETAIL)
        rr(s, wall, 15, 0, 6, 13, .8, DETAIL)
    leg(s, 136, 44, 0, 70, 1.8)
    rod_x(s, 128, 144, 44, 66, 1.2)
    for x in (18, 64, 110):
        s.line([(132, 44, 66), (x + 10, 16, 40)], DETAIL)
    warning(s, 64, 40, 38, 24)
