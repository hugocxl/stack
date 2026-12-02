from scenes.redraws._s4 import *

DESCRIPTION = "A recorded lesson cassette lies beside its transcript, whose lines alternate speaker marks and timestamps."


def draw(s):
    sh = sheet(s, 0, 0, 0, 100, 140, fold=12)
    for k in range(6):
        v = 118 - k*18
        if k % 2:
            circle(s, sh, 12, v, 3, EDGE)
        else:
            rect(s, sh, 9, v - 3, 7, 6, 1.5, EDGE)
        lines(s, sh, 22, v + 3, [60, 44], 6)
    path(s, sh, [(22, 118 - 2*18 + 3), (82, 118 - 2*18 + 3)], BOLD)
    cassette(s, 110, 50, 0)
