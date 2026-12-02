from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, circ, leg, rod_x, seg, side, slab

DESCRIPTION = "Garments hang along a clothes rail, the newest consignment tagged at the front with a plus badge."

SHIRT = [(0, 0), (26, 0), (26, 34), (32, 30), (36, 38), (26, 46), (20, 46), (18, 43), (8, 43), (6, 46),
         (0, 46), (-10, 38), (-6, 30), (0, 34)]


def draw(s):
    for x in (0, 110):
        blk(s, x - 3, -18, 0, 6, 36, 3, 1.5)
        leg(s, x, 0, 3, 96, 1.6)
    rod_x(s, 0, 110, 0, 96, 1.6)
    for k in range(6):
        x = 24 + k*12
        ink = BOLD if k == 5 else EDGE
        s.tube([(x, 0, 96), (x, 0, 92)], .7, DETAIL)
        s.line([(x, -16, 86), (x, 0, 92), (x, 16, 86)], EDGE)
        at = side(x, 13, 38)
        slab(s, lambda u, v, at=at: at(u, v), SHIRT, 1, ink)
        if k == 5:
            seg(s, at, [(10, 43), (13, 40), (16, 43)], DETAIL)
            s.line([(x + 1, -6, 70), (x + 1, -10, 58)], DETAIL)
            slab(s, side(x + 1, -6, 44), [(0, 0), (10, 0), (10, 14), (5, 17), (0, 14)], .6, BOLD)
            for v in (4, 6, 8, 10):
                seg(s, side(x + 1.7, -6, 44), [(2, v), (8, v)], DETAIL)
    badge(s, "plus", 96, 18, 40, 10)
