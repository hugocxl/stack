from math import cos, radians, sin

from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, Frame, front, ring_plate

DESCRIPTION = "An open software carton with a code mark on its side holds an install disc half lifted out of it, and carries a pause badge."


def software_package(s, lift=34, disc_ink=EDGE):
    W, D, H = 90, 50, 56
    s.box(0, 0, 0, W, D, H, 1.5)
    back = Frame(s, (0, 0, H), (1, 0, 0), (0, -sin(radians(30)), cos(radians(30))))
    back.plate([(0, 0), (W, 0), (W, 26), (0, 26)], 1.2)
    disc = front(s, W/2, D/2, H - 40 + lift)
    from geometry import oval
    disc.plate(oval(0, 0, 32, 32, 0, 360, 60)[:-1], 1.5, disc_ink)
    disc.circle(0, 0, 10, DETAIL)
    disc.circle(0, 0, 4, EDGE)
    disc.circle(0, 0, 24, GUIDE)
    s.box(0, D - 4, H - 30, W, 4, 30, .5)
    fr = Frame(s, (0, D, H), (1, 0, 0), (0, sin(radians(35)), cos(radians(35))))
    fr.plate([(0, 0), (W, 0), (W, 22), (0, 22)], 1.2)
    side = Frame(s, (W, D, H), (0, -1, 0), (sin(radians(40)), 0, cos(radians(40))))
    side.plate([(0, 0), (D, 0), (D, 18), (0, 18)], 1.2)
    f = front(s, 0, D, 0)
    f.line([(30, 30), (22, 22), (30, 14)], EDGE)
    f.line([(48, 32), (42, 12)], EDGE)
    f.line([(60, 30), (68, 22), (60, 14)], EDGE)
    f.rect(8, 4, 26, 4, 1.5, DETAIL)
    return f


def draw(s):
    software_package(s)
    badge(s, "pause", 100, 56, 60, 13)
