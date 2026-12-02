from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, top
from scenes.redraws._kit import coin
from scenes.redraws._sf import coin_stack, turned

DESCRIPTION = "Coins roll down a sloped chute from a tall stack into a glass collecting jar."


def draw(s):
    blk(s, -12, -8, 0, 24, 28, 44, 2)
    coin_stack(s, 0, 6, 44, 8, 5)
    z0, z1, x0, x1 = 40, 16, 12, 84
    zz = lambda x: z0 + (z1 - z0)*(x - x0)/(x1 - x0)
    for x in (24, 72):
        blk(s, x - 2, 1, 0, 4, 4, zz(x) - 1, .8)
    s.face([(x0, 0, zz(x0)), (x1, 0, zz(x1)), (x1, 0, zz(x1) + 7), (x0, 0, zz(x0) + 7)], EDGE)
    s.face([(x0, 0, zz(x0)), (x1, 0, zz(x1)), (x1, 12, zz(x1)), (x0, 12, zz(x0))], DETAIL)
    for k, x in enumerate((30, 48, 64)):
        coin(s, x, 7, zz(x) + 6, 6, 2.4, BOLD if k == 1 else EDGE)
    s.face([(x0, 12, zz(x0)), (x1, 12, zz(x1)), (x1, 12, zz(x1) + 5), (x0, 12, zz(x0) + 5)], EDGE)
    turned(s, [(14, 0), (15, 2), (15, 26), (12, 30), (12, 32)], 98, 6, 0)
    s.ellipse(98, 6, 32, 11, 11, EDGE)
    coin_stack(s, 98, 6, 2, 10, 3)
    for z in (9, 14):
        s.ellipse(98, 6, z + 4, 15, 15, DETAIL, -40, 130)
