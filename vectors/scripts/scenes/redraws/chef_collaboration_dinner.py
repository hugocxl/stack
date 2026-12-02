from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, chair, cyl, leg, seg, top, turned

DESCRIPTION = "A dinner table set for two has plates, cutlery and wine glasses around a lidded casserole the chefs share."


def setting(s, x, y, flip):
    cyl(s, x, y, 33, 11, 1.2)
    s.ellipse(x, y, 34.2, 7, 7, DETAIL)
    deck = top(0, 0, 33.1)
    for d in (-15, -13):
        seg(s, deck, [(x + d*flip, y - 9), (x + d*flip, y + 9)], EDGE)
    seg(s, deck, [(x + 15*flip, y - 9), (x + 15*flip, y + 9)], EDGE)
    turned(s, [(3.5, 0), (3.5, .6), (.6, 1.5), (.6, 9), (3.2, 10.5), (4.4, 15), (4, 19)], x + 12*flip, y - 14, 33)
    s.ellipse(x + 12*flip, y - 14, 52, 4, 4, EDGE)


def draw(s):
    chair(s, -14, 28, "+x", seat=18)
    for x, y in ((4, 4), (96, 4), (4, 52), (96, 52)):
        leg(s, x, y, 0, 30, 1.6)
    blk(s, 0, 0, 30, 100, 56, 3, 3)
    setting(s, 20, 30, 1)
    setting(s, 80, 30, -1)
    turned(s, [(12, 0), (13, 2), (13, 10), (12, 12)], 50, 28, 33, EDGE)
    turned(s, [(12.5, 0), (11, 3), (6, 5), (2.5, 6), (2.5, 8), (.2, 8.5)], 50, 28, 45, BOLD)
    for sgn in (-1, 1):
        s.box(50 + sgn*13 - 1.5, 26, 40, 3, 4, 2, .8)
    chair(s, 114, 28, "-x", seat=18)
