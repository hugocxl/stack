from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import desk_pad, line, rows

DESCRIPTION = "A partly written page on a spiral desk pad has a bold curved return arrow beneath its last line."


def written_draft(s):
    """The spiral pad with its partly written page; returns a mapping (u, v) -> point on it."""
    page = desk_pad(s)
    line(s, page, [(10, 80), (46, 80)], EDGE)
    rows(s, page, 10, 68, (64, 58, 66, 38), 9)
    return page


def draw(s):
    page = written_draft(s)
    arc = [(46 + 14*cos(radians(a)), 30 + 10*sin(radians(a))) for a in range(0, -181, -10)]
    line(s, page, [(60, 40)] + arc, BOLD)
    tip = arc[-1]
    line(s, page, [(tip[0] - 3.5, tip[1] - 3.5), tip, (tip[0] + 3.5, tip[1] - 3.5)], BOLD)
