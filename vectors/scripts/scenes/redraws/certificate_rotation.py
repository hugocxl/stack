from math import cos, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, arrow, certificate_face, cyl, frame, front, side

DESCRIPTION = "Two framed certificates stand at right angles on a turntable that turns the new one out to face the room."


def draw(s):
    cyl(s, 0, 0, 0, 52, 6)
    s.ellipse(0, 0, 6, 44, 44, DETAIL)
    arrow(s, [(44*cos(a/20), 44*sin(a/20), 6) for a in range(2, 30)], EDGE, head=6)
    a = side(-38, 38, 6)
    inner = frame(s, a, 74, 58, 3)
    certificate_face(s, inner, 68, 52)
    b = front(-36, -38, 6)
    inner = frame(s, b, 74, 58, 3, BOLD)
    certificate_face(s, inner, 68, 52, BOLD, BOLD)
