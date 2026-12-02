from geometry import oval
from scenes.redraws._s4 import *

DESCRIPTION = "Two lanyard name badges hang from one shared clip ring, the new member's badge in front."


def avatar(face, x, v, size, ink=EDGE):
    """Print a featureless profile pictogram in a square of the given size (used by other figures)."""
    place = face.viewer_axes(x, v)
    face.stroke([place(a, b) for a, b in oval(0, size * .21, size * .17, size * .17, count=24)], ink)
    face.stroke([place(a * size, b * size) for a, b in (
        (-.35, -.34), (-.35, -.26), (-.28, -.16), (-.15, -.10),
        (.15, -.10), (.28, -.16), (.35, -.26), (.35, -.34), (-.35, -.34)
    )], ink)


def draw(s):
    s.tube([(40, -6, 140), (10, -6, 112), (30, -6, 100)], 1.8)
    s.tube([(40, -6, 140), (80, -6, 116), (66, -6, 102)], 1.8)
    s.line([(40 + 6*cos(radians(a)), -6, 146 + 6*sin(radians(a))) for a in range(0, 361, 15)], EDGE)
    for i, (x, y, z) in enumerate(((44, -14, 8), (0, 6, 0))):
        ink = BOLD if i == 1 else EDGE
        s.box(x + 22, y - 2, z + 92, 16, 4, 8, 2)
        at = F(x, y, z)
        slab(s, at, squircle(60, 92, 5), 2, ink)
        rect(s, at, 22, 80, 16, 4, 2, DETAIL)
        rect(s, at, 8, 34, 44, 40, 2, DETAIL)
        circle(s, at, 30, 58, 7, DETAIL)
        path(s, at, arc(30, 38, 12, 160, 20, 12), DETAIL)
        lines(s, at, 10, 22, [40, 28], 7, EDGE if i == 1 else DETAIL)
