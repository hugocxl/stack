from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, rrect
from scenes.redraws._s7 import monitor

DESCRIPTION = "A desktop monitor shows a layout with a sidebar and four content cells, a forked bookmark ribbon folded over its top edge."


def draw(s):
    screen = monitor(s, 116, 78)
    rrect(s, screen, 4, 4, 22, 60, 2, EDGE)
    for v in (52, 44, 36, 28):
        line(s, screen, [(8, v), (20, v)], DETAIL)
    for c in range(2):
        for r in range(2):
            rrect(s, screen, 30 + c*38, 4 + r*31, 34, 27, 2, EDGE)
    # Ribbon folded over the bezel: on top, then down the front.
    s.box(84, -2, 96, 14, 8, 1, .4, BOLD)
    s.face([(84, 10.2, 97), (98, 10.2, 97), (98, 10.2, 70), (91, 10.2, 76), (84, 10.2, 70)], BOLD)
