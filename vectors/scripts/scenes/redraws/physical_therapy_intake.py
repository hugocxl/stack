from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import clipboard, hcyl

DESCRIPTION = "An intake form on a clipboard maps a knee with the sore spot circled in bold, beside a strapped knee brace."


def draw(s):
    f = clipboard(s, 0, 0, 0, 70, 92)
    f.loop([(20, 14), (30, 14), (31, 30), (36, 38), (34, 46), (26, 48), (20, 44), (18, 36), (21, 30)], EDGE)
    f.line([(22, 50), (21, 72)], EDGE)
    f.line([(32, 50), (33, 72)], EDGE)
    f.oval(27, 40, 7, 7, BOLD)
    for j in range(3):
        f.box(44, 18 + j*10, 5, 5, 1, DETAIL)
        f.line([(52, 20.5 + j*10), (62, 20.5 + j*10)], DETAIL)
    hcyl(s, 112, -10, 14, 14, 60, "y")
    for y in (18, 50):
        hcyl(s, 112, -10 + y, 14, 15, 6, "y")
    s.line([(112 + 14.5*__import__("math").cos(a/57.3), 24, 14 + 14.5*__import__("math").sin(a/57.3)) for a in range(-60, 241, 10)], DETAIL)
