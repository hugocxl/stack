from scenes.redraws._s4 import *
from scenes.redraws._sf import puzzle

DESCRIPTION = "Two thick jigsaw pieces lie on the table, the provider's piece fitted into the job piece where their profiles match."


def draw(s):
    k = 70
    a = puzzle(k, (True, False, False, False))
    slab(s, G(0, k, 6), a, 10, EDGE)
    knob = [(u, v) for u, v in a if u > k]
    b = [(0, 0), (k, 0), (k, k), (0, k), (0, k*.68)] + [(u - k, v) for u, v in reversed(knob)] + [(0, k*.32)]
    slab(s, G(k + 1, k, 6), b, 10, BOLD)
    g = G(k + 1, k, 6)
    rect(s, g, 18, 18, 34, 34, 4, DETAIL)
    g0 = G(0, k, 6)
    circle(s, g0, 32, 35, 14, DETAIL)
    circle(s, g0, 32, 35, 6, EDGE)
    for a in range(0, 360, 45):
        path(s, g0, [(32 + 8*cos(radians(a)), 35 + 8*sin(radians(a))), (32 + 13*cos(radians(a)), 35 + 13*sin(radians(a)))], DETAIL)
    path(s, g, [(26, 26), (44, 44)], EDGE)
    circle(s, g, 46, 46, 4, EDGE)
    circle(s, g, 24, 24, 4, EDGE)
