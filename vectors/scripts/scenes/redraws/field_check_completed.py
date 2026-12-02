from math import cos, radians, sin

from scenes.redraws._kit import badge
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, drum_x, panel, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "An inspection tag hangs from the handwheel of a pipeline gate valve, with a check badge."


def draw(s):
    drum_x(s, -50, -8, 0, 20, 9)
    s.box(-12, -10, 4, 6, 20, 32, 1)
    s.box(-6, -14, 4, 32, 28, 34, 3)
    s.box(26, -10, 4, 6, 20, 32, 1)
    end = drum_x(s, 32, 70, 0, 20, 9)
    circle(s, end, 0, 0, 5, DETAIL)
    s.tube([(10, 0, 38), (10, 0, 58)], 2.4)
    # Handwheel: a ring with spokes lying flat on top.
    s.tube([(10 + 20*cos(radians(a*10)), 20*sin(radians(a*10)), 58) for a in range(37)], 2.2)
    for a in (0, 120, 240):
        s.line([(10, 0, 58), (10 + 18*cos(radians(a + 30)), 18*sin(radians(a + 30)), 58)], EDGE)
    # The tag hangs on a string from the near side of the wheel.
    s.line([(10 + 14, 14, 58), (24, 14, 46)], DETAIL)
    tag = left_face(16, 14.5, 26)
    panel(s, tag, 16, 20, .6, 1.5, BOLD)
    circle(s, tag, 8, 16.5, 1.4, DETAIL)
    for v in (11, 8, 5):
        seg(s, tag, (3, v), (13, v))
    badge(s, "check", 60, 12, 42, 11)
