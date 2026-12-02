from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, line, rows, rrect
from scenes.redraws._s7 import glyph_on, tablet_stand

DESCRIPTION = "A tablet on a folding stand shows a post-visit survey: a video tile with a camera and a medical cross above five rating stars, four in bold."


def draw(s):
    screen = tablet_stand(s)
    rrect(s, screen, 6, 34, 40, 26, 2, EDGE)
    rrect(s, screen, 14, 42, 16, 11, 2, EDGE)
    line(s, screen, [(30, 45), (36, 42), (36, 53), (30, 50)], EDGE)
    rrect(s, screen, 52, 34, 40, 26, 2, EDGE)
    line(s, screen, [(68, 40), (68, 54)], BOLD)
    line(s, screen, [(61, 47), (75, 47)], BOLD)
    for k in range(5):
        glyph_on(s, screen, "star", 14 + k*14, 22, 5.5, BOLD if k < 4 else DETAIL)
    rows(s, screen, 8, 10, (70,), 6)
