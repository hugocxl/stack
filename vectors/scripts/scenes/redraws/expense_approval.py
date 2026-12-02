from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fz, oval, rrect, seg, turned

DESCRIPTION = "A rubber stamp stands beside an expense slip that already carries its stamped check mark."


def draw(s):
    slip = fz(0, 0, 0)
    teeth = [(0, 0)] + [(i*4 + 2, -1.6 if i % 2 == 0 else 0) for i in range(11)] + [(44, 0), (44, 70), (0, 70)]
    s.face([slip(u, v) for u, v in teeth], EDGE)
    for k, v in enumerate((8, 13, 18, 23, 28)):
        seg(s, slip, (5, v), (24, v), DETAIL)
        seg(s, slip, (32, v), (39, v), DETAIL)
    seg(s, slip, (5, 34), (39, 34), DETAIL)
    rrect(s, slip, 6, 42, 32, 22, 3, BOLD)
    s.line([slip(13, 52), slip(19, 58), slip(31, 46)], BOLD)
    # The stamp: a block base with a turned wooden handle.
    s.box(56, 26, 0, 26, 18, 4, 1, ink=DETAIL)
    s.box(55, 25, 4, 28, 20, 8, 2)
    turned(s, [(5, 0), (4, 6), (3.2, 14), (5.5, 20), (6.5, 25), (4.5, 29), (.1, 30)], 69, 35, 12)
