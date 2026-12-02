from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, envelope, envelope_front, lean

DESCRIPTION = "A ruled reader letter unfolds up out of the mouth of an open envelope lying on the desk, its greeting line bold."


def draw(s):
    envelope(s, 0, 0, 0, 120, 76)
    f = lean(s, 12, 50, 2, 12)
    f.plate([(0, 0), (96, 0), (96, 110), (0, 110)], .8)
    f.line([(0, 56), (96, 56)], GUIDE)
    f.line([(8, 96), (40, 96)], BOLD)
    f.rules(8, 86, [80, 70, 80, 64, 76, 50, 80, 70, 40], 8, DETAIL)
    envelope_front(s, 0, 0, 0, 120, 76)
