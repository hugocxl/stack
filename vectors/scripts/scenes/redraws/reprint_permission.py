from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import ground, line, rrect

DESCRIPTION = "A print proof with trim marks and a two-column layout slides out of a desktop printer onto its tray, an open-padlock badge granting the reprint."


def draw(s):
    s.box(0, 0, 0, 110, 70, 34, 5)
    s.box(10, -12, 34, 90, 20, 2, 2, DETAIL)
    s.face([(14, -12, 36), (96, -12, 36), (96, -4, 52), (14, -4, 52)], DETAIL)
    s.box(8, 70, 14, 94, 3, 4, 1, DETAIL)
    top = ground(0, 70, 34)
    rrect(s, top, 70, 20, 30, 34, 3, EDGE)
    for k in range(3):
        rrect(s, top, 75 + k*8, 26, 5, 4, 1, BOLD if k == 0 else DETAIL)
    s.box(12, 70, 0, 86, 36, 3, 2, DETAIL)
    s.box(18, 50, 16, 74, 52, 1, 1)
    p = ground(18, 102, 17)
    for u, v in ((6, 6), (68, 6), (6, 46), (68, 46)):
        du = -4 if u < 30 else 4
        dv = -4 if v < 20 else 4
        line(s, p, [(u, v + dv*0), (u + du, v)], DETAIL)
        line(s, p, [(u, v), (u, v + dv)], DETAIL)
    rrect(s, p, 12, 26, 22, 14, 1, EDGE)
    for v in (20, 15, 10):
        line(s, p, [(12, v), (34, v)], DETAIL)
    for v in (40, 35, 30, 25, 20, 15, 10):
        line(s, p, [(40, v), (62, v)], DETAIL)
    badge(s, "unlock", 112, 40, 50, 12)
