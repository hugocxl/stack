from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, seg, top, turned
from scenes.redraws.car_park_height_limit import car

DESCRIPTION = "A car waits in a curbside bay beside a tall map pin that marks the carpool meeting point."


def draw(s):
    road = top(-14, -8, 0)
    s.face([road(0, 0), road(118, 0), road(118, 62), road(0, 62)], DETAIL)
    blk(s, -14, -24, 0, 118, 16, 3, 1)
    for u in (0, 92):
        seg(s, road, [(u + 6, 4), (u + 6, 30)], DETAIL)
    for u in range(10, 110, 22):
        seg(s, road, [(u, 52), (u + 11, 52)], DETAIL)
    car(s)
    turned(s, [(.2, 0), (2.5, 6), (6, 16), (9.5, 26), (11, 33), (10, 39), (6.5, 44), (.2, 46)], 90, -16, 3, BOLD)
    s.ellipse(90, -16, 3, 3.5, 3.5, DETAIL)
