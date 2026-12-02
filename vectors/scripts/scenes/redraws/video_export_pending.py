from math import cos, radians, sin

from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, Frame, arrow2, front, hatch

DESCRIPTION = "A film clapperboard with its striped clapper raised shows an outward export arrow on its slate and carries a clock badge."


def draw(s):
    slate = front(s, 0, 0, 0)
    slate.plate([(0, 0), (130, 0), (130, 80), (0, 80)], 6)
    bar = front(s, 0, 0, 80)
    bar.plate([(0, 0), (130, 0), (130, 12), (0, 12)], 6)
    for k in range(6):
        bar.loop([(6 + k*22, 0), (16 + k*22, 0), (24 + k*22, 12), (14 + k*22, 12)], DETAIL)
    arm = Frame(s, (0, 0, 92), (cos(radians(18)), 0, sin(radians(18))), (-sin(radians(18)), 0, cos(radians(18))))
    arm.plate([(0, 0), (130, 0), (130, 12), (0, 12)], 6)
    for k in range(6):
        arm.loop([(6 + k*22, 0), (16 + k*22, 0), (24 + k*22, 12), (14 + k*22, 12)], DETAIL)
    for v in (56, 32):
        slate.line([(6, v), (124, v)], DETAIL)
    slate.line([(64, 56), (64, 6)], DETAIL)
    arrow2(slate, [(12, 68), (108, 68)], BOLD, 6)
    slate.rules(8, 46, [44, 32], 7, GUIDE)
    slate.rules(72, 46, [44, 32], 7, GUIDE)
    badge(s, "clock", 128, 6, 14, 12)
