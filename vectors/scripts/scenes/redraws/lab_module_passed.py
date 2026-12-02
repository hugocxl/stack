from scenes.redraws._s4 import *

DESCRIPTION = "A laboratory microscope holds a prepared slide on its stage, the exercise passed with a check badge."


def draw(s):
    s.box(0, 0, 0, 70, 90, 10, 6)
    s.box(10, 6, 10, 24, 22, 92, 6)
    s.box(4, 30, 40, 64, 46, 6, 3)
    st = G(4, 76, 46)
    s.box(16, 42, 46, 40, 16, 1.2, .5, BOLD)
    circle(s, G(16, 58, 47.2), 20, 8, 4, DETAIL)
    s.box(30, 8, 102, 26, 46, 16, 6)
    turned(s, [(7, 0), (6, 10), (4, 16)], 44, 48, 82, steps=2)
    s.tube([(44, 48, 84), (44, 48, 66)], 3.4)
    s.tube([(44, 18, 118), (44, 4, 146)], 5)
    s.disk(44, 2, 146, 6, 6, 6)
    for z, rr in ((60, 9), (30, 6)):
        side = R(34, 22, z)
        slab(s, side, oval(-7, 0, rr, rr, count=40)[:-1], 4)
    badge(s, "check", 86, 92, 24, 13)
