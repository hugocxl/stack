from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import line, rows
from scenes.redraws._s7 import in_tray, magnifier_flat, tray_front

DESCRIPTION = "A magnifier rests on a tray of past search slips, the top slip listing earlier queries, with a clock badge for search history."


def draw(s):
    top = in_tray(s, sheets=5)
    for i, v in enumerate((70, 56, 42, 28, 14)):
        line(s, top, [(6, v), (10, v)], EDGE)
        line(s, top, [(14, v), (14 + (36, 28, 40, 24, 32)[i], v)], BOLD if i == 0 else DETAIL)
    magnifier_flat(s, top, 44, 36, 13, handle=(1, -1.1), length=20, ink=EDGE)
    tray_front(s)
    badge(s, "clock", 84, 30, 36, 12)
