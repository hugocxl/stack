from geometry import DETAIL, EDGE
from scenes.redraws._s1 import BOLD, blk, circ, front, leg, rr, seg, side, slab, squircle

DESCRIPTION = "A bus shelter with a bench and glass back wall carries a lit route-map panel on its open end."


def bus_pictogram(s, x, y, z, k, ink=EDGE):
    outline = [(-9, -7), (-9, 6), (-7, 9), (7, 9), (9, 6), (9, -7),
               (6, -7), (6, -10), (2.5, -10), (2.5, -7), (-2.5, -7),
               (-2.5, -10), (-6, -10), (-6, -7), (-9, -7)]
    s.line([(x + a * k, y, z + b * k) for a, b in outline], ink)
    s.line([(x + a * k, y, z + b * k) for a, b in
            ((-6, 5), (6, 5), (6, -1), (-6, -1), (-6, 5))], ink)
    for a in (-5, 5):
        s.line([(x + a * k, y, z - 4 * k), (x + (a + 1.4) * k, y, z - 4 * k)], ink)



def draw(s):
    back = front(0, 0, 3)
    slab(s, back, [(0, 0), (96, 0), (96, 70), (0, 70)], 1.5)
    for u in (32, 64):
        seg(s, back, [(u, 0), (u, 70)], DETAIL)
    seg(s, back, [(0, 40), (96, 40)], DETAIL)
    for x in (0, 96):
        leg(s, x, 0, 0, 76, 1.8)
    for x in (12, 80):
        blk(s, x, 3, 0, 4, 9, 14, .6)
    blk(s, 6, 2, 14, 84, 12, 2.5, 1)
    leg(s, 96, 24, 0, 74, 1.8)
    blk(s, -4, -5, 76, 104, 34, 3, 1.5)
    panel = side(96, 22, 10)
    slab(s, panel, squircle(20, 46, 2), 3, BOLD)
    rr(s, panel, 2.5, 2.5, 15, 41, 1, DETAIL)
    route = [(6, 7), (6, 18), (12, 24), (12, 34), (15, 40)]
    seg(s, panel, route, EDGE)
    for u, v in route[::2]:
        circ(s, panel, u, v, 1.4, EDGE)
    circ(s, panel, 12, 24, 2.4, BOLD)
