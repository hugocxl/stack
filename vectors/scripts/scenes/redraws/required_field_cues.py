from math import cos, pi, sin

from geometry import BOLD, EDGE, rounded
from scenes.redraws._w3 import Surface

from geometry import DETAIL, GUIDE
from scenes.redraws._s2 import ground, line, rows, rrect

DESCRIPTION = "An input field lifts off a form tablet on dashed guides, its label marked by a bold raised asterisk."


def field(s):
    """The shared labeled field in a thick, sloped control housing."""
    face = Surface(s, (0, 0, 2), rise=(-.62, .78), back=(0, -.78, -.62))
    face.plate(rounded(0, 0, 81, 54, 6), 8)
    face.rect(9, 10, 63, 20, 3, EDGE)
    face.rules(15, 20, [32])
    face.rules(10, 40, [30], ink=EDGE)
    return face


def draw(s):
    s.box(0, 0, 0, 120, 84, 5, 6)
    top = ground(0, 84, 5)
    rrect(s, top, 5, 5, 110, 74, 4, DETAIL)
    rows(s, top, 12, 72, (30,), 6, DETAIL)
    rrect(s, top, 12, 50, 90, 12, 3, DETAIL)
    rrect(s, top, 12, 14, 90, 12, 3, DETAIL)
    for x, y in ((12, 72), (102, 72), (102, 56)):
        s.line([(x, y, 5), (x, y, 34)], GUIDE, True)
    # The lifted field and its label strip behind it.
    s.box(14, 48, 34, 30, 5, 2, 1, EDGE)
    s.box(12, 56, 34, 90, 16, 7, 4, EDGE)
    f = ground(12, 72, 41)
    line(s, f, [(5, 8), (40, 8)], DETAIL)
    line(s, f, [(8, 4), (8, 12)], EDGE)
    from math import cos, radians, sin
    for a in (0, 60, 120):
        du, dv = 6*cos(radians(a)), 6*sin(radians(a))
        s.line([(52 - du, 51, 44 - dv), (52 + du, 51, 44 + dv)], BOLD)
