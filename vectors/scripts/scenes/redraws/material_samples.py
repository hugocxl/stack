from scenes.redraws._s4 import *

DESCRIPTION = "Three textured material chips, timber, stone and weave, stand stepped in a slotted sample stand."


def swatch_fan(s, *, paint=False):
    """Three sample chips standing one behind another in a slotted base, the rear ones taller.

    Returns a mapping (u, v, layer) onto the foremost chip: u across it (centred), v up from
    its foot, layer toward the viewer."""
    width, length = (30, 66) if paint else (34, 72)
    gap = 9
    s.box(-width/2 - 8, -gap*2 - 6, 0, width + 16 + 40, gap*2 + 14, 8, 3)
    for i in range(3):
        y = -gap*(2 - i)
        h = length + (2 - i)*12
        at = F(-width/2 + (2 - i)*20, y + 1.6, 4)
        slab(s, at, squircle(width, h, 3), 2.6 if not paint else 1.8, EDGE)
        top = h
        if paint:
            for b in range(1, 4):
                path(s, at, [(0, top - b*15), (width, top - b*15)], DETAIL)
        elif i == 0:
            for u in (8, 17, 26):
                path(s, at, smooth([(u, top - 22), (u + 2, top - 15), (u - 2, top - 8), (u, top - 3)], 3), DETAIL)
        elif i == 1:
            for u, v, r in ((8, 10, 1.3), (18, 13, 2), (26, 8, 1.4), (12, 4, 1.6), (24, 16, 1.2)):
                circle(s, at, u, top - v, r, DETAIL)
        else:
            for u in (8, 17, 26):
                path(s, at, [(u, top - 30), (u, top - 4)], DETAIL)
            for v in (8, 16, 24):
                path(s, at, [(4, top - v), (width - 4, top - v)], DETAIL)
    s.box(-width/2 - 8, 6, 0, width + 56, 2, 10, 1)

    def point(u, v, layer=0):
        return (u, 1.6 + layer, 4 + v)
    return point


def draw(s):
    swatch_fan(s)
