from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A rotary member card file fans its index cards around a central rail, with one card raised to show a portrait.'


def draw(s):
    slab(s, 0, 0, 0, 84, 50, 7, 4)
    cy, cz = 25, 34
    for x0 in (8,):
        sd = side(s, x0, cy, cz)
        sd.plate(circ(0, 0, 24), 3)
        s.face([(x0 - 3, cy - 10, 7), (x0, cy - 10, 7), (x0, cy - 10, cz - 10), (x0 - 3, cy - 10, cz - 10)])
    s.tube([(9, cy, cz), (76, cy, cz)], 1.6)
    for a in (70, 55, 40, 25, 10, -12, -27, -42, -57, -72):
        c = F(s, (13, cy, cz - 2), (1, 0, 0), (0, -sin(radians(a)), cos(radians(a))))
        c.plate(rr(58, 30, 2), .8)
        c.line([(5, 25), (20, 25)], GUIDE)
    up = F(s, (13, cy, cz - 2), (1, 0, 0), (0, 0, 1))
    up = up.at(0, 10)
    up.plate(rr(58, 34, 2), 1, BOLD)
    up.rect(5, 6, 20, 22, 2, DETAIL)
    avatar(up, 15, 12, 16, EDGE)
    up.rules(30, 24, [22, 16, 20], 5.5)
    sd = side(s, 79, cy, cz)
    sd.plate(circ(0, 0, 24), 3)
    sd.circle(0, 0, 18, GUIDE)
    sd.circle(0, 0, 4, EDGE)
    s.face([(79, cy + 10, 7), (79, cy - 10, 7), (79, cy - 10, cz - 20), (79, cy + 10, cz - 20)])
