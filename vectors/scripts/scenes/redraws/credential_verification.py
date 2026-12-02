from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, circ, leg, lines, rbox, seal, slab, squircle, top, turned

DESCRIPTION = "A notary embosser presses a raised seal into an academic credential, with a check badge."


def draw(s):
    sheet = slab(s, top(0, 0, .8), squircle(80, 96, 1.5), .8)
    lines(s, sheet, 12, 82, (56, 40, 50), 7, DETAIL)
    seg_ = lines
    seal(s, sheet, 24, 26, 9, BOLD)
    blk(s, 40, 10, .8, 34, 30, 6, 3)
    blk(s, 64, 14, 6.8, 10, 22, 30, 3)
    rbox(s, (66, 16, 36.8), (-42, 0, -12), (0, 18, 0), (0, 0, 6), EDGE)
    turned(s, [(9, 0), (9, 3), (8, 4)], 30, 25, 18)
    leg(s, 30, 25, 22, 28, 2)
    rbox(s, (66, 18, 42.8), (-36, 0, -6), (0, 14, 0), (0, 0, 4), BOLD)
    s.tube([(28, 25, 36), (8, 25, 38)], 3, BOLD)
    badge(s, "check", 82, 86, 18, 10)
