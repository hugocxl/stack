from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, rod_x, rod_y, side

DESCRIPTION = "A bench vise squeezes a stack of thin plates tightly together between its jaws."


def draw(s):
    blk(s, 0, 0, 0, 120, 40, 8, 2)
    blk(s, 6, 6, 8, 18, 28, 34, 2)
    for k in range(9):
        blk(s, 25 + k*4.2, 8, 12, 3.4, 24, 28, .4)
    blk(s, 64, 6, 8, 18, 28, 34, 2, BOLD)
    rod_x(s, 82, 112, 20, 24, 3)
    rod_y(s, 4, 36, 112, 24, 1.6)
    for y in (4, 36):
        rod_y(s, y - 2, y + 1, 112, 24, 3)
    jaw = side(82, 34, 8)
    for v in (24, 30):
        s.line([jaw(2, v), jaw(26, v)], DETAIL)
