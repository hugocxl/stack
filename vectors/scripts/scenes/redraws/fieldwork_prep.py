from scenes.redraws._s3 import BOLD, DETAIL, EDGE, drum_x, fx, fy, panel, rrect, seg, turned
from scenes.redraws._sf import left_face

DESCRIPTION = "A packed hiking backpack with a rolled mat strapped on top, a bottle in its side pocket and a checklist tag on its zip."


def draw(s):
    W, D, H = 56, 34, 76
    # Rolled mat across the top, behind the lid.
    s.box(0, 0, 0, W, D, H, 8)
    drum_x(s, -10, W + 10, D/2, H + 10, 10)
    for x in (10, W - 14):
        s.box(x, D/2 - 11, H + 8, 4, 22, 13, 1)
    s.box(-1, 2, H - 16, W + 2, D, 18, 6)
    f = fy(-1, D + 2, H - 16)
    seg(s, f, (8, 4), (W - 6, 4))
    s.box(24, D + 1, H - 22, 10, 3, 8, 1)
    # Front pocket with a zip and the tag.
    s.box(8, D, 10, W - 16, 10, 38, 5)
    p = fy(8, D + 10, 10)
    seg(s, p, (5, 30), (W - 21, 30))
    rrect(s, p, 6, 6, W - 28, 18, 3, DETAIL)
    tag = left_face(30, D + 11, 12)
    s.line([p(W - 24, 30), p(W - 22, 22)], DETAIL)
    panel(s, tag, 12, 16, .6, 1.5, BOLD)
    for v in (11, 7, 3):
        s.line([tag(2, v), tag(3.5, v - 1.5), tag(6, v + 1.5)], BOLD if v == 11 else DETAIL)
    # Side pocket and bottle on the +x side.
    turned(s, [(6, 0), (6, 26), (4, 30), (2.4, 32), (2.4, 36)], W + 4, D/2, 8)
    s.box(W - 2, D/2 - 10, 6, 10, 20, 16, 3)
    side = fx(W, D, 0)
    for u in (4, D - 4):
        seg(s, side, (u, 26), (u, H - 20))
