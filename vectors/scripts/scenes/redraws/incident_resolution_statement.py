from scenes.redraws._s4 import *

DESCRIPTION = "A clipboard holds an incident statement headed by a small warning triangle and signed off with a bold check."


def draw(s):
    page = clipboard(s, 0, 0, 0, 100, 128)
    loop(s, page, [(8, 98), (20, 98), (14, 108)], EDGE)
    lines(s, page, 26, 104, [40, 28], 6, EDGE)
    lines(s, page, 8, 84, [72, 66, 74, 50], 7)
    lines(s, page, 8, 50, [70, 58, 40], 7)
    s.line([page(8, 14), page(50, 14)], DETAIL)
    mark(s, page, "check", 70, 20, 10, BOLD)
