from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fz, rrect, seg

DESCRIPTION = "A pen drawing tablet lies flat with a sketch on its active area and its stylus raised over a bold stroke."


def draw(s):
    W, D = 130, 86
    s.box(0, 0, 0, W, D, 5, 5)
    top = fz(0, 0, 5)
    rrect(s, top, 22, 8, W - 30, D - 16, 2, EDGE)
    for k in range(4):
        rrect(s, top, 6, 10 + k*14, 10, 10, 2, DETAIL)
    s.line([top(32, 66), top(48, 30), top(62, 48), top(76, 24), top(92, 52)], DETAIL)
    s.line([top(92, 52), top(108, 34)], BOLD)
    # Stylus: a slim tube leaning from the stroke's end.
    s.tube([(108, 34, 7), (126, 70, 64)], 2.2)
    s.tube([(108, 34, 7), (111, 40, 16)], 1.2, BOLD)
