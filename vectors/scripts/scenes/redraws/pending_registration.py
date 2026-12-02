from geometry import BOLD, DETAIL
from scenes.redraws._s6 import clipboard, hourglass

DESCRIPTION = "A registration form on a clipboard waits beside an hourglass whose sand is still running."


def draw(s):
    f = clipboard(s, 0, 0, 0, 66, 88)
    for j, w in enumerate((40, 40, 40, 24)):
        f.line([(6, 18 + j*14), (6 + w, 18 + j*14)], DETAIL)
        f.box(6, 9 + j*14, 44, 8, 1.2, DETAIL)
    hourglass(s, 92, 50, 0, 13, 46)
