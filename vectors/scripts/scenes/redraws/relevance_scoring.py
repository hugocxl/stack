from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, line, rows, rrect
from scenes.redraws._s7 import glyph_on, monitor

DESCRIPTION = "A desktop monitor shows a search bar over three results, the middle result raised in a bold frame with a star rating beside its title."


def draw(s):
    screen = monitor(s, 116, 78)
    rrect(s, screen, 8, 56, 92, 9, 4.5, EDGE)
    circle(s, screen, 15, 60.5, 2.2, EDGE)
    for i, v in enumerate((40, 24, 8)):
        ink = BOLD if i == 1 else DETAIL
        rrect(s, screen, 6, v - 2, 96, 13, 2, ink)
        line(s, screen, [(10, v + 6), (36, v + 6)], EDGE if i == 1 else DETAIL)
        line(s, screen, [(10, v + 2), (56, v + 2)], DETAIL)
        if i == 1:
            for k in range(5):
                glyph_on(s, screen, "star", 64 + k*8, v + 5, 3.2, BOLD if k < 4 else DETAIL)
