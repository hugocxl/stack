from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, rounded, slab, xz, yz

DESCRIPTION = "A two-shelf media bookcase keeps each format in its own bay: standing books above, record sleeves and a stack of tape cases below, one book pulled forward."


def draw(s):
    W, D, H = 120, 34, 110
    slab(s, xz(0, 0, 0), rounded(0, 0, W, H, 1), 3)
    s.box(0, 0, 0, 4, D, H, 1)
    for z in (0, 52):
        s.box(0, 0, z, W, D, 4, 1)
    for x, h in ((8, 38), (17, 42), (26, 36), (35, 44), (56, 40), (65, 34)):
        s.box(x, 4, 56, 8, 26, h, 1)
        draw_on(s, xz(x, 30, 56), [(2, h - 7), (6, h - 7)], DETAIL)
    s.box(44, 12, 56, 10, 26, 44, 1, BOLD)
    for k in range(6):
        face = slab(s, yz(8 + k*5, 30, 4), rounded(0, 0, 26, 36, 1), 1.2)
    draw_on(s, face, circle(13, 18, 10, n=40), DETAIL)
    draw_on(s, face, circle(13, 18, 2.6, n=16), EDGE)
    for k in range(6):
        s.box(66, 6, 4 + k*7, 40, 24, 6, 1.5)
        draw_on(s, xz(66, 30, 4 + k*7), [(4, 3), (18, 3)], DETAIL)
    s.box(0, 0, H - 4, W, D, 4, 1)
    s.box(W - 4, 0, 0, 4, D, H, 1)
