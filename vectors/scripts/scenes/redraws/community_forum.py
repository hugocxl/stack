from geometry import EDGE, rounded
from scenes.redraws._w3 import Surface
from scenes.redraws._s1 import BOLD, DETAIL, chair, cyl, leg, turned

DESCRIPTION = "Chairs gather around a round meeting table with a shared microphone at its centre, a community forum in session."


def balloon(s, origin, width, height, *, right=False, depth=5):
    """An extruded speech balloon with a tail integrated into its lower edge."""
    outline = rounded(0, 0, width, height, height * .22)
    tail = [(width * .38, 0), (width * .15, -height * .33), (width * .16, 0)]
    if right:
        tail = [(width - x, v) for x, v in reversed(tail)]
    # The rounded rectangle starts with its lower-right arc and ends with
    # its lower-left arc, so the closing edge runs left to right.
    face = Surface(s, origin)
    face.plate(outline + tail[::-1], depth, EDGE)
    return face



def draw(s):
    chair(s, 0, -46, "+y")
    chair(s, -46, 0, "+x")
    cyl(s, 0, 0, 0, 14, 2)
    leg(s, 0, 0, 2, 28, 3)
    cyl(s, 0, 0, 28, 36, 3)
    cyl(s, 0, 0, 31, 6, 1.6)
    s.tube([(0, 0, 32.6), (0, 0, 44), (0, 4, 50)], 1.1, BOLD)
    s.tube([(0, 4, 50), (0, 10, 50)], 2.4, BOLD)
    for x, y in ((-18, 8), (14, -14), (12, 18)):
        cyl(s, x, y, 31, 4, 7)
    chair(s, 46, 0, "-x")
    chair(s, 0, 46, "-y")
