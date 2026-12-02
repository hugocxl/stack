from geometry import DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._w5 import printed_stroke, receipt_face, receipt_total, ruled_amounts


# Redrawn as a true isometric drawing.
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import circle, sheet

DESCRIPTION = "Paid receipts are impaled on a desk spike, the top one stamped with a bold check."


def draw(s):
    s.disk(0, 0, 0, 24, 24, 5)
    s.line([(0, 0, 5), (0, 0, 14)], EDGE)
    levels = (14, 22, 30)
    offsets = ((-26, -14), (-12, -30), (-20, -22))
    for k, zz in enumerate(levels):
        dx, dy = offsets[k]
        f = sheet(s, dx, dy, zz, 36, 52, .8)
        f.rows(6, 46, (22, 16, 20), 5)
        if k == 2:
            f.rows(6, 30, (24, 24), 5)
            f.loop([(24 + a, 10 + b) for a, b in circle(6)], BOLD)
            f.glyph("check", 24, 10, 4, BOLD)
        if k < 2:
            s.line([(0, 0, zz + .8), (0, 0, levels[k + 1])], EDGE)
    s.tube([(0, 0, 30.8), (0, 0, 50)], .9, EDGE)
