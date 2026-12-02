from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import ground, line, rrect
from scenes.redraws._s7 import rod_y

DESCRIPTION = "A paint roller rests at the end of a fresh straight strip along one stile of a raised-panel cabinet door lying on two trestles."


def draw(s):
    for y in (12, 78):
        s.box(-6, y, 0, 6, 6, 18, 1, DETAIL)
        s.box(86, y, 0, 6, 6, 18, 1, DETAIL)
        s.box(-8, y - 1, 18, 102, 8, 4, 1)
    s.box(0, 0, 22, 86, 96, 5, 2)
    top = ground(0, 96, 27)
    s.box(14, 14, 27, 58, 68, 3, 2)
    raised = ground(14, 82, 30)
    rrect(s, raised, 6, 6, 46, 56, 2, DETAIL)
    rrect(s, top, 4, 4, 78, 88, 1.5, DETAIL)
    # The fresh strip along the right stile.
    rrect(s, top, 74, 8, 9, 62, 1, BOLD)
    # The roller at the end of the strip, its handle rising toward the viewer.
    rod_y(s, 26, 50, 78.5, 34.5, 7.5)
    s.tube([(78.5, 50, 34.5), (78.5, 56, 34.5), (78.5, 56, 46), (78.5, 76, 60)], 1.2)
    s.tube([(78.5, 72, 57.2), (78.5, 94, 72.6)], 3.2)
