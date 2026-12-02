from math import cos, radians, sin
from geometry import BOLD, DETAIL
from scenes.redraws._s6 import Face

DESCRIPTION = "A stack of film reel canisters holds recorded performances, the top can opened to show its reel in bold."


def draw(s):
    for k in range(4):
        s.disk(0, 0, k*8, 40, 40, 6.6)
        s.disk(0, 0, k*8 + 6.6, 38.5, 38.5, 1.4)
    t = Face(s, (0, 0, 32))
    s.disk(40, 30, 0, 40, 40, 5)
    reel = Face(s, (40, 30, 5))
    reel.oval(0, 0, 34, 34, BOLD)
    reel.oval(0, 0, 7, 7, BOLD)
    for a in range(0, 360, 60):
        reel.oval(18*cos(radians(a)), 18*sin(radians(a)), 6, 6, DETAIL)
    reel.oval(0, 0, 24, 24, DETAIL)
    t.oval(0, 0, 30, 30, DETAIL)
    t.line([(-14, -6), (14, -6)], DETAIL)
