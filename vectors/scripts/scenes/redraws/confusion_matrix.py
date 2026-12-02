from scenes.redraws._s1 import BOLD, DETAIL, EDGE, cyl, prism, tray

DESCRIPTION = "A two-by-two sorting tray holds round and triangular tokens, the correctly sorted diagonal compartments in bold."


def tri(s, x, y, z, ink):
    prism(s, [(x - 5, y + 3, z), (x + 5, y + 3, z), (x, y + 3, z + 8)], (0, -6, 0), ink)


def draw(s):
    def inside(s, floor, w, d, h):
        x, y, z = floor(0, 0)
        for (i, j), kind in {(0, 0): "o", (1, 0): "t", (0, 1): "o", (1, 1): "t"}.items():
            cx, cy = x + 16 + i*36, y + 14 + j*30
            ink = BOLD if i == j else EDGE
            if (i, j) == (0, 0):
                for dx, dy in ((-6, -4), (6, 2), (-3, 6)):
                    cyl(s, cx + dx, cy + dy, z, 5, 3, ink)
            elif (i, j) == (1, 1):
                for dx in (-8, 6):
                    tri(s, cx + dx, cy, z, ink)
            elif kind == "t":
                tri(s, cx, cy, z, ink)
            else:
                cyl(s, cx, cy, z, 5, 3, ink)
        s.face([(x + w/2 - .8, y, z), (x + w/2 + .8, y, z), (x + w/2 + .8, y, z + h), (x + w/2 - .8, y, z + h)], EDGE)
        s.face([(x + w/2 + .8, y, z), (x + w/2 + .8, y + d, z), (x + w/2 + .8, y + d, z + h), (x + w/2 + .8, y, z + h)], EDGE)
        s.face([(x, y + d/2 - .8, z + h), (x + w, y + d/2 - .8, z + h), (x + w, y + d/2 + .8, z + h), (x, y + d/2 + .8, z + h)], EDGE)
        s.face([(x, y + d/2 + .8, z), (x + w, y + d/2 + .8, z), (x + w, y + d/2 + .8, z + h), (x, y + d/2 + .8, z + h)], EDGE)
    tray(s, 0, 0, 0, 76, 64, 12, 2, inside)
