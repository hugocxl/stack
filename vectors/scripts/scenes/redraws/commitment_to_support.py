from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, leg, rod_x, circ, top
from scenes.redraws._sf import plate, right_face, smooth, squircle

DESCRIPTION = "A support headset hangs ready on its desk stand, its boom microphone swung down to the speaking position."


def draw(s):
    cyl(s, 0, 0, 0, 18, 3)
    circ(s, top(0, 0, 3), 10, 0, 1.6, BOLD)
    leg(s, 0, 0, 3, 62, 2)
    rod_x(s, -12, 12, 0, 66, 5)
    from math import cos, radians, sin
    R, cz = 30, 40
    band = [(R*cos(radians(a)), 0, cz + R*1.0*sin(radians(a))) for a in range(0, 181, 6)]
    left = right_face(-R - 4, 8, cz - 22)
    plate(s, left, squircle(14, 26, 7), 8, (1, 0, 0))
    s.tube(band, 3, EDGE)
    boom = smooth([(R + 2, 2, cz - 8), (R + 4, 12, cz - 20), (R - 6, 22, cz - 28), (R - 20, 24, cz - 30)], 6)
    right = right_face(R + 4, 8, cz - 22)
    plate(s, right, squircle(14, 26, 7), 8, (-1, 0, 0))
    s.tube([(R + 6, 2, cz - 8), (R + 6, 14, cz - 20), (R + 6, 24, cz - 28)], 1.5, BOLD)
    s.tube([(R + 6, 24, cz - 28), (R + 6, 30, cz - 28)], 3, BOLD)
    inner = [right(u + 4, v + 4) for u, v in squircle(6, 18, 3)]
    s.line(inner + inner[:1], DETAIL)
