from math import cos, radians, sin

from geometry import oval
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, top

DESCRIPTION = "A recurring-payment control panel lies flat with a raised circular renewal dial, a currency mark and two sliding switches below."


def draw(s):
    t = top(s, 0, 100, 0)
    t.plate(__import__("geometry").rounded(0, 0, 150, 100, 10), 10)
    d = t.at(0, 0, 0).raised(oval(42, 56, 28, 28, 0, 360, 56)[:-1], 6)
    d.circle(42, 56, 22, DETAIL)
    d.line(arc_pts(42, 56, 14, 30, 320, 30), BOLD)
    tip = arc_pts(42, 56, 14, 320, 320, 1)[0]
    d.line([(tip[0] - 5, tip[1] + 1), tip, (tip[0] - 1, tip[1] + 5)], BOLD)
    for k in range(12):
        a = radians(30*k)
        t.line([(42 + 31*cos(a), 56 + 31*sin(a)), (42 + 34*cos(a), 56 + 34*sin(a))], GUIDE)
    t.line([(104, 70), (104, 90)], EDGE)
    t.line([(98, 74), (110, 76), (98, 82), (110, 86)], EDGE)
    for i, (v, on) in enumerate(((44, True), (20, False))):
        t.rect(90, v - 5, 44, 10, 5, DETAIL)
        t.key(110 if on else 92, v - 4, 22, 8, 2.6, 4, BOLD if on else EDGE)
