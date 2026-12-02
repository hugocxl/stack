from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, ring_plate, slab, xy

DESCRIPTION = "A heavy cut key lies on its split ring, a clock badge standing at the outer edge of its round bow."


def draw(s):
    ring_plate(s, xy(0, 0, 2), circle(-30, 40, 20, n=60), circle(-30, 40, 16.5, n=60), 2)
    bow = ring_plate(s, xy(0, 0, 6), circle(0, 40, 22, n=72), circle(0, 40, 9, n=40), 6, EDGE)
    for r in (13, 18):
        draw_on(s, bow, circle(0, 40, r, n=60), DETAIL)
    blade = [(20, 34), (92, 34), (96, 38), (96, 46), (88, 46), (86, 50), (80, 50), (78, 46), (72, 46),
             (70, 52), (64, 52), (62, 46), (20, 46)]
    face = slab(s, xy(0, 0, 6), blade, 6, BOLD)
    draw_on(s, face, [(26, 40), (90, 40)], DETAIL)
    s.box(16, 30, 0, 8, 20, 7, 2)
    badge(s, "clock", 2, 70, 24, 11)
