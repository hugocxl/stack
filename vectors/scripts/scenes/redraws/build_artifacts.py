from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, leaning, loop, rounded, slab, turned, xy, xz

DESCRIPTION = "An open transit case with a foam bed holds a finished machined part beside its manifest slip, the lid standing open behind."


def draw(s):
    W, D = 120, 80
    lid = slab(s, leaning(0, 0, 24, .08), rounded(0, 0, W, 60, 4), 6)
    for k in range(4):
        draw_on(s, lid, [(10, 12 + 12*k), (W - 10, 12 + 12*k)], DETAIL)
    s.box(0, 0, 0, W, D, 24, 4)
    bed = xy(0, 0, 24)
    draw_on(s, bed, loop(rounded(5, 5, W - 10, D - 10, 3)), EDGE)
    draw_on(s, bed, loop(rounded(14, 14, 52, 52, 4)), DETAIL)
    turned(s, [(20, 0), (20, 8), (12, 10), (12, 22), (16, 24), (16, 28)], 40, 40, 20, BOLD, steps=3)
    s.ellipse(40, 40, 48, 8, 8, BOLD)
    s.box(76, 14, 24, 32, 50, 1.2, 1)
    slip = xy(76, 14, 25.2)
    for k in range(6):
        draw_on(s, slip, [(5, 8 + 6*k), (5 + (22 if k % 2 else 15), 8 + 6*k)], DETAIL)
    draw_on(s, slip, loop(rounded(18, 42, 9, 5, 1)), EDGE)
    front = xz(0, D, 0)
    for u in (20, 92):
        draw_on(s, front, loop(rounded(u, 14, 10, 6, 2)), EDGE)
