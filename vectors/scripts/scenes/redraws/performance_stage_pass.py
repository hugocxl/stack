from geometry import DETAIL, EDGE, rounded
from scenes.redraws._w3 import Surface

def curtain(face, x, v, w, h):
    """Print the proscenium and the two swept-back curtains."""
    face.rect(x, v, w, h, 2, EDGE)
    face.rules(x, v + h * .82, [w], ink=EDGE)
    for anchor, side in ((x, 1), (x + w, -1)):
        for fold in (.29, .46):
            face.stroke([(anchor + side * w * a, v + h * b) for a, b in (
                (fold, .82), (fold*.88, .64), (fold*.50, .41), (.13, .32),
                (.18, .16), (.22, 0)
            )], EDGE if fold == .46 else DETAIL)


# Redrawn as a true isometric drawing.
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import card, portrait, slab

DESCRIPTION = "A laminated backstage pass with a clip and a looped lanyard lies on a dressing table, its star in bold."


def draw(s):
    pts = [(48, 6, 4)]
    from math import cos, radians, sin
    for a in range(0, 361, 15):
        pts.append((48 + 40*sin(radians(a)), -30 - 34*(1 - cos(radians(a)))/2 + 36*(1 - cos(radians(a)))/2*0 - 30*sin(radians(a/2))**2*1.4, 1.4))
    s.tube([(48, 4, 2)] + [(48 + 38*sin(radians(a)), 4 - 70*sin(radians(a/2))**2, 1.4) for a in range(0, 361, 15)], 2.2, EDGE)
    slab(s, 42, -2, 2.6, 12, 10, 3, 2)
    c = card(s, 10, 8, 0, 76, 104, 2.4, 6)
    c.box(29, 6, 18, 5, 2.5, DETAIL)
    c.glyph("star", 38, 34, 13, BOLD)
    c.box(10, 56, 24, 30, 2, DETAIL)
    portrait(c, 22, 71, 20, DETAIL)
    c.rows(40, 62, (26, 20, 24), 7)
    c.line([(0, 94), (76, 94)], DETAIL)
    del pts
