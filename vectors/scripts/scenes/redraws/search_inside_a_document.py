from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, open_book, rrect
from scenes.redraws._s7 import magnifier_flat

DESCRIPTION = "A magnifier lies over an open document, its lens centred on one match outlined in bold among the ruled lines."


def draw(s):
    left, right = open_book(s)
    for page, offset in ((left, 0), (right, 6)):
        for i, v in enumerate((70, 62, 54, 46, 38, 30, 22, 14)):
            line(s, page, [(offset + 6, v), (offset + 6 + (46, 40, 48, 36, 44, 30, 46, 38)[i], v)], DETAIL)
    rrect(s, right, 18, 34, 20, 8, 2, BOLD)
    magnifier_flat(s, right, 28, 38, 15, handle=(1, -1.2), length=24, ink=EDGE)
