from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, cylinder, top, turned

DESCRIPTION = "A process board carries three successive step pieces, a round puck, a cone and a cube, joined by grooves along its surface."


def draw(s):
    b = top(s, 0, 70, 0)
    b.plate(__import__("geometry").rounded(0, 0, 170, 70, 8), 8)
    b.line([(30, 35), (140, 35)], DETAIL)
    b.line([(30, 31), (140, 31)], GUIDE)
    for x in (62, 112):
        b.line([(x, 28), (x + 6, 33), (x, 38)], EDGE)
    cylinder(s, 30, 35, 8, 16, 10)
    turned(s, [(16, 0), (.01, 26)], 85, 35, 8)
    s.box(126, 21, 8, 28, 28, 24, 2, BOLD)
