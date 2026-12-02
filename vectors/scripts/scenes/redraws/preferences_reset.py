from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import badge, wedge

DESCRIPTION = "A mixing console's faders all rest at their marked default, one fader cap in bold, beside a check badge."


def draw(s):
    top = wedge(s, 0, 0, 0, 120, 70, 8, 22)
    for i in range(6):
        u = 12 + i*19
        top.line([(u, 10), (u, 56)], DETAIL)
        top.line([(u - 4, 33), (u + 4, 33)], DETAIL)
        top.raise_(u - 4, 30, 8, 6, 3, 1.5, BOLD if i == 2 else EDGE)
        top.oval(u, 64, 3, 3, DETAIL)
    badge(s, "check", 138, 64, 16, 13)
