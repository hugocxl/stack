from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, seg
from scenes.redraws._kit import coin

DESCRIPTION = "A wall clock has the span from ten to noon marked as a bold wedge of chosen meeting hours."


def draw(s):
    coin(s, 0, 0, 0, 46, 7)
    face = front(0, .1, 0)
    circ(s, face, 0, 0, 41, DETAIL)
    for h in range(12):
        a = radians(90 - h*30)
        r0 = 34 if h % 3 else 31
        seg(s, face, [(r0*cos(a), r0*sin(a)), (38*cos(a), 38*sin(a))], EDGE)
    wedge = [(0, 0)] + [(36*cos(radians(a)), 36*sin(radians(a))) for a in range(90, 151, 5)] + [(0, 0)]
    seg(s, face, wedge, BOLD)
    for a in range(95, 150, 8):
        seg(s, face, [(12*cos(radians(a)), 12*sin(radians(a))), (33*cos(radians(a)), 33*sin(radians(a)))], DETAIL)
    seg(s, face, [(0, 0), (20*cos(radians(150)), 20*sin(radians(150)))], EDGE)
    seg(s, face, [(0, 0), (30*cos(radians(80)), 30*sin(radians(80)))], EDGE)
    circ(s, face, 0, 0, 2, EDGE)
