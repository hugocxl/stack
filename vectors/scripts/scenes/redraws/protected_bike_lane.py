from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, slab, turned

DESCRIPTION = "A street section shows a bike lane separated from traffic by a curb and a row of bollards, the bike symbol in bold."


def draw(s):
    road = slab(s, 0, 0, 0, 180, 110, 3)
    for i in range(6):
        road.line([(8 + i*30, 22), (22 + i*30, 22)], DETAIL)
    road.line([(0, 52), (180, 52)], DETAIL)
    block(s, 0, 54, 3, 180, 8, 3)
    for i in range(6):
        turned(s, [(3.4, 0), (3.4, 18), (2.4, 20), (.1, 21)], 12 + i*31, 58, 6)
    lane = road.at(0, 62)
    lane.line([(0, 40), (180, 40)], EDGE)
    for cx in (70, 96):
        lane.oval(cx, 18, 7, 7, BOLD)
    lane.line([(70, 18), (80, 18), (88, 28), (96, 18)], BOLD)
    lane.line([(80, 18), (76, 28), (90, 28)], BOLD)
    lane.line([(118, 18), (146, 18)], BOLD)
    lane.line([(140, 12), (146, 18), (140, 24)], BOLD)
    block(s, 0, 102, 3, 180, 8, 5)
