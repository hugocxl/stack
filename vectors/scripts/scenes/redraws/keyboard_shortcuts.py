from scenes.redraws._s4 import *

DESCRIPTION = "On the stepped corner of a keyboard three chord keys stand raised while every other cap sits pressed low."


def draw(s):
    cols, rows = 7, 4
    pressed = {(c, r) for c in range(cols) for r in range(rows)}
    chord = {(0, 3), (1, 3), (5, 1)}
    keyboard(s, 0, 0, 0, cols, rows, 16, 3, bold=chord, pressed=pressed - chord, wide={(1, 3): 2})
