from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, rounded, xy

DESCRIPTION = "An estimate lies in an open bid folder, its boxed due-date row bold beside a clock badge."


def draw(s):
    s.box(0, 0, 0, 72, 96, 2.4, 3)
    s.box(-70, 0, 0, 72, 96, 2.4, 3)
    draw_on(s, xy(-70, 0, 2.4), loop(rounded(36, 84, 24, 8, 2)), DETAIL)
    for k in range(4):
        s.box(-62 + k*.5, 8 + k*.3, 2.4 + k*.9, 54, 76, .9, 1)
    left = xy(-60, 9.2, 6)
    for k in range(5):
        draw_on(s, left, [(6, 62 - 8*k), (40, 62 - 8*k)], DETAIL)
    s.box(8, 6, 2.4, 58, 82, 1, 1)
    sheet = xy(8, 6, 3.4)
    for k, (a, b) in enumerate(((6, 30), (6, 46), (6, 40))):
        draw_on(s, sheet, [(a, 10 + 7*k), (b, 10 + 7*k)], DETAIL)
    for k in range(4):
        draw_on(s, sheet, [(6, 40 + 6*k), (36, 40 + 6*k)], DETAIL)
        draw_on(s, sheet, [(42, 40 + 6*k), (52, 40 + 6*k)], EDGE)
    draw_on(s, sheet, loop(rounded(4, 66, 50, 10, 1.5)), BOLD)
    draw_on(s, sheet, [(8, 71), (26, 71)], BOLD)
    badge(s, "clock", 66, 84, 12, 9)
