from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, circ, front, rod_x, rr, seg, slab, smooth, squircle

DESCRIPTION = "Three clinic ID badges hang from a wall rail, marked with a medical cross, a capsule and a heart."


def mark(s, at, kind, ink):
    if kind == "cross":
        pts = [(-2, -6), (2, -6), (2, -2), (6, -2), (6, 2), (2, 2), (2, 6), (-2, 6), (-2, 2), (-6, 2), (-6, -2), (-2, -2)]
        seg(s, at, [(u + 12, v + 22) for u, v in pts + pts[:1]], ink)
    elif kind == "capsule":
        rr(s, at, 5, 19, 14, 6, 3, ink)
        seg(s, at, [(12, 19), (12, 25)], ink)
    else:
        from math import cos, radians, sin
        heart = [(16*sin(radians(a))**3/3.2 + 12, (13*cos(radians(a)) - 5*cos(radians(2*a)) - 2*cos(radians(3*a)) - cos(radians(4*a)))/3.2 + 22) for a in range(0, 361, 10)]
        seg(s, at, heart, ink)


def draw(s):
    for x in (2, 98):
        blk(s, x - 3, -6, 58, 6, 6, 8, 1)
    rod_x(s, -2, 104, -2, 62, 1.6)
    for i, (x, kind) in enumerate(((10, "cross"), (40, "capsule"), (70, "heart"))):
        ink = BOLD if i == 1 else EDGE
        z0 = 14 + (4 if i == 1 else 0)
        s.line([(x + 12, -2, 61), (x + 12, 0, z0 + 36)], DETAIL)
        clip = front(x + 9, 0.5, z0 + 33)
        slab(s, clip, squircle(6, 5, 1), 1, EDGE)
        at = front(x, 1, z0)
        slab(s, at, squircle(24, 34, 3), 1.4, ink)
        rr(s, at, 8, 29, 8, 2, 1, DETAIL)
        mark(s, at, kind, ink)
        seg(s, at, [(5, 10), (19, 10)])
        seg(s, at, [(7, 6), (17, 6)])
