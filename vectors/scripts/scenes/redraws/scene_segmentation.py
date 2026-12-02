from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s2 import ground, line, rrect
from scenes.redraws._s7 import lightbox

DESCRIPTION = "A filmstrip lies on a lightbox with a mountain frame and a house frame, a bold dashed cut line splitting the two scenes."


def draw(s):
    top = lightbox(s, 150, 70)
    s.box(10, 12, 9, 130, 46, 1, 1)
    strip = ground(10, 58, 10)
    for k in range(13):
        rrect(s, strip, 4 + k*10, 2, 5, 4, 1, DETAIL)
        rrect(s, strip, 4 + k*10, 40, 5, 4, 1, DETAIL)
    rrect(s, strip, 6, 9, 56, 28, 1.5, EDGE)
    rrect(s, strip, 68, 9, 56, 28, 1.5, EDGE)
    line(s, strip, [(9, 12), (24, 30), (32, 22), (42, 34), (59, 12)], EDGE)
    line(s, strip, [(18, 23), (24, 30)], DETAIL)
    # House scene.
    line(s, strip, [(82, 12), (82, 24), (96, 33), (110, 24), (110, 12), (82, 12)], EDGE)
    rrect(s, strip, 93, 12, 6, 8, .5, DETAIL)
    line(s, strip, [(65, -2), (65, 48)], BOLD, dashed=True)
