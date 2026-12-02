from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, circle, panel

DESCRIPTION = "A building permit placard stands on a site stake, a house plan printed on it and a bold check stamped below."


def draw(s):
    block(s, 30, -2, 0, 8, 6, 104)
    f = panel(s, 0, 4, 40, 68, 60, 2.4, 2)
    f.loop([(10, 34), (10, 50), (22, 58), (34, 50), (34, 34)], EDGE)
    f.line([(19, 34), (19, 42), (25, 42), (25, 34)], DETAIL)
    f.rows(42, 52, (18, 14, 18, 10), 5)
    f.rows(8, 24, (52, 40), 5)
    f.loop([(52 + a, 14 + b) for a, b in circle(7)], BOLD)
    f.glyph("check", 52, 14, 5, BOLD)
