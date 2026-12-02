from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, rounded, slab, xz

DESCRIPTION = "Three campaign banners stand on the steps of a display riser, the same round motif moving from left to right to centre."


def draw(s):
    layouts = ((2, 18, (52, 74)), (1, 86, (10, 34)), (0, 52, (8, 76)))
    for step, motif, rows in layouts:
        y, z = -step*22, step*24
        s.box(-6, y - 22, 0, 116, 22, z + 6, 3)
    for step, motif, rows in layouts:
        y, z = -step*22, step*24 + 6
        s.box(-2, y - 8, z, 108, 5, 3, 1.5)
        face = slab(s, xz(0, y - 4, z + 1), rounded(0, 0, 104, 32, 3), 2.5, EDGE)
        ink = BOLD if step == 0 else EDGE
        draw_on(s, face, circle(motif, 16, 9), ink)
        for start in rows:
            draw_on(s, face, [(start, 20), (start + 20, 20)], EDGE)
            draw_on(s, face, [(start, 13), (start + 14, 13)], DETAIL)
