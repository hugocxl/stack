from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arrow2, front, top, turned

DESCRIPTION = "On a spice shelf, a bold arrow leads from one labelled jar to the different jar that replaces it."


def jar(s, x, ink):
    turned(s, [(16, 0), (17, 4), (17, 40), (14, 44), (14, 46), (.01, 46)], x, 20, 8, ink)
    turned(s, [(15, 46), (15, 56), (.01, 56)], x, 20, 8, ink)
    front(s, x - 12, 37, 18).rect(0, 0, 24, 18, 2, DETAIL)
    for k in range(3):
        s.ellipse(x, 20, 63 + 0*k, 15, 15, GUIDE, -45, 135)


def draw(s):
    s.box(-30, 0, 0, 180, 40, 8, 2)
    jar(s, 0, EDGE)
    jar(s, 110, BOLD)
    f = front(s, 0, 40, 30)
    f.raised([(26, -4), (66, -4), (66, -10), (82, 0), (66, 10), (66, 4), (26, 4)], 3, BOLD)
