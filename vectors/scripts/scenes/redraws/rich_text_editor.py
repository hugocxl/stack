from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, line, rows, rrect
from scenes.redraws._s7 import monitor

DESCRIPTION = "A desktop monitor shows a word processor with a formatting toolbar of bold, slanted and bulleted buttons above its text and insertion caret, a keyboard in front."


def draw(s):
    screen = monitor(s, 116, 78)
    rrect(s, screen, 6, 54, 96, 10, 2, EDGE)
    rrect(s, screen, 9, 56, 7, 6, 1, BOLD)
    line(s, screen, [(11, 57), (11, 61), (13.5, 61), (13.5, 59), (11, 59)], BOLD)
    rrect(s, screen, 19, 56, 7, 6, 1, DETAIL)
    line(s, screen, [(21, 57), (24, 61)], EDGE)
    rrect(s, screen, 29, 56, 7, 6, 1, DETAIL)
    for v in (60, 58):
        circle(s, screen, 31, v, .4, EDGE)
        line(s, screen, [(32.5, v), (34.5, v)], EDGE)
    rows(s, screen, 12, 44, (80, 72, 84, 60), 8)
    line(s, screen, [(12, 10), (52, 10)], DETAIL)
    line(s, screen, [(54, 7), (54, 13)], BOLD)
    s.box(4, 30, 0, 108, 30, 3, 3)
    for r in range(3):
        for c in range(12):
            s.box(9 + c*8.4, 36 + r*7.5, 3, 6.4, 5.4, 1.6, 1, DETAIL)
