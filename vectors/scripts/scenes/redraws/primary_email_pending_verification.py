from geometry import DETAIL
from scenes.redraws._s6 import badge, envelope, panel, slab, spanel

DESCRIPTION = "An unopened envelope waits in a desk letter tray beside a clock badge."


def draw(s):
    slab(s, 0, 0, 0, 100, 72, 2, 2)
    panel(s, 0, 2, 0, 100, 14, 2)
    spanel(s, 2, 72, 0, 70, 14, 2)
    e = envelope(s, 8, 8, 2, 84, 56)
    e.box(46, 12, 30, 12, 1, DETAIL)
    panel(s, 0, 72, 0, 100, 8, 2)
    spanel(s, 100, 72, 0, 70, 14, 2)
    badge(s, "clock", 116, 72, 16, 13)
