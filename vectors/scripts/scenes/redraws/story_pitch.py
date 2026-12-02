from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, envelope, envelope_front, lean

DESCRIPTION = "A short manuscript with a title block peeks out of an open mailing envelope, and a send badge stands at its corner."


def draw(s):
    envelope(s, 0, 0, 0, 120, 76)
    f = lean(s, 16, 50, 2, 14)
    f.plate([(0, 0), (86, 0), (86, 80), (0, 80)], 2.4)
    f.rect(8, 60, 50, 10, 1.5, BOLD)
    f.rules(8, 50, [70, 60, 66, 40], 7, DETAIL)
    envelope_front(s, 0, 0, 0, 120, 76)
    badge(s, "arrow", 128, 70, 14, 12)
