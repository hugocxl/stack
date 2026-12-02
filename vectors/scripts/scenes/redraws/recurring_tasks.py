from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import desk_pad, line, rows, rrect

DESCRIPTION = "A spiral task pad holds a three-item checklist with the first item ticked, a recurrence badge standing at its upper corner."


def draw(s):
    page = desk_pad(s)
    line(s, page, [(10, 80), (40, 80)], EDGE)
    for i, v in enumerate((62, 42, 22)):
        rrect(s, page, 10, v - 5, 10, 10, 2, BOLD if i == 0 else EDGE)
        if i == 0:
            line(s, page, [(12, v), (14.5, v - 2.5), (18.5, v + 3)], BOLD)
        rows(s, page, 26, v + 2, (42, 26), 5)
    p = page.at(82, 88, 2)
    badge(s, "refresh", p[0], p[1], p[2], 12)
