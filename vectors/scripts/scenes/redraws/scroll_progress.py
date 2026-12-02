from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rows, rrect
from scenes.redraws._s7 import monitor

DESCRIPTION = "A desktop monitor shows a long article with a scroll track along its right edge, the bold thumb raised partway down."


def draw(s):
    screen = monitor(s, 116, 78)
    line(s, screen, [(10, 58), (50, 58)], EDGE)
    rrect(s, screen, 10, 32, 40, 20, 1.5, DETAIL)
    line(s, screen, [(14, 36), (24, 46), (32, 40), (46, 48)], DETAIL)
    rows(s, screen, 58, 56, (32, 28, 34, 24, 30, 26, 32), 6.5)
    rows(s, screen, 10, 24, (40, 34, 38), 6.5)
    rrect(s, screen, 98, 4, 6, 60, 3, DETAIL)
    p = screen.at(99, 30)
    s.box(p[0], p[1] - .5, p[2], 4, 3, 16, 2, BOLD)
