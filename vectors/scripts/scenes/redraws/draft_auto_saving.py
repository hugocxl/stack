from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import desk_pad, line, rows

DESCRIPTION = "A partly written page on a spiral desk pad ends at a caret, with a refresh badge standing at its upper corner."


def draw(s):
    page = desk_pad(s)
    line(s, page, [(10, 78), (46, 78)], EDGE)
    rows(s, page, 10, 66, (64, 58, 66, 40), 9)
    line(s, page, [(52, 41), (52, 35)], BOLD)
    p = page.at(84, 88, 2)
    badge(s, "refresh", p[0], p[1], p[2], 12)
