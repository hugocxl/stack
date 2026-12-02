from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import circle, front, line
from scenes.redraws._s7 import carton

DESCRIPTION = "A roll of packing tape rests on a carton whose seams are taped neatly along the top and down both ends, with a check badge for the packaging standard."


def draw(s):
    f = carton(s, 0, 0, 0, 80, 56, 44)
    s.box(-0.4, 23, 0, .4, 10, 44, .2, DETAIL)
    s.box(80, 23, 0, .4, 10, 44, .2, DETAIL)
    for y in (12, 44):
        s.line([(4, y, 44.02), (76, y, 44.02)], DETAIL)
    # Tape gun on the lid.
    s.ring(60, 30, 44, 12, 12, 7, 4.5)
    s.ellipse(60, 30, 51, 9, 9, DETAIL)
    badge(s, "check", 10, 28, 64, 12)
