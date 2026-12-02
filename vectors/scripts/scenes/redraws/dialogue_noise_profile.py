from math import exp, sin

from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s2 import Plane, circle, line, plate, rrect, side
from math import cos, radians

DESCRIPTION = "An audio deck's sloped screen shows two tall bursts of speech, the low rumble between them boxed by a selection bracket."


def amp(u):
    return 2 + 22*exp(-((u - 22)/9)**2) + 26*exp(-((u - 82)/10)**2)


def draw(s):
    s.box(0, 0, 0, 110, 70, 12, 3)
    a = radians(32)
    screen = Plane((0, 52, 12), (1, 0, 0), (0, -cos(a), sin(a)), (0, sin(a), cos(a)))
    plate(s, screen, 0, 0, 110, 52, 6, 3)
    rrect(s, screen, 6, 6, 98, 40, 2, DETAIL)
    line(s, screen, [(8, 26), (102, 26)], GUIDE)
    points = []
    for i in range(0, 93):
        u = 10 + i
        h = amp(u)*(.55 + .45*abs(sin(i*1.7)))*.7
        points.append((u, 26 + (h if i % 2 else -h)))
    line(s, screen, points, DETAIL)
    rrect(s, screen, 38, 14, 26, 24, 1.5, BOLD)
    for i, x in enumerate((12, 28, 44)):
        s.disk(x, 62, 12, 4, 4, 3, EDGE)
    for x in (66, 80, 94):
        s.box(x - 3, 56, 12, 6, 10, 2, 1, DETAIL)
