from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line
from scenes.redraws._s7 import binder

DESCRIPTION = "An open ring binder shows a contents page with three section headings, dotted leaders and right-aligned page marks beside its tab dividers."


def draw(s):
    page = binder(s, tabs=3, bold_tab=1)
    line(s, page, [(8, 68), (30, 68)], EDGE)
    for i, v in enumerate((52, 36, 20)):
        ink = BOLD if i == 1 else EDGE
        line(s, page, [(8, v), (8 + (20, 24, 16)[i], v)], ink)
        for k in range(6):
            u = 32 + k*3
            line(s, page, [(u, v), (u + .8, v)], DETAIL)
        line(s, page, [(52, v), (55, v)], ink)
