from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import ground, line, rows, sheet

DESCRIPTION = "Itemized expense receipts are stacked on a desk spike, the top one ruling off its total in bold, with a clock badge for the pending payout."


def draw(s):
    s.disk(0, 0, 0, 24, 24, 5)
    s.ellipse(0, 0, 5, 18, 18, DETAIL)
    for i, (dx, dy) in enumerate(((-4, 3), (3, -2), (0, 0))):
        z = 10 + i*7
        sheet(s, ground(-24 + dx, 34 + dy, z), 48, 68, .6, 0 if i < 2 else 0, EDGE if i == 2 else DETAIL)
    top = ground(-24, 34, 24.6)
    line(s, top, [(14, 60), (34, 60)], EDGE)
    for v in (52, 46, 40, 20, 14):
        line(s, top, [(6, v), (26, v)], DETAIL)
        line(s, top, [(34, v), (42, v)], DETAIL)
    line(s, top, [(6, 8), (42, 8)], BOLD)
    line(s, top, [(30, 4), (42, 4)], BOLD)
    s.tube([(0, 0, 5), (0, 0, 52)], 1.2)
    s.line([(0, 0, 52), (0, 0, 56)], EDGE)
    badge(s, "clock", 38, -20, 44, 12)
