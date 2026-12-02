from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, ring_plate, rounded, slab, tube, xz, yz

DESCRIPTION = "A multi-pin plug slides into its matching socket, the two-level pin pattern lining up, with a check badge."


def draw(s):
    s.box(0, 0, 0, 40, 60, 50, 3)
    sock = slab(s, yz(40, 54, 6), rounded(0, 0, 48, 38, 4), -.2)
    pattern = [1, 0, 1, 1, 0, 1, 0]
    for k, high in enumerate(pattern):
        draw_on(s, sock, loop(rounded(5 + k*5.6, 12 + (12 if high else 0), 3, 6, 1)), DETAIL)
    tube(s, [(110, 30, 25), (160, 30, 25)], 4)
    s.box(76, 6, 6, 36, 48, 38, 4)
    for k, high in enumerate(pattern):
        y = 49 - 5 - k*5.6 + 1.5
        z = 6 + 12 + (12 if high else 0) + 3
        tube(s, [(56, y, z), (76, y, z)], 1.2, BOLD)
    face = yz(112, 54, 6)
    for k in range(5):
        draw_on(s, face, [(8 + 8*k, 8), (8 + 8*k, 30)], DETAIL)
    badge(s, "check", 30, 64, 64, 9)
