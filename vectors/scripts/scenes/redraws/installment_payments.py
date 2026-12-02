from scenes.redraws._s4 import *

DESCRIPTION = "Four equal envelopes stand in evenly spaced slots along a wooden due-date rail, the first one opened with its payment card rising."


def draw(s):
    s.box(0, 0, 0, 200, 30, 10, 3)
    top = G(0, 30, 10)
    for k in range(5):
        path(s, F(0, 30, 0), [(10 + k*45, 3), (10 + k*45, 7)], DETAIL)
    for i in range(4):
        x = 8 + i*48
        s.box(x - 2, 10, 10, 44, 10, 3, 1)
        if i == 0:
            pocket, letter = envelope(s, x, 18, 12, 40, 30, True, 44, BOLD)
            from scenes.redraws._sf import currency
            currency(s, lambda u, v: letter(u + 14, v + 34), 5, BOLD)
        else:
            envelope(s, x, 18, 12, 40, 30, False)
