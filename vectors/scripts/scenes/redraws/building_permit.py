from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, lines, rr, seg, slab, squircle, top, turned

DESCRIPTION = "A rubber stamp lifts off a building permit after leaving a round approval seal beside its house plan."


def draw(s):
    sheet = slab(s, top(0, 0, 1.2), squircle(76, 98, 3), 1.2)
    rr(s, sheet, 6, 6, 64, 86, 1.5, DETAIL)
    # House elevation on the plan, upright as drawn on paper.
    seg(s, sheet, [(12, 40), (12, 18), (38, 18), (38, 40), (25, 52), (12, 40), (38, 40)], EDGE)
    rr(s, sheet, 21, 18, 8, 12, .8, DETAIL)
    lines(s, sheet, 46, 80, (18, 14, 18, 10), 6)
    lines(s, sheet, 12, 80, (26, 20), 6)
    # The fresh seal under the lifted stamp.
    circ(s, sheet, 54, 32, 12, BOLD)
    circ(s, sheet, 54, 32, 8.5, DETAIL)
    seg(s, sheet, [(49, 32), (52.5, 28.5), (59, 35)], BOLD)
    # The stamp: a square foot block, a turned neck and a round knob.
    x, y, z = 62 - 11, 10 - 11, 34
    blk(s, x, y, z, 22, 22, 7, 2.5)
    s.box(x + 2, y + 2, z - 3, 18, 18, 3, 2)
    turned(s, [(6, 0), (5, 4), (3.5, 10), (3.5, 16), (8, 20), (10, 25), (8.5, 31), (0.2, 33)], 62, 10, z + 7)
