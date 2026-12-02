from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rows, rrect
from scenes.redraws._s7 import monitor

DESCRIPTION = "A desktop monitor shows an article with an embedded media player fitted between its paragraph rules, a bold play button at its centre."


def draw(s):
    screen = monitor(s, 116, 78)
    rows(s, screen, 12, 60, (80, 70), 6)
    rrect(s, screen, 12, 16, 84, 34, 2, EDGE)
    line(s, screen, [(48, 26), (48, 40), (60, 33), (48, 26)], BOLD)
    line(s, screen, [(16, 20), (92, 20)], DETAIL)
    line(s, screen, [(16, 20), (40, 20)], EDGE)
    rows(s, screen, 12, 8, (76,), 6)
