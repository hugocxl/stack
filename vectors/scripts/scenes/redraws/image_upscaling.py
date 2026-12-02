from scenes.redraws._s4 import *

DESCRIPTION = "A small print lies on the corner of a much larger enlargement of the same landscape, a diagonal arrow between their far corners."


def draw(s):
    big = sheet(s, 0, 0, 0, 140, 100, fold=0, depth=1.6, ink=BOLD)
    photo(s, big, 6, 6, 128, 88, EDGE)
    small = sheet(s, -6, 58, 1.6, 52, 38, fold=0, depth=2.4)
    photo(s, small, 3, 3, 46, 32, DETAIL)
    g = G(0, 100, 1.6)
    s.line([g(46, 32), g(134, 94)], GUIDE, dashed=True)
    arrow2d(s, G(0, 100, 1.7), [(60, 48), (100, 76)], BOLD, 7)
