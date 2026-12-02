from scenes.redraws._kit import warning
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, rod

DESCRIPTION = "Two broad pipes enter a manifold that lets out a single narrow pipe, with a warning triangle at the bottleneck."


def draw(s):
    for x in (14, 46):
        rod(s, (x, -90, 22), (x, -36, 22), 11)
        rod(s, (x, -36, 22), (x, -30, 22), 14)        # flange
        rod(s, (x, -30, 22), (x, 0, 22), 11)
    s.box(0, 0, 0, 60, 44, 44, 3)
    s.line([(60, 40, 6), (60, 4, 6)], DETAIL)
    rod(s, (60, 22, 22), (66, 22, 22), 9)
    rod(s, (66, 22, 22), (150, 22, 22), 4.2, BOLD)
    for x in (95, 125):
        rod(s, (x, 22, 22), (x + 4, 22, 22), 6)
    warning(s, 110, 60, 2, 34)
