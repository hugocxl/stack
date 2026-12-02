from math import sin

from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, smartphone

DESCRIPTION = "A smartphone in a desk stand lists three voice profiles, the selected one showing a bold waveform, with a check badge beside it."


def draw(s):
    g = smartphone(s, 0, 0, 0, 52, 100)
    for i, v in enumerate((72, 50, 28)):
        sel = i == 1
        g.rect(4, v - 8, 38, 16, 3, BOLD if sel else DETAIL)
        g.circle(11, v, 3, EDGE)
        if sel:
            g.line([(18 + t*.5, v + (5 if t % 4 == 2 else -4 if t % 4 == 0 else 0)*abs(sin(t/5))) for t in range(0, 44)], BOLD)
        else:
            g.rules(18, v + 1, [18], 4, GUIDE)
    badge(s, "check", 64, 2, 60, 12)
