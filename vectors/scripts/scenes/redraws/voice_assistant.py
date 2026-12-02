from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, turned

DESCRIPTION = "A cylindrical smart speaker has a fabric-ribbed body and a glowing light ring around its top controls."


def draw(s):
    R, H = 34, 96
    turned(s, [(R - 3, 0), (R, 3), (R, H - 6), (R - 2, H - 1), (R - 6, H), (.01, H)])
    for z in range(10, H - 10, 6):
        s.ellipse(0, 0, z, R, R, GUIDE, -45, 135)
    s.ellipse(0, 0, H, R - 6, R - 6, BOLD)
    s.ellipse(0, 0, H, R - 10, R - 10, DETAIL)
    for a, b in ((-8, 0), (8, 0), (0, 8), (0, -8)):
        s.ellipse(a, b, H, 2.4, 2.4, DETAIL)
    s.ellipse(0, 0, H, 3, 3, EDGE)
