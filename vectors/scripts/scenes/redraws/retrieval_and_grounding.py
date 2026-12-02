from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rows
from scenes.redraws._s7 import binder

DESCRIPTION = "A bound answer packet lies open, its three cited lines each ruled out to one of the source tab dividers on its edge."


def draw(s):
    page = binder(s, tabs=3, bold_tab=0)
    line(s, page, [(8, 70), (34, 70)], EDGE)
    for i, v in enumerate((56, 39, 22)):
        rows(s, page, 8, v + 4, (40,), 5)
        line(s, page, [(8, v), (30, v)], BOLD if i == 2 else EDGE)
        tab_v = 76 - (10 + i*28) - 5
        line(s, page, [(32, v), (44, v), (52, tab_v), (56, tab_v)], BOLD if i == 2 else DETAIL)
