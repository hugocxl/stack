from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fy, panel, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A wall-mounted pass holder has four pockets, each holding one family member's pass, one pass lifted out."


def draw(s):
    W, H = 130, 60
    s.box(0, -4, 0, W, 4, H + 30, 2)
    for i in range(4):
        x = 6 + i*31
        ink = BOLD if i == 2 else EDGE
        z = 54 if i == 2 else 22
        card = left_face(x + 2, 1.5, z)
        panel(s, card, 24, 36, .8, 3, ink)
        circle(s, card, 12, 26, 5, DETAIL)
        seg(s, card, (5, 14), (19, 14))
        seg(s, card, (5, 10), (15, 10))
    s.box(2, 3, 0, W - 4, 3, 40, 1.5)
    f = fy(2, 6, 0)
    for i in range(4):
        rrect(s, f, 4 + i*31, 4, 27, 32, 1.5, DETAIL)
