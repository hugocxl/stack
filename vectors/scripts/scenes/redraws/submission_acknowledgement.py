from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, top

DESCRIPTION = "A signed filing form lies in an inbox tray with a received-stamp mark beside its signature, and a check badge on its right edge."


def draw(s):
    s.box(-8, -8, 0, 108, 136, 14, 3)
    p = top(s, 0, 120, 6)
    p.plate([(0, 0), (92, 0), (92, 112), (84, 120), (0, 120)], 1)
    p.rect(8, 100, 40, 8, 1.5, EDGE)
    for i in range(5):
        p.rect(8, 82 - i*11, 76, 7, 1.5, DETAIL)
    p.line([(8, 16), (48, 16)], DETAIL)
    p.line([(10 + t, 19 + 3*((t*5) % 7 > 3)) for t in range(0, 34, 2)], EDGE)
    p.rect(56, 10, 28, 16, 3, BOLD)
    p.rules(60, 20, [20, 14], 5, BOLD)
    badge(s, "check", 100, 60, 18, 12)
