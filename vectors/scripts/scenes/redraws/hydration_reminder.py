from scenes.redraws._s4 import *

DESCRIPTION = "A tall graduated water bottle shows its current water line well below the next bold intake mark."


def draw(s):
    x, y = 0, 0
    r, h = 22, 104
    turned(s, [(r*.9, 0), (r, 3), (r, h - 16), (r*.72, h - 5), (r*.5, h)], x, y, 0, steps=3)
    s.disk(x, y, h, r*.56, r*.56, 12)
    s.tube([(x - 4, y + r*.56, h + 8), (x - 4, y + r*.56 + 12, h + 10), (x - 4, y + r*.56 + 12, h + 22), (x - 4, y + 2, h + 22),
            (x - 4, y + 2, h + 13)], 2.2)
    for k in range(1, 9):
        zz = k*h*.1
        span = 22 if k % 2 == 0 else 12
        s.line([(x + r*cos(radians(a)), y + r*sin(radians(a)), zz) for a in range(45 - span, 46 + span, 4)],
               BOLD if k == 6 else DETAIL)
    s.line([(x + a, y + b, h*.38) for a, b in oval(0, 0, r, r, -45, 135, 30)], EDGE)
    s.line([(x + r*cos(radians(45)), y + r*sin(radians(45)), h*.4), (x + r*cos(radians(45)), y + r*sin(radians(45)), h*.58)],
           GUIDE, dashed=True)
