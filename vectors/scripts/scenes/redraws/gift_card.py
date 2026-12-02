from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, panel, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A gift card with a ribbon band lifts up out of its fitted paper sleeve."


def draw(s):
    W = 90
    s.box(0, 0, 0, W, 4, 58, 1)
    card = left_face(6, 4.6, 26)
    panel(s, card, W - 12, 52, 1, 4, BOLD)
    for u in (22, 26):
        seg(s, card, (u, 0), (u, 52), BOLD)
    seg(s, card, (40, 40), (70, 40))
    seg(s, card, (40, 34), (60, 34))
    rrect(s, card, 50, 8, 20, 12, 2, DETAIL)
    # The sleeve front, with a thumb notch.
    s.box(0, 6, 0, W, 2, 46, 1)
    f = fy(0, 8, 0)
    rrect(s, f, 6, 6, 30, 10, 1.5, DETAIL)
    seg(s, f, (6, 22), (40, 22))
    s.line([f(W/2 - 10, 46), f(W/2 - 6, 40), f(W/2 + 6, 40), f(W/2 + 10, 46)], EDGE)
