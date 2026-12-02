from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, front, lines, rr, seg, side

DESCRIPTION = "A thick course catalogue stands upright with a mortarboard on its cover and coloured subject tabs along its edge."


def mortarboard(s, at, u, v, k=1, ink=EDGE):
    seg(s, at, [(u - 14*k, v), (u, v + 6*k), (u + 14*k, v), (u, v - 6*k), (u - 14*k, v)], ink)
    seg(s, at, [(u - 8*k, v - 3.5*k), (u - 8*k, v - 11*k), (u + 8*k, v - 11*k), (u + 8*k, v - 3.5*k)], ink)
    seg(s, at, [(u + 11*k, v - 1*k), (u + 11*k, v - 10*k)], ink)


def draw(s):
    blk(s, 0, 0, 0, 70, 22, 96, 2)
    cover = front(0, 22, 0)
    rr(s, cover, 6, 6, 58, 84, 2, DETAIL)
    mortarboard(s, cover, 35, 64, 1, BOLD)
    lines(s, cover, 14, 36, (42, 34, 38), 7, EDGE)
    for k in range(4):
        z = 14 + k*20
        ink = BOLD if k == 1 else EDGE
        blk(s, 70, 4 + (k % 2)*6, z, 6, 6, 12, 1, ink)
    pages = side(70, 21, 0)
    for v in range(4, 94, 6):
        seg(s, pages, [(1, v), (16, v)], DETAIL)
