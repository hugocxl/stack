from math import cos, radians, sin
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import tube

DESCRIPTION = "A life ring lies on the deck with its grab rope looped around it, four reflective bands in bold."


def draw(s):
    R, r = 40, 10
    s.ring(0, 0, 0, R + r, R + r, 2*r, 2*r)
    s.line([(R*cos(radians(a)), R*sin(radians(a)), 2*r) for a in range(0, 361, 6)], DETAIL)
    for a in (-20, 70, 160, 250):
        for d in (-6, 6):
            c, q = cos(radians(a + d)), sin(radians(a + d))
            pts = [((R - r)*c, (R - r)*q, 2*r), ((R + r)*c, (R + r)*q, 2*r)]
            if -45 < a + d < 135:
                pts.append(((R + r)*c, (R + r)*q, 0))
            s.line(pts, BOLD)
    for a0 in (-10, 100):
        tube(s, [((R + r + 2)*cos(radians(a0 + d)), (R + r + 2)*sin(radians(a0 + d)), r + 4*sin(radians(d*4.5))) for d in range(0, 41, 5)], .9, EDGE)
