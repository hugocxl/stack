from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, top, turned

DESCRIPTION = "A slatted wooden compost bin holds a heaped mound of leaves, a garden fork leaning against its side."


def draw(s):
    W, D, H = 80, 64, 34
    for x, y in ((0, 0), (W - 4, 0), (0, D - 4)):
        blk(s, x, y, 0, 4, 4, H + 4, .5)
    for k in range(4):
        z = 3 + k*8
        s.box(4, 0, z, W - 8, 2, 6, .5)
        s.box(0, 4, z, 2, D - 8, 6, .5)
    turned(s, [(28, 0), (26, 10), (20, 20), (10, 27), (.2, 29)], W/2, D/2, 4)
    for u, v in ((30, 24), (46, 30), (38, 40), (52, 22), (26, 38)):
        s.line([(u, v, 26), (u + 4, v + 1, 26.5)], DETAIL)
    for k in range(4):
        z = 3 + k*8
        s.box(4, D - 2, z, W - 8, 2, 6, .5, EDGE)
        s.box(W - 2, 4, z, 2, D - 8, 6, .5, EDGE)
    blk(s, W - 4, D - 4, 0, 4, 4, H + 4, .5)
    s.tube([(W + 4, 20, 0), (W + 4, 30, 64)], 1.4, BOLD)
    for d in (-4, 0, 4):
        s.line([(W + 4, 20 + d, 0), (W + 4, 20 + d, 12)], BOLD)
    s.line([(W + 4, 16, 12), (W + 4, 24, 12)], BOLD)
