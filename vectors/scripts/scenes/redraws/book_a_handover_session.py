from scenes.redraws._s0 import BOLD, DETAIL, EDGE, arc, draw_on, loop, plane, rods, rounded, slab

DESCRIPTION = "A bent handoff arrow sits inside the selected date of a ring-bound tent calendar."

W, H = 100, 80
TILT = (0, -.34, .94)


def draw(s):
    top = (0, 30 - .34*H, .94*H)
    s.face([(0, -34, 0), (W, -34, 0), (W, top[1], top[2]), (0, top[1], top[2])], EDGE)
    page = slab(s, plane((0, 30, 0), (1, 0, 0), TILT), rounded(0, 0, W, H, 4), 3)
    draw_on(s, page, [(6, H - 16), (W - 6, H - 16)], DETAIL)
    for row in range(3):
        for col in range(4):
            u, v = 10 + col*22, 8 + row*18
            if (col, row) == (2, 1):
                continue
            draw_on(s, page, loop(rounded(u, v, 15, 12, 2)), DETAIL)
    draw_on(s, page, loop(rounded(51, 23, 23, 18, 2.5)), BOLD)
    draw_on(s, page, [(56, 37), (56, 29), (68, 29)], BOLD)
    draw_on(s, page, [(64, 33), (68, 29), (64, 25)], BOLD)
    ridge_y, ridge_z = top[1], top[2]
    rings = []
    for x in (24, 76):
        rings.append([(x, ridge_y + y, ridge_z + z) for y, z in arc(0, 0, 6, 200, 520, 30)])
    rods(s, rings, 1.3)
