from geometry import BOLD, EDGE, rounded
from scenes.redraws._w4 import front_surface
from scenes.redraws.saved_filter_preset import bookmark

from geometry import DETAIL
from scenes.redraws._s2 import circle, line, open_book
from scenes.redraws._s7 import magnifier_flat

DESCRIPTION = "A magnifier lies on an open notebook of saved queries, a bold ribbon bookmark hanging from its spine."


def draw(s):
    left, right = open_book(s)
    for page, offset in ((left, 0), (right, 6)):
        for i, v in enumerate((66, 50, 34, 18)):
            circle(s, page, offset + 9, v, 2.6, EDGE)
            line(s, page, [(offset + 11, v - 2), (offset + 13, v - 4)], EDGE)
            line(s, page, [(offset + 17, v), (offset + 17 + (30, 22, 34, 26)[i], v)], DETAIL)
    magnifier_flat(s, right, 34, 42, 13, handle=(1, -1.1), length=22)
    s.face([(64, 84, 8), (70, 84, 8), (70, 98, 1), (67, 95, 1.5), (64, 98, 1)], BOLD)
