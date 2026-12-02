from scenes.redraws._s4 import *

DESCRIPTION = "A stack of lot-marked collars sits on a spindle above the parent batch sample jar they were drawn from."


def draw(s):
    s.box(-34, -34, 0, 68, 68, 6, 4)
    turned(s, [(22, 6), (24, 10), (24, 54), (18, 60), (18, 64)], 0, 0, 0, steps=3)
    s.disk(0, 0, 64, 20, 20, 8)
    rect(s, F(-16, 17, 20), 0, 0, 32, 20, 2, DETAIL) if False else None
    s.line([(24*cos(radians(a)), 24*sin(radians(a)), 30) for a in range(-45, 136, 5)], DETAIL)
    s.tube([(0, 0, 72), (0, 0, 140)], 2)
    for k in range(5):
        z = 80 + k*11
        ink = BOLD if k == 0 else EDGE
        s.ring(0, 0, z, 16, 16, 7, 9, ink)
        for b in (20, 60, 100):
            s.line([(16*cos(radians(b)), 16*sin(radians(b)), z + 1.5), (16*cos(radians(b)), 16*sin(radians(b)), z + 5.5)], DETAIL)
    s.disk(0, 0, 140, 4, 4, 3)
