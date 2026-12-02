from geometry import BOLD, DETAIL
from scenes.redraws._s6 import circle, envelope

DESCRIPTION = "An invoice envelope with an address window lies on a second one, a bold clock stamped in its corner."


def draw(s):
    envelope(s, 10, -12, 0, 96, 60)
    e = envelope(s, 0, 0, 2.6, 96, 60)
    e.box(10, 30, 40, 16, 2, DETAIL)
    e.rows(14, 41, (26, 20), 5)
    e.loop([(80 + a, 16 + b) for a, b in circle(9)], BOLD)
    e.glyph("clock", 80, 16, 7, BOLD)
