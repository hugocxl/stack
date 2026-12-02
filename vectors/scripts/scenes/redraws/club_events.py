from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, circ, rr, seg, slab, squircle, tilt

DESCRIPTION = "A club's A-frame sandwich board announces upcoming events in rows, the next one starred."


def draw(s):
    L, ang = 84, 74
    back = tilt(0, -22, 0, 180 - ang)
    s.face([(0, -22, 0), (60, -22, 0), back(60, L), back(0, L)], EDGE)
    at = tilt(0, 24, 0, ang)
    for u in (0, 56):
        s.face([at(u, 0), at(u + 4, 0), at(u + 4, L), at(u, L)], EDGE)
    slab(s, at, [(0, 0), (60, 0), (60, L), (0, L)], 2.5)
    rr(s, at, 5, 6, 50, L - 12, 1.5, EDGE)
    seg(s, at, [(14, L - 16), (46, L - 16)], EDGE)
    for k, v in enumerate((50, 36, 22)):
        rr(s, at, 10, v - 4, 8, 8, 1, BOLD if k == 0 else DETAIL)
        seg(s, at, [(22, v + 1), (46, v + 1)], BOLD if k == 0 else DETAIL)
        seg(s, at, [(22, v - 3), (38, v - 3)], DETAIL)
    from scenes.redraws._kit import glyph
    badge(s, "star", 60, 26, 64, 10)
