from geometry import BOLD, EDGE, rounded
from scenes.redraws._w4 import attached_panel, front_surface

from geometry import DETAIL
from scenes.redraws._s2 import ground, line, rrect

DESCRIPTION = "A filter console with two slider tracks, a funnel key and toggle switches carries a bold bookmark ribbon folded over its top edge."


def bookmark(face, u, top, *, width=15, length=24):
    """Fold a real ribbon over the upper edge of a control."""
    tab = attached_panel(face, 1.7)
    tab.slab([(u, top), (u + width, top), (u + width, top - length),
              (u + width/2, top - length + 5), (u, top - length)], 2, BOLD)
    tab.rows(u + 2.8, top - 4, (width - 5.6,))


def draw(s):
    s.box(0, 0, 0, 110, 60, 12, 5)
    top = ground(0, 60, 12)
    rrect(s, top, 5, 5, 100, 50, 3, DETAIL)
    for v, knob in ((40, 30), (20, 66)):
        line(s, top, [(30, v), (96, v)], EDGE)
        s.box(knob - 3, 60 - v - 5, 12, 7, 10, 6, 1.5, EDGE)
    s.box(8, 12, 12, 16, 16, 4, 2)
    t = ground(8, 28, 16)
    line(s, t, [(3, 13), (13, 13), (9.5, 8), (9.5, 3), (6.5, 4), (6.5, 8), (3, 13)], BOLD)
    s.box(8, 38, 12, 16, 12, 2, 4, DETAIL)
    s.box(16, 39, 14, 8, 10, 3, 3)
    # Ribbon folded over the far edge, hanging down the back.
    s.box(88, 2, 12, 12, 26, 1.2, .5, BOLD)
    s.face([(88, 2, 13.2), (100, 2, 13.2), (100, 2, -6), (94, 2, -1), (88, 2, -6)], BOLD)
