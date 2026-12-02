from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, slab, smooth, sphere, xz

DESCRIPTION = "A ball waits on the long flat stretch of a track profile just before it curves up a steep incline, a clock badge above the bend."


def draw(s):
    s.box(-6, -10, 0, 156, 30, 4, 3)
    curve = smooth([(86, 20), (100, 22), (114, 34), (124, 54), (130, 78)], 4)
    top = [(0, 20)] + curve
    outline = [(0, 0), (140, 0), (140, 78)] + top[::-1]
    back = slab(s, xz(0, 0, 4), outline, 4)
    for k in range(1, 7):
        draw_on(s, back, [(k*20, 3), (k*20, 8)], DETAIL)
    front = slab(s, xz(0, 12, 4), outline, 4)
    draw_on(s, front, top, BOLD)
    sphere(s, 72, 6, 30, 6.5, BOLD)
    badge(s, "clock", 98, 20, 64, 10)
