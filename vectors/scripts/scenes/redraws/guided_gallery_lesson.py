from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, panel, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A gallery bench faces a large framed painting, a small lesson lectern standing beside it."


def draw(s):
    s.box(-10, -8, 0, 150, 6, 110, 1)
    frame = left_face(14, -2, 30)
    panel(s, frame, 100, 64, 4, 1.5)
    rrect(s, frame, 5, 5, 90, 54, 1, DETAIL)
    s.line([frame(10, 10), frame(34, 40), frame(52, 22), frame(72, 46), frame(90, 10)], DETAIL)
    rrect(s, frame, 70, 44, 10, 8, 4, DETAIL)
    s.line([(0, -1.9, 18), (12, -1.9, 18)], DETAIL)
    # A lectern on a post with a slanted top.
    s.box(124, 10, 0, 8, 8, 40, 1)
    s.face([(118, 24, 40), (138, 24, 40), (138, 8, 48), (118, 8, 48)], BOLD)
    s.line([(122, 20, 41.8), (132, 20, 41.8)], DETAIL)
    # Bench: a slatted seat on two block legs.
    for x in (20, 86):
        s.box(x, 46, 0, 10, 26, 18, 1)
    s.box(12, 44, 18, 94, 30, 4, 1.5)
    for y in (52, 60, 68):
        s.line([(14, y, 22), (104, y, 22)], DETAIL)
