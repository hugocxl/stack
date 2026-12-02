from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import line
from scenes.redraws._s7 import carton, roller_conveyor

DESCRIPTION = "A returned carton rides a roller conveyor back in through a strip-curtained intake door, a bold ground arrow showing the inbound direction."


def draw(s):
    # Wall with the intake opening and strip curtain.
    s.box(0, -10, 0, 8, 90, 80, 1)
    s.face([(8, 10, 0), (8, 64, 0), (8, 64, 54), (8, 10, 54)], DETAIL)
    for y in range(14, 62, 8):
        s.line([(8.1, y, 52), (8.1, y, 22)], DETAIL)
    bed = roller_conveyor(s, 8, 130, 14, 46)
    f = carton(s, 60, 16, bed, 46, 40, 32, BOLD)
    line(s, f, [(26, 4), (40, 4), (40, 14), (26, 14), (26, 4)], DETAIL)
    arrow(s, [(126, 76, 0), (40, 76, 0)], BOLD, head=8)
