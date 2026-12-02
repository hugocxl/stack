from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rows
from scenes.redraws._s7 import binder, chain_pair

DESCRIPTION = "An open ring binder shows an article with three section headings, a pair of chain links standing beside the middle heading."


def draw(s):
    page = binder(s, tabs=3, bold_tab=1)
    for i, v in enumerate((70, 46, 22)):
        line(s, page, [(8, v), (32, v)], BOLD if i == 1 else EDGE)
        rows(s, page, 8, v - 6, (44, 38), 5)
    p = page.at(46, 46)
    chain_pair(s, p[0], p[1], p[2] + 10, 14)
