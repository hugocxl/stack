from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, draw_on, loop, rounded, tube, xy

DESCRIPTION = "An exploded three-layer system model: plates stacked on corner posts, each carrying its own blocks, the middle service block bold."


def draw(s):
    W, D = 110, 80
    for x, y in ((4, 4), (W - 4, 4), (4, D - 4)):
        s.line([(x, y, 0), (x, y, 96)], GUIDE, dashed=True)
    layers = (
        (0, [(10, 10, 20, 20, 8), (40, 10, 20, 20, 8), (70, 10, 30, 20, 12), (10, 44, 40, 26, 6), (62, 44, 38, 26, 6)]),
        (46, [(14, 16, 26, 22, 10), (50, 16, 46, 48, 14), (14, 46, 26, 22, 10)]),
        (92, [(12, 14, 86, 14, 5), (12, 34, 40, 32, 5), (58, 34, 40, 32, 5)]),
    )
    for z, blocks in layers:
        s.box(0, 0, z, W, D, 4, 4)
        draw_on(s, xy(0, 0, z + 4), loop(rounded(4, 4, W - 8, D - 8, 2)), DETAIL)
        for u, v, w, d, h in blocks:
            focal = z == 46 and w == 46
            s.box(u, v, z + 4, w, d, h, 2.5, BOLD if focal else EDGE)
            if h >= 8:
                for k in range(3):
                    s.line([(u + 4 + 4*k, v + d, z + 4 + h*.4), (u + 4 + 4*k, v + d, z + 4 + h*.7)], DETAIL)
    for x, y in ((W - 4, D - 4),):
        s.line([(x, y, 4), (x, y, 96)], GUIDE, dashed=True)
