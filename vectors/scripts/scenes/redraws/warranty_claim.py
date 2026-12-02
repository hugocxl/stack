from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, lean

DESCRIPTION = "A warranty certificate in a desk frame carries a raised star seal with ribbon tails and an incoming arrow badge at its upper corner."


def draw(s):
    s.box(10, -30, 0, 110, 40, 4, 3)
    fr = lean(s, 0, 4, 4, 14)
    fr.plate([(0, 0), (130, 0), (130, 92), (0, 92)], 7)
    fr.rect(7, 7, 116, 78, 1, DETAIL)
    fr.rect(10, 10, 110, 72, 1, DETAIL)
    fr.rect(30, 64, 70, 8, 1.5, EDGE)
    fr.rules(22, 52, [86, 70, 80], 7, GUIDE)
    seal = fr.at(0, 0, 0)
    seal.raised([(58, 14), (62, 4), (65, 12), (68, 4), (72, 14)], 1)
    from math import cos, radians, sin
    st = seal.raised(arc_pts(65, 24, 12, 0, 360, 40)[:-1], 2.4, BOLD)
    st.loop([(65 + (7 if i % 2 == 0 else 3)*cos(radians(90 + 36*i)), 24 + (7 if i % 2 == 0 else 3)*sin(radians(90 + 36*i))) for i in range(10)], BOLD)
    badge(s, "back", 128, 8, 96, 12)
