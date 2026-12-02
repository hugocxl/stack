from math import cos, radians, sin
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import Face, block, front, side

DESCRIPTION = "Three generations of a speaker climb a stepped plinth: a boxy cabinet, a slim tower and a bold cylindrical smart speaker."


def draw(s):
    for i, h in enumerate((8, 16, 24)):
        b = block(s, i*58, 0, 0, 58, 60, h)
        front(s, i*58, 60, 0).line([(22, h/2), (36, h/2)], DETAIL)
        del b
    block(s, 8, 14, 8, 42, 32, 52, 1)
    f = front(s, 8, 46, 8)
    f.oval(21, 16, 11, 11, EDGE)
    f.oval(21, 16, 4, 4, DETAIL)
    f.oval(21, 39, 5, 5, EDGE)
    f.box(30, 4, 8, 3, 1.5, DETAIL)
    side(s, 50, 46, 8).box(4, 4, 24, 44, 0, DETAIL)
    block(s, 74, 20, 16, 26, 22, 70, 6)
    g = front(s, 74, 42, 16)
    for k, r in enumerate((8, 6, 4)):
        g.oval(13, 14 + k*18, r, r, EDGE)
    x, y, z = 145, 30, 24
    s.disk(x, y, z, 17, 17, 62, BOLD)
    t = Face(s, (x, y, z + 62))
    t.oval(0, 0, 12, 12, BOLD)
    t.oval(0, 0, 4, 4, DETAIL)
    for j in range(9):
        for a in range(-30, 131, 16):
            q = a + (8 if j % 2 else 0)
            s.line([(x + 17.05*cos(radians(q)), y + 17.05*sin(radians(q)), z + 8 + j*5.5),
                    (x + 17.05*cos(radians(q + 2)), y + 17.05*sin(radians(q + 2)), z + 8 + j*5.5)], DETAIL)
