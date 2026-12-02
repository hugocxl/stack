from scenes.redraws._s4 import *
from scenes.redraws._sf import currency

DESCRIPTION = "Two interlocked chain links lie across the foot of an itemized invoice, beside its total."


def draw(s):
    sh = sheet(s, 0, 0, 0, 120, 140, fold=14)
    lines(s, sh, 10, 120, [40, 28], 7, EDGE)
    for k in range(5):
        v = 94 - k*11
        path(s, sh, [(10, v), (66, v)], DETAIL)
        path(s, sh, [(84, v), (104, v)], DETAIL)
    path(s, sh, [(60, 34), (104, 34)], EDGE)
    currency(s, lambda u, v: sh(u + 70, v + 42), 4.5, EDGE)
    path(s, sh, [(80, 42), (104, 42)], EDGE)
    chain(s, 14, 118, 1.2, 2, 44, 22, 3.2, [BOLD, BOLD])
