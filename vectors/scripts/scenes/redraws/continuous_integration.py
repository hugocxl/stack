from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, arrow, badge, blk, leg, rod_y, slab, top

DESCRIPTION = "Parcels ride a looping conveyor through a test gate and come back around, a check badge on the gate."


def stadium(r, L, n=18):
    pts = [(L + r*cos(radians(a)), r*sin(radians(a))) for a in range(-90, 91, 180//n)]
    pts += [(r*cos(radians(a)), r*sin(radians(a))) for a in range(90, 271, 180//n)]
    return pts


def draw(s):
    at = top(20, 30, 10)
    outer, inner = stadium(30, 80), stadium(14, 80)
    s.face([at(u, v) for u, v in outer], EDGE, openings=[[at(u, v) for u, v in inner]])
    s.solid([(20 + u, 30 + v) for u, v in outer], 6, 4)
    s.face([at(u, v) for u, v in outer], EDGE, openings=[[at(u, v) for u, v in inner]])
    for (u, v) in ((0, -22), (40, 22), (80, 22)):
        x, y = 20 + u, 30 + v
        blk(s, x - 6, y - 5, 10, 12, 10, 10, 1)
    arrow(s, [(60, 8, 10.1), (84, 8, 10.1)], DETAIL, 4)
    for y in (-2, 62):
        leg(s, 60, y, 10, 44, 2)
    rod_y(s, -4, 64, 60, 44, 2.4, BOLD)
    blk(s, 54, 46, 32, 12, 8, 8, 1.5, BOLD)
    badge(s, "check", 60, 66, 54, 10)
