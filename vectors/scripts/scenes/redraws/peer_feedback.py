from geometry import DETAIL, EDGE
from scenes.redraws._w3 import Surface, sheet, speech_outline

def conversation(face, x, v, w, h, *, depth=2, lines=2):
    """Attach a speech balloon with a short tail to the local face."""
    face.plate(speech_outline(x, v, w, h), depth)
    widths = [w * .64, w * .43][:lines]
    face.rules(x + w * .18, v + h * .66, widths, gap=h * .24, ink=EDGE)


# Redrawn as a true isometric drawing.
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import sheet, slab, tube

DESCRIPTION = "Two sticky notes from classmates sit on a written assignment beside a pencil, the newest outlined in bold."


def draw(s):
    f = sheet(s, 0, 0, 0, 80, 100, 1, fold=12)
    f.rows(8, 90, (50, 60, 56, 40), 6)
    f.rows(8, 56, (60, 52, 58, 30), 6)
    n1 = slab(s, 44, 14, 1, 30, 30, .8)
    n1.rows(5, 22, (20, 16, 12), 5)
    n2 = slab(s, 50, 52, 1, 30, 30, .8, ink=BOLD)
    n2.rows(5, 22, (20, 14), 5)
    tube(s, [(10, 70, 3), (40, 104, 3)], 2.4, EDGE)
    s.line([(10, 70, 3), (6.5, 66, 3)], EDGE)
