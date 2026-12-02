from math import cos, radians, sin

from scenes.redraws._s3 import BOLD, DETAIL, EDGE, oval, panel, plate
from scenes.redraws._sf import left_face

DESCRIPTION = "A thick solid crescent plate stands proud in front of a finely perforated backing plate."


def draw(s):
    back = left_face(0, 0, 0)
    panel(s, back, 110, 90, 3, 2)
    for i in range(1, 22):
        for j in range(1, 18):
            s.line([back(i*5 + a, j*5 + b) for a, b in oval(0, 0, .6, .6, count=8)], DETAIL)
    front = left_face(0, 16, 0)
    crescent = [(55 + 32*cos(radians(a)), 45 + 32*sin(radians(a))) for a in range(40, 321, 5)]
    crescent += [(68 + 26*cos(radians(a)), 49 + 26*sin(radians(a))) for a in range(250, 109, -5)]
    s.box(50, 3, 40, 10, 13, 10, 1)
    plate(s, front, crescent, 8, (0, -1, 0), BOLD)
