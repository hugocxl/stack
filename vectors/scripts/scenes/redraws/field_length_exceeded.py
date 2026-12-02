from scenes.redraws._kit import warning
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fz, keys, rrect, seg

DESCRIPTION = "A handheld label maker prints a tape strip that runs out past the label's dashed cut mark, beside a warning triangle."


def draw(s):
    W, D = 56, 96
    s.box(0, 0, 0, W, D, 18, 8)
    top = fz(0, 0, 18)
    rrect(s, top, 8, 8, W - 16, 22, 3, EDGE)
    rrect(s, top, 11, 11, W - 22, 16, 1.5, DETAIL)
    keys(s, top, 5, 6, 8, 36, 6.4, 5.4, 1.6)
    # The tape runs out of a slot on the right side.
    s.box(W, 8, 8, 70, .8, 9, .2)
    for x in range(W + 6, W + 64, 8):
        s.line([(x, 8.9, 10), (x + 4, 8.9, 10)], DETAIL)
    s.line([(W + 40, 8.9, 6), (W + 40, 8.9, 20)], GUIDE, dashed=True)
    s.line([(W + 40, 8.9, 17), (W + 70, 8.9, 17)], BOLD)
    warning(s, W + 52, 30, 0, 22)
