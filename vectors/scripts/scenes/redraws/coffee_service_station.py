from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, front, leg, rr, seg, turned

DESCRIPTION = "A coffee urn with a bold tap stands on a service cart beside stacked cups and a drip tray."


def draw(s):
    for x, y in ((4, 4), (96, 4), (4, 46), (96, 46)):
        leg(s, x, y, 4, 40, 1.4)
        cyl(s, x, y, 0, 3, 4)
    blk(s, 0, 0, 16, 100, 50, 2, 1.5)
    blk(s, 0, 0, 40, 100, 50, 3, 1.5)
    turned(s, [(14, 0), (16, 3), (16, 42), (14, 46), (12, 48), (13, 50), (4, 54), (4, 57), (.2, 58)], 34, 22, 43)
    for z in (52, 74):
        s.ellipse(34, 22, z, 16, 16, DETAIL, -60, 150)
    s.box(42, 34, 50, 6, 10, 6, 1.5)
    s.tube([(45, 44, 53), (45, 44, 47)], 1.6, BOLD)
    s.tube([(45, 40, 57), (45, 44, 62)], 1.2, BOLD)
    blk(s, 36, 38, 43, 18, 12, 2, 1)
    for k in range(6):
        cyl(s, 76, 22, 43 + k*3, 6.5 - (0 if k else .5), 3)
    turned(s, [(4.5, 0), (6.5, 14)], 76, 22, 61)
    s.ellipse(76, 22, 75, 6.5, 6.5, EDGE)
    for k in range(3):
        cyl(s, 62 + k*12, 40, 19, 4.5, 8)
