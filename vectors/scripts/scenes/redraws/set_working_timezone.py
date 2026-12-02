from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, globe, side

DESCRIPTION = "A desk globe on its curved stand has one bold time-zone band between two meridians, and a clock badge over that side."


def draw(s):
    c = globe(s, 0, 0, 0, 36)
    from scenes.redraws._s8 import arc_pts, front
    f = front(s, 0, 0, c)
    f.line(arc_pts(0, 0, 36, -90, 90, 30), BOLD)
    badge(s, "clock", 30, 36, c + 6, 13)
