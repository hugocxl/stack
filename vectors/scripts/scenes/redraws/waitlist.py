from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, Frame, barcode, front, rod, side

DESCRIPTION = "A take-a-number dispenser pushes a numbered queue ticket out of its slot, with a clock badge on its face."


def draw(s):
    s.box(0, 0, 0, 70, 60, 26, 4)
    rod(s, (35, 30, 26), (35, 30, 70), 4)
    s.box(4, 6, 70, 62, 48, 48, 10)
    face = front(s, 4, 54, 70)
    face.circle(31, 30, 12, DETAIL)
    face.rect(14, 6, 34, 5, 2, EDGE)
    tongue = Frame(s, (18, 54, 76), (1, 0, 0), (0, 1, 0))
    tongue.plate([(0, 0), (26, 0), (26, 34), (22, 38), (18, 34), (14, 38), (10, 34), (6, 38), (2, 34), (0, 36)], 1, BOLD)
    tongue.line([(2, 12), (24, 12)], DETAIL, dashed=True)
    barcode(tongue, 4, 16, 18, 8)
    badge(s, "clock", 68, 60, 108, 11)
