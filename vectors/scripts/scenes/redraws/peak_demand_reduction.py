from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s6 import Face, hcyl, panel

DESCRIPTION = "A utility electricity meter on a wall shows its dial needle eased back from the peak, drawn in bold."


def draw(s):
    wall = panel(s, -20, 0, -40, 110, 150, 3)
    del wall
    s.tube([(35, 6, -40), (35, 6, -6)], 4, EDGE)
    box = panel(s, 5, 14, -6, 60, 96, 14, 4)
    box.raise_(10, 6, 40, 12, 1.5, 2)
    hcyl(s, 35, 14, 54, 24, 12, "y")
    f = Face(s, (35, 26, 54), (1, 0, 0), (0, 0, 1))
    f.oval(0, 0, 21, 21, DETAIL)
    from math import cos, radians, sin
    for a in range(20, 161, 20):
        f.line([(15*cos(radians(a)), 15*sin(radians(a))), (18*cos(radians(a)), 18*sin(radians(a)))], DETAIL)
    f.line([(16*cos(radians(a)), 16*sin(radians(a))) for a in range(20, 50, 3)], BOLD)
    f.line([(0, -2), (14*cos(radians(115)), 14*sin(radians(115)))], BOLD)
    f.line([(14*cos(radians(40)), 14*sin(radians(40))), (0, -2)], GUIDE, dashed=True)
    for i in range(5):
        f.box(-14 + i*6, -12, 4.6, 6, .6, DETAIL)
