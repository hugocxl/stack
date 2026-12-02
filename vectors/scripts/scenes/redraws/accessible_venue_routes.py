from scenes.redraws._kit import arrow
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, slab, rounded, tube, xz

DESCRIPTION = "A gently sloped, railed ramp runs beside a flight of steps, both reaching the same raised threshold of a doorway."

H = 24


def draw(s):
    slab(s, xz(0, -40, H), [(0, 0), (34, 0), (34, 46), (0, 46)], 4)
    s.box(0, -40, 0, 40, 40, H, 2)
    for k in range(4):
        s.box(0, 0 + 10*k, 0, 40, 10, H - 6*(k + 1), 1)
    s.face([(40, -40, H), (40, 0, H), (120, 0, 0), (120, -40, 0)], EDGE)
    s.face([(40, 0, H), (120, 0, 0), (40, 0, 0)], EDGE)
    for x in range(52, 120, 14):
        z = H*(120 - x)/80
        tube(s, [(x, 0, z), (x, 0, z + 18)], .9)
    tube(s, [(44, 0, H + 18), (120, 0, 18)], 1.4)
    arrow(s, [(112, -20, 2.6), (54, -20, H*(120 - 54)/80 + .4)], BOLD, 7)
