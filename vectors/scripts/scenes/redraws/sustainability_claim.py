from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, lean

DESCRIPTION = "An environmental certificate stands in a desk frame with an embossed leaf seal above two ribbon tails."


def draw(s):
    s.box(10, -30, 0, 110, 40, 4, 3)
    fr = lean(s, 0, 4, 4, 14)
    fr.plate([(0, 0), (130, 0), (130, 92), (0, 92)], 7)
    fr.rect(7, 7, 116, 78, 1, DETAIL)
    fr.rect(26, 70, 78, 7, 1.5, EDGE)
    fr.rules(22, 58, [86, 70], 7, GUIDE)
    seal = fr.at(0, 0, 0)
    seal.raised([(54, 8), (58, -6), (62, 6), (68, 6), (72, -6), (76, 8)], 1)
    st = seal.raised(arc_pts(65, 26, 15, 0, 360, 40)[:-1], 2.4, BOLD)
    st.circle(65, 26, 12, DETAIL)
    st.loop(arc_pts(73, 18, 14, 110, 160, 10) + arc_pts(57, 34, 14, 290, 340, 10), BOLD)
    st.line([(58, 19), (70, 31)], BOLD)
