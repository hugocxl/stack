from scenes.redraws._s3 import BOLD, EDGE, funnel_stand, turned

DESCRIPTION = "A funnel on a lab stand leaks most of its pieces through a side spillway before they reach the beaker."


def bead(s, x, y, z, ink=EDGE):
    turned(s, [(.1, 0), (3, 2), (.1, 4)], x, y, z, ink=ink, steps=3)


def draw(s):
    x, y, z = funnel_stand(s, fill=5)
    for dx, dy in ((-10, -4), (-2, 8), (8, -2)):
        bead(s, x + dx, y + dy, z - 2)
    s.tube([(x + 15, y, 98), (x + 32, y, 92)], 3.2, BOLD)
    for dx, dz in ((36, 84), (39, 70), (42, 54), (44, 38), (47, 22)):
        bead(s, x + dx, y, dz, BOLD)
    for dx, dy in ((44, 6), (52, -4), (56, 8)):
        bead(s, x + dx, y + dy, 0)
