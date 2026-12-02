from scenes.redraws._s4 import *

DESCRIPTION = "A magnifier is held over the signature of a medical consent form clipped to a board, a cross in its header."


def draw(s):
    page = clipboard(s, 0, 0, 0, 100, 130)
    cross(s, page, 16, 102, 7, EDGE)
    lines(s, page, 30, 106, [40, 30], 6, EDGE)
    lines(s, page, 8, 86, [74, 70, 78, 60, 72, 66], 7)
    s.line([page(40, 18), page(82, 18)], DETAIL)
    path(s, page, smooth([(42, 22), (48, 28), (54, 20), (62, 26), (72, 21)], 3), EDGE)
    magnifier(s, 70, 60, 46, 22, 32, BOLD)
