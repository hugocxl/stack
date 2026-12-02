from scenes.redraws._s4 import *

DESCRIPTION = "A recording microphone stands beside a consent form on a clipboard, its signature line freshly signed."


def draw(s):
    page = clipboard(s, 0, 0, 0, 96, 124)
    lines(s, page, 8, 100, [44], 6, EDGE)
    lines(s, page, 8, 88, [72, 66, 74, 58, 70, 52], 7)
    rect(s, page, 8, 34, 8, 8, 1.5, EDGE)
    mark(s, page, "check", 12, 38, 3.5, BOLD)
    lines(s, page, 22, 40, [40], 6)
    s.line([page(8, 14), page(60, 14)], DETAIL)
    path(s, page, smooth([(10, 18), (16, 24), (22, 16), (28, 22), (36, 17), (44, 21)], 3), BOLD)
    mic(s, 130, 40, 0, 50, 10)
