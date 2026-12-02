from geometry import EDGE, rounded
from scenes.redraws._kit import warning
from scenes.redraws._w3 import Surface

from geometry import BOLD, DETAIL, GUIDE
from scenes.redraws._s2 import ground, line, rows, rrect

DESCRIPTION = "An empty input field lifts off a form tablet on dashed guides showing only its caret, with a warning triangle standing at its end."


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
    s.box(12, 56, 34, 90, 16, 7, 4, BOLD)
    f = ground(12, 72, 41)
    line(s, f, [(8, 4), (8, 12)], BOLD)
    warning(s, 112, 64, 34, 28)
