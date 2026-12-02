from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arrow2, top

DESCRIPTION = "A shared document folder lies on the desk with a raised outward-arrow tab on its edge, and an X badge stands at the tab's corner."


def draw(s):
    f = top(s, 0, 90, 0)
    f.plate([(0, 0), (120, 0), (120, 80), (70, 80), (64, 88), (30, 88), (24, 80), (0, 80)], 3)
    d = f.at(10, 8, 0)
    d.plate([(0, 0), (90, 0), (90, 64), (0, 64)], .8)
    d.rect(6, 50, 36, 7, 1.5, EDGE)
    d.rules(6, 40, [74, 60, 70, 50], 7)
    tab = f.at(0, 0, 0).raised([(120, 20), (146, 20), (146, 50), (120, 50)], 3, BOLD)
    arrow2(tab, [(124, 35), (142, 35)], BOLD, 5)
    badge(s, "x", 160, 70, 10, 12)
