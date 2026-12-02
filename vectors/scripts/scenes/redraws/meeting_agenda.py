from scenes.redraws._s4 import *

DESCRIPTION = "A tabletop flip chart on its A-frame shows an agenda of three topics, each with its own clock mark."


def draw(s):
    a = 18
    back = plane((0, -2*100*sin(radians(a)), 0), (1, 0, 0), (0, sin(radians(a)), cos(radians(a))))
    s.face([back(0, 0), back(110, 0), back(110, 100), back(0, 100)], EDGE)
    pad = lean(0, 0, 0, a)
    slab(s, pad, squircle(110, 100, 2), 3)
    for k in range(2):
        slab(s, lift(sub(pad, 0, 0), 3 + k*1.2), [(4, 4), (106, 4), (106, 96), (4, 96)], .6)
    top = lift(pad, 5.4)
    rect(s, top, 30, 84, 50, 8, 2, EDGE)
    for k in range(3):
        v = 64 - k*22
        clock_face(s, top, 20, v, 7, (2 + k*3)*30, 0, BOLD if k == 1 else EDGE)
        lines(s, top, 34, v + 3, [56 - k*8, 40], 6, DETAIL)
    for k in range(5):
        u = 15 + k*20
        s.tube([pad(u, 96), pad(u, 104)], 1.4)
