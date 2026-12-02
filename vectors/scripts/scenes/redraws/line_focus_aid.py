from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._w3 import Surface

DESCRIPTION = "A reading ruler lies across an open book, its clear window framing one crisp line while the others fade."


def reading_book(s):
    """An open book resting on its covers, with a shallow valley at the spine."""
    left = Surface(s, (0, 62, 5), rise=(-.63, .67), back=(0, -.67, -.63))
    right = Surface(s, left.point(41, 0), rise=left.rise, back=left.back)
    left.plate([(0, 2), (9, 0), (36, 1), (41, 6), (41, 68), (35, 72), (8, 71), (0, 68)], 6)
    right.plate([(0, 6), (7, 3), (37, 5), (47, 2), (47, 68),
                 (39, 72), (8, 71), (0, 68)], 6)
    left.stroke([(4, 5), (35, 4), (39, 7)], DETAIL)
    right.stroke([(5, 7), (38, 11), (43, 9)], DETAIL)
    return left, right


def draw(s):
    from scenes.redraws._s4 import book_open, lines, path, G, slab, squircle, rect
    left, right = book_open(s, 0, 0, 0, 180, 120, 6)
    lines(s, left, 10, 104, [64, 58, 66, 52, 62, 60, 48, 66, 56, 40], 9, GUIDE)
    lines(s, right, 10, 104, [64, 58, 66, 52], 9, GUIDE)
    lines(s, right, 10, 68, [66], 9, BOLD)
    lines(s, right, 10, 59, [60, 52, 64], 9, GUIDE)
    ruler = G(90, 120 - 52, 13)
    slab(s, ruler, squircle(104, 24, 3), 1.4, EDGE)
    rect(s, ruler, 6, 8, 80, 9, 1.5, DETAIL)
