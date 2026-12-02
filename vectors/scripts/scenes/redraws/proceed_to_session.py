from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, panel, spanel

DESCRIPTION = "A conference wayfinding post carries three direction plates, the plate pointing to the session in bold."


def plate(s, x, z, w, right, ink, face_x=False):
    if right:
        pts = [(0, 0), (w, 0), (w + 8, 7), (w, 14), (0, 14)]
    else:
        pts = [(-8, 7), (0, 0), (w, 0), (w, 14), (0, 14)]
    del pts
    return panel(s, x, 8, z, w, 14, 2.4, 1, ink)


def draw(s):
    block(s, -10, -10, 0, 28, 28, 4, 3)
    block(s, 0, 0, 4, 8, 8, 120)
    f = panel(s, 8, 6, 90, 60, 16, 2.4, 1, BOLD)
    f.glyph("arrow", 48, 8, 6, BOLD)
    f.rows(6, 8, (28,), 5)
    g = spanel(s, 8.5, 2, 70, 50, 14, 2.4, 1)
    g.rows(6, 7, (30,), 5)
    h = panel(s, -52, 6, 50, 52, 14, 2.4, 1)
    h.glyph("back", 8, 7, 5, EDGE)
    h.rows(18, 7, (26,), 5)
