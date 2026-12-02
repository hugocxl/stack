from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, lens, loop, rounded, slab, tube, xz, yz

DESCRIPTION = "A magnifier frames the triangular steel bracket under a railed balcony projecting from a brick wall."


def bracket(s, y, ink=EDGE):
    slab(s, xz(0, y, 0), [(0, 40), (0, 70), (40, 70), (36, 66), (5, 66), (5, 45)], 2.5, ink)
    tube(s, [(2, y - 1, 42), (38, y - 1, 68)], 1.4, ink)


def draw(s):
    wall = slab(s, yz(0, 70, 0), rounded(0, 0, 110, 120, 1), 6)
    for row in range(1, 15):
        v = row*8
        draw_on(s, wall, [(1, v), (109, v)], DETAIL)
        for col in range(8 if row % 2 else 7):
            u = (col + 1)*14 - (0 if row % 2 else -7)
            if u < 108:
                draw_on(s, wall, [(u, v - 8), (u, v)], DETAIL)
    bracket(s, -24)
    s.box(0, -36, 70, 46, 92, 5, 1.5)
    for y in range(-32, 54, 10):
        tube(s, [(42, y, 75), (42, y, 100)], .9)
    for k in range(5):
        tube(s, [(4 + 9*k, -32, 75), (4 + 9*k, -32, 100)], .9)
    tube(s, [(2, -32, 100), (42, -32, 100), (42, 54, 100)], 1.6)
    bracket(s, 48, BOLD)
    lens(s, 24, 66, 54, 18, (1, -1.3))
