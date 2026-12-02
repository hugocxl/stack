from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, draw_on, loop, rounded, slab, xy, xz

DESCRIPTION = "A long document case rests on a plinth under a clear protective dust cover, one archive tab standing out of the case."


def draw(s):
    W, D = 140, 56
    s.box(0, 0, 0, W, D, 16, 2)
    draw_on(s, xz(0, D, 0), [(8, 8), (W - 8, 8)], DETAIL)
    s.box(14, 12, 16, 112, 32, 10, 3)
    lid = xy(14, 12, 26)
    draw_on(s, lid, loop(rounded(4, 4, 104, 24, 2)), DETAIL)
    for u in (30, 80):
        draw_on(s, lid, [(u, 4), (u, 28)], DETAIL)
    slab(s, xz(88, 30, 26), [(0, 0), (16, 0), (16, 10), (12, 14), (0, 14)], 1, BOLD)
    g, top = 4, 70
    corners = [(g, g), (W - g, g), (W - g, D - g), (g, D - g)]
    s.line([(x, y, top) for x, y in corners + corners[:1]], EDGE)
    for x, y in corners[1:]:
        s.line([(x, y, 16), (x, y, top)], EDGE)
    s.line([(g, g, 16), (g, g, top)], GUIDE)
    for k in range(3):
        s.line([(W - g - 10 - 6*k, D - g, top - 6 - 6*k), (W - g - 26 - 6*k, D - g, top - 22 - 6*k)], GUIDE)
