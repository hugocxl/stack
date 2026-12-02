from scenes.redraws._s1 import BOLD, DETAIL, EDGE, baseplate, blk, brick, leg, loupe, rod_x, top

DESCRIPTION = "A magnifier on an arm stand hangs over one brick on a baseplate to inspect how it fits."


def draw(s):
    blk(s, -30, 8, 0, 18, 18, 6, 2)
    leg(s, -21, 17, 6, 64, 1.8)
    baseplate(s, 0, 0, 6, 5)
    brick(s, 0, 24, 3.2, 2, 2)
    brick(s, 16, 8, 3.2, 3, 2, BOLD)
    rod_x(s, -21, 12, 17, 62, 1.4)
    loupe(s, top(0, 0, 50), 26, 16, 16, EDGE, handle=(-1, 0))
