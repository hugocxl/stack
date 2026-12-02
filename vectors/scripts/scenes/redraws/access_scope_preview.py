from scenes.redraws._s0 import BOLD, EDGE, circle, key_cabinet, ring_plate, tube, xz

DESCRIPTION = "A magnifying glass held in front of an open key cabinet frames the keys of one row."


def draw(s):
    key_cabinet(s, missing={(2, 2)})
    cx, cz, r = 40, 56, 19
    tube(s, [(cx + r*.74, 40, cz - r*.68), (cx + r*.74 + 16, 40, cz - r*.68 - 15)], 2.6)
    ring_plate(s, xz(0, 42, 0), circle(cx, cz, r), circle(cx, cz, r - 3.2), 2.5, BOLD)
