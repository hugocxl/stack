from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import circle, front, ground, line, plate, rrect, side

DESCRIPTION = "A coin drops into the slot of a wooden donation box with a heart plaque and tier ribbon, a refresh badge marking the recurring gift."


def heart(s, plane, u, v, k, ink):
    from math import cos, radians, sin
    pts = [(u + k*16*sin(radians(a))**3/16, v + k*(13*cos(radians(a)) - 5*cos(radians(2*a)) - 2*cos(radians(3*a))
            - cos(radians(4*a)))/16) for a in range(0, 361, 10)]
    line(s, plane, pts, ink)


def draw(s):
    s.box(0, 0, 0, 84, 60, 6, 3, DETAIL)
    s.box(4, 4, 6, 76, 52, 52, 3)
    s.box(0, 0, 58, 84, 60, 6, 3)
    top = ground(0, 60, 64)
    rrect(s, top, 28, 26, 28, 6, 3, EDGE)
    # Coin half way into the slot, standing on the x-z plane.
    coin = front(42, 31, 64)
    from geometry import oval
    s.face([coin.at(a, b) for a, b in oval(0, 6, 10, 10, -20, 200, 36)], BOLD)
    circle(s, coin, 0, 6, 6.5, DETAIL, -10, 190)
    f = front(4, 56, 6)
    plate(s, f, 18, 14, 40, 32, 1.4, 3)
    heart(s, f.lift(.1), 38, 31, 9, BOLD)
    for x in (12, 72):
        s.line([(x, 56, 6), (x, 56, 58)], DETAIL)
    sd = side(80, 56, 6)
    for v in (14, 26, 38):
        line(s, sd, [(4, v), (48, v)], DETAIL)
    # A tier ribbon hanging from the lid edge.
    s.face([(64, 60.5, 58), (72, 60.5, 58), (72, 60.5, 36), (68, 60.5, 40), (64, 60.5, 36)], EDGE)
    badge(s, "refresh", 88, 40, 72, 12)
