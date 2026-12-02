from scenes.redraws._s4 import *
from scenes.redraws._sf import currency

DESCRIPTION = "A receipt printer feeds out a long itemized invoice slip with a ruled total at its foot."


def draw(s):
    slip = receipt_printer(s, 0, 0, 100)
    rect(s, slip, 16, 84, 14, 8, 1.5, EDGE)
    for k in range(5):
        v = 72 - k*9
        path(s, slip, [(5, v), (24, v)], DETAIL)
        path(s, slip, [(32, v), (41, v)], DETAIL)
    path(s, slip, [(5, 24), (41, 24)], EDGE)
    currency(s, lambda u, v: slip(u + 10, v + 15), 4.5, BOLD)
    path(s, slip, [(26, 15), (41, 15)], BOLD)
