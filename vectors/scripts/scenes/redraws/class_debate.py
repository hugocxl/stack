from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, cyl, lectern, seg, side, turned

DESCRIPTION = "Two debate lecterns face the audience either side of a speaking timer, one microphone live in bold."


def mic(s, x, y, z, ink):
    cyl(s, x, y, z, 3.4, 1.6)
    s.tube([(x, y, z + 1.6), (x, y, z + 16), (x, y - 4, z + 22)], 1.1, ink)
    s.tube([(x, y - 4, z + 22), (x, y - 10, z + 22)], 2.4, ink)


def draw(s):
    blk(s, -10, -12, 0, 170, 60, 4, 2)
    lectern(s, 0, 0, 40, 28, 52)
    mic(s, 28, 10, 59, EDGE)
    # Speaking timer on a low stand between them.
    blk(s, 68, 6, 4, 16, 16, 30, 1.5)
    turned(s, [(9, 0), (9, 3), (8, 4)], 76, 14, 34)
    cyl(s, 76, 14, 38, 8, 3)
    s.line([(76, 14, 41), (76, 9, 41)], BOLD)
    s.line([(76, 14, 41), (80, 14, 41)], DETAIL)
    lectern(s, 110, 0, 40, 28, 52)
    mic(s, 138, 10, 59, BOLD)
