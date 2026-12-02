from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import line, open_book

DESCRIPTION = "An open style guide with index tabs shows the same rhythm of short and long text strokes on both facing pages."

RHYTHM = (44, 30, 40, 18, None, 42, 26, 38, 14)


def draw(s):
    left, right = open_book(s, tabs=3)
    for page, offset in ((left, 0), (right, 6)):
        line(s, page, [(offset + 6, 74), (offset + 30, 74)], EDGE)
        v = 64
        for i, w in enumerate(RHYTHM):
            if w:
                line(s, page, [(offset + 6, v), (offset + 6 + w, v)], BOLD if i == 3 else DETAIL)
            v -= 6.5
