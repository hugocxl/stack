from geometry import rounded
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, top

DESCRIPTION = "Two keycaps with different modifier markings sit on a keyboard strip, a bold curved remapping arrow printed between them."


def cap(s, x, ink):
    s.solid(rounded(x, 0, 44, 44, 5), 6, 14, top=rounded(x + 4, 4, 36, 36, 5), ink=ink)
    return top(s, x + 4, 40, 20)


def draw(s):
    s.box(-8, -6, 0, 170, 56, 6, 4)
    a = cap(s, 0, EDGE)
    for cx, cy in ((10, 10), (26, 10), (10, 26), (26, 26)):
        a.circle(cx, cy, 3.4, EDGE)
    a.rect(10, 10, 16, 16, 0, EDGE)
    b = cap(s, 110, BOLD)
    b.line([(6, 26), (14, 26), (24, 10), (32, 10)], BOLD)
    b.line([(20, 26), (32, 26)], BOLD)
    st = top(s, 0, 50, 6)
    pts = arc_pts(78, 6, 26, 160, 20, 24)
    st.line(pts, BOLD)
    tip = pts[-1]
    st.line([(tip[0] - 6, tip[1] + 1), tip, (tip[0] - 1, tip[1] + 6)], BOLD)
