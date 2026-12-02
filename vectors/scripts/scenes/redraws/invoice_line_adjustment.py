from scenes.redraws._s4 import *
from scenes.redraws._sf import currency

DESCRIPTION = "A pencil lies with its point on one boxed line item of an itemized invoice, the corrected amount written beside it."


def draw(s):
    sh = sheet(s, 0, 0, 0, 120, 140, fold=14)
    lines(s, sh, 10, 120, [40, 28], 7, EDGE)
    for k in range(6):
        v = 94 - k*11
        path(s, sh, [(10, v), (66, v)], DETAIL)
        path(s, sh, [(84, v), (104, v)], DETAIL)
    rect(s, sh, 6, 56, 104, 10, 2, BOLD)
    path(s, sh, [(84, 61), (104, 61)], DETAIL)
    path(s, sh, [(80, 70), (108, 70)], BOLD)
    path(s, sh, [(60, 18), (104, 18)], EDGE)
    currency(s, lambda u, v: sh(u + 68, v + 24), 4.5, EDGE)
    pencil(s, 60, 0 - 70 + 140 - 61 + 2, 1.2, 70, 3.2, EDGE)
