from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import ground, line, rows, rrect, sheet

DESCRIPTION = "A review proof lies on a desk mat with margin flags marking its annotations, a rubber stamp standing beside it and a check badge on its corner."


def review_document(s, kind, *, boxed=False):
    """A reviewed proof lying flat with annotation flags along its right margin; badge `kind` on its corner.

    Returns the proof's top plane (u across, v away from the viewer)."""
    s.box(-10, -10, 0, 104, 128, 2, 5, DETAIL)
    page = ground(0, 108, 2)
    sheet(s, page, 76, 104, 1.2, 12)
    top = ground(0, 108, 3.2)
    line(s, top, [(8, 90), (40, 90)], EDGE)
    for i, v in enumerate((78, 70, 62, 54, 46, 38, 30, 22, 14)):
        line(s, top, [(8, v), (8 + (48, 40, 52, 30, 46, 50, 36, 44, 28)[i], v)], DETAIL)
    line(s, top, [(62, 8), (62, 84)], DETAIL)
    if boxed:
        rrect(s, top, 5, 49, 52, 10, 2, BOLD)
    for v in (66, 34):
        s.box(76, 108 - v - 5, 3.2, 12, 8, .8, 1.2, EDGE)
        line(s, top, [(65, v + 2), (72, v + 2)], EDGE)
        line(s, top, [(65, v - 1), (70, v - 1)], DETAIL)
    if kind:
        p = top.at(70, 98)
        badge(s, kind, p[0], p[1] + 6, p[2] + 14, 13)
    return top


def draw(s):
    review_document(s, None)
    s.box(-34, 30, 2, 22, 30, 8, 2)
    s.box(-31, 33, 10, 16, 24, 4, 2)
    s.disk(-23, 45, 14, 3.5, 3.5, 12)
    s.disk(-23, 45, 26, 7, 7, 8, BOLD)
    badge(s, "check", 70, 16, 18, 13)
