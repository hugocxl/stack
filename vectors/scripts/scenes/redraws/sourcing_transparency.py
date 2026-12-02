from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, front, rod

DESCRIPTION = "A looped product hangtag hangs from a garment rail on a cord, a large map pin printed above its origin lines."


def draw(s):
    rod(s, (-30, 0, 150), (110, 0, 150), 3)
    s.line([(40, 0, 147), (34, 4, 120), (40, 4, 112)], EDGE)
    t = front(s, 0, 4, 0)
    t.plate([(0, 0), (80, 0), (80, 96), (52, 112), (28, 112), (0, 96)], 3)
    t.circle(40, 104, 3.4, EDGE)
    t.line([(40, 50), (28, 70)] + arc_pts(40, 74, 12.6, 198, -18, 24) + [(40, 50)], BOLD)
    t.circle(40, 75, 4.5, BOLD)
    t.rules(12, 38, [56, 44, 50, 36], 7)
