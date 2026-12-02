from geometry import rounded
from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, lean

DESCRIPTION = "A tablet leaning in a folio stand shows a landscape preview above greyed playback controls, with a lock badge over the controls."


def draw(s):
    s.box(-6, -30, 0, 152, 40, 4, 3)
    tab = lean(s, 0, 4, 4, 14)
    tab.plate(rounded(0, 0, 140, 96, 8), 6)
    tab.rect(5, 5, 130, 86, 5, DETAIL)
    tab.rect(12, 30, 116, 54, 2, EDGE)
    tab.line([(12, 30), (40, 60), (60, 44), (86, 70), (128, 36)], DETAIL)
    tab.circle(108, 70, 5, DETAIL)
    tab.line([(12, 20), (128, 20)], GUIDE, dashed=True)
    tab.loop([(60, 10), (60, 18), (67, 14)], GUIDE)
    tab.line([(76, 10), (76, 18)], GUIDE)
    tab.line([(80, 10), (80, 18)], GUIDE)
    badge(s, "lock", 72, 14, 20, 11)
