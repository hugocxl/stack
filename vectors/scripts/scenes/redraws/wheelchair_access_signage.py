from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, arrow2, front, rod

DESCRIPTION = "A freestanding access sign on two splayed feet shows a wheelchair pictogram with two complete wheels above a bold route arrow."


def draw(s):
    for x in (-36, 36):
        s.box(x - 6, -30, 0, 12, 60, 5, 2)
        rod(s, (x, 0, 5), (x, 0, 54), 2.6)
    b = front(s, -46, 4, 50)
    b.plate([(0, 0), (92, 0), (92, 92), (0, 92)], 5)
    b.rect(4, 4, 84, 84, 3, DETAIL)
    b.circle(40, 78, 4.4, EDGE)
    b.line([(40, 71), (40, 54), (56, 54), (62, 38), (68, 40)], EDGE)
    b.line([(40, 64), (54, 64)], EDGE)
    b.circle(40, 44, 14, EDGE)
    b.circle(40, 44, 2, DETAIL)
    b.circle(64, 34, 3.6, EDGE)
    arrow2(b, [(16, 16), (76, 16)], BOLD, 7)
