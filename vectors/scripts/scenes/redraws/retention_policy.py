from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import line, rows
from scenes.redraws._s7 import binder

DESCRIPTION = "An open ring-bound records policy shows a bold bracketed date range beside its rules, with a clock badge for the retention period."


def draw(s):
    page = binder(s, tabs=3, bold_tab=2)
    line(s, page, [(8, 70), (34, 70)], EDGE)
    rows(s, page, 8, 60, (44, 38, 46), 6)
    line(s, page, [(10, 36), (8, 36), (8, 22), (10, 22)], BOLD)
    line(s, page, [(46, 36), (48, 36), (48, 22), (46, 22)], BOLD)
    for v in (32, 26):
        line(s, page, [(13, v), (20, v)], EDGE)
        line(s, page, [(30, v), (42, v)], EDGE)
    line(s, page, [(22, 29), (28, 29)], DETAIL)
    rows(s, page, 8, 14, (40,), 6)
    badge(s, "clock", 70, 4, 26, 12)
