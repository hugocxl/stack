from math import cos, radians, sin

from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, bubble, front

DESCRIPTION = "A thick rating speech-bubble stand shows three stars, and a feedback tag hangs on a string from its upper corner."


def draw(s):
    s.box(-6, -20, 0, 130, 28, 6, 3)
    b = front(s, 0, 0, 6)
    b.plate(bubble(110, 70, 12, .25), 10)
    for k in range(3):
        cx, cy = 26 + k*28, 40
        b.loop([(cx + (10 if i % 2 == 0 else 4)*cos(radians(90 + 36*i)), cy + (10 if i % 2 == 0 else 4)*sin(radians(90 + 36*i))) for i in range(10)], BOLD if k < 2 else DETAIL)
    s.line([(104, 2, 76), (116, 4, 60), (118, 6, 50)], EDGE)
    t = front(s, 106, 8, 18)
    t.plate([(0, 0), (24, 0), (24, 26), (12, 34), (0, 26)], 1.4, BOLD)
    t.circle(12, 27, 2, DETAIL)
    t.rules(5, 16, [14, 10], 5)
