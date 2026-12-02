from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fy, key_card, rrect, seg
from scenes.redraws._sf import left_face, plate

DESCRIPTION = "A key card hangs over the narrow slot of a key return box, a folded receipt left beside it."


def draw(s):
    W, D, H = 60, 40, 70
    s.box(0, 0, 0, W, D, H, 3)
    s.box(-2, -2, H, W + 4, D + 4, 4, 1.5)
    s.box(14, 16, H + 4, 32, 4, .5, .3, ink=DETAIL)
    f = fy(0, D, 0)
    rrect(s, f, 8, 8, W - 16, H - 28, 2, DETAIL)
    rrect(s, f, W/2 - 6, H - 14, 12, 6, 1.5, EDGE)
    # The card hovering upright over the slot.
    card = left_face(16, 18, H + 16)
    plate(s, card, [(0, 0), (28, 0), (28, 18), (0, 18)], .8, (0, -1, 0), BOLD)
    s.line([card(3, 12), card(10, 12)], DETAIL)
    s.line([card(3, 4), card(25, 4)], DETAIL)
    s.line([(30, 18, H + 6), (30, 18, H + 14)], GUIDE, dashed=True)
    # The receipt, folded, on the ground beside the box.
    s.face([(W + 10, 20, 0), (W + 40, 20, 0), (W + 40, 50, 0), (W + 10, 50, 0)], EDGE)
    s.face([(W + 10, 20, 0), (W + 40, 20, 0), (W + 40, 20 - 2, 8), (W + 10, 20 - 2, 8)], EDGE)
    for v in (26, 32, 38):
        s.line([(W + 14, v, 0), (W + 32, v, 0)], DETAIL)
