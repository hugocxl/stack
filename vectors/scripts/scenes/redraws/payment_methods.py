from shapely.geometry import MultiPoint

from geometry import DETAIL, EDGE, oval, project, rounded
from scenes.redraws._kit import coin

def card_face(s):
    """Draw a payment-size card in a shallow tilt and return its face mapping."""
    def point(x, y):
        return x, y, 5 + (58 - y) * .43

    outline = [point(x, y) for x, y in rounded(0, 0, 94, 58, 6)]
    bottom = [(x, y, z - 5) for x, y, z in outline]
    # Draw the silhouette of the extruded card, leaving its upper face crisp.
    hull = MultiPoint([project(p) for p in outline + bottom]).convex_hull
    s.layers.append((hull.boundary, hull, EDGE))
    s.face(outline, EDGE)
    return point


def chip_card(s):
    point = card_face(s)
    chip = rounded(12, 12, 24, 19, 4)
    s.line([point(x, y) for x, y in chip + chip[:1]], EDGE)
    for y in (18, 24):
        for x in (12, 29):
            s.line([point(x, y), point(x + 7, y)], DETAIL)
    s.line([point(24, 12), point(24, 31)], DETAIL)
    for x, y, width in ((13, 43, 35), (13, 49, 22), (68, 44, 13)):
        s.line([point(x, y), point(x + width, y)], DETAIL)


# Redrawn as a true isometric drawing.
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, chip, front, panel

DESCRIPTION = "A leather card sleeve holds three payment cards standing in staggered slots, the front card's chip in bold."


def draw(s):
    for k, (dx, h) in enumerate(((24, 58), (12, 54), (0, 50))):
        c = panel(s, dx, 3 + k*5, 0, 70, h, 1.4, 4, BOLD if k == 2 else EDGE)
        if k == 2:
            chip(c, 44, h - 19, 14, 11)
            c.box(44, h - 19, 14, 11, 1.8, BOLD)
        else:
            c.line([(48, h - 8), (64, h - 8)], DETAIL)
    block(s, -4, 0, 0, 102, 20, 22, 4)
    f = front(s, -4, 20, 0)
    f.line([(4, 18), (98, 18)], DETAIL, dashed=True)
    f.line([(4, 4), (98, 4)], DETAIL, dashed=True)
