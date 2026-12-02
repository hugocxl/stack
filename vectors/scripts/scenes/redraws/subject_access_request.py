from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, profile, top

DESCRIPTION = "A tabbed personal dossier lies closed with a profile window on its cover and an elastic band, with a downward arrow badge at its opening edge."


def draw(s):
    f = top(s, 0, 110, 0)
    f.plate([(0, 0), (120, 0), (120, 100), (86, 100), (80, 108), (50, 108), (44, 100), (0, 100)], 6)
    w = f.key(14, 46, 52, 40, 1, 3)
    profile(w, 40, 66, 13, BOLD)
    f.rules(14, 34, [60, 46], 7, DETAIL)
    f.line([(100, 0), (100, 100)], EDGE)
    f.line([(104, 0), (104, 100)], EDGE)
    badge(s, "down", 124, 70, 14, 12)
