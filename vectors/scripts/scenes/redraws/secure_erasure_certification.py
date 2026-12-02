from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import circle, ground, line

DESCRIPTION = "An opened hard drive shows its platter scored through by a bold erasure stroke beside the actuator arm, with a check badge certifying the wipe."


def draw(s):
    s.box(0, 0, 0, 80, 110, 12, 4)
    s.face([(4, 4, 12), (76, 4, 12), (76, 106, 12), (4, 106, 12)], DETAIL)
    top = ground(0, 110, 12)
    s.disk(40, 40, 12, 32, 32, 2.5)
    s.ellipse(40, 40, 14.5, 22, 22, DETAIL)
    s.disk(40, 40, 14.5, 6, 6, 2)
    s.line([(18, 64, 14.6), (64, 18, 14.6)], BOLD)
    s.disk(64, 86, 12, 7, 7, 5)
    s.box(46, 58, 17, 4, 30, 2, 1)
    s.line([(48, 58, 19), (48, 50, 19)], EDGE)
    for x, y in ((8, 8), (72, 8), (8, 102), (72, 102)):
        s.ellipse(x, y, 12.02, 2, 2, DETAIL)
    line(s, top, [(10, 10), (30, 10)], DETAIL)
    badge(s, "check", 90, 30, 30, 12)
