from scenes.redraws._s5 import *  # noqa: F401,F403
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._w3 import Surface, clipboard

DESCRIPTION = 'A vase stands on a conservation turntable while a magnifier on an arm frames the small chip in its rim.'


def draw(s):
    from scenes.redraws._sf import turned
    s.disk(0, 0, 0, 40, 40, 5)
    s.disk(0, 0, 5, 34, 34, 3)
    turned(s, [(.5, 0), (12, 0), (20, 14), (21, 30), (14, 46), (9, 52), (10, 60), (12, 62), (.5, 62)], 0, 0, 8, EDGE, steps=4)
    s.ellipse(0, 0, 70, 12, 12, DETAIL)
    s.line([(9, 7, 70), (10, 9, 66), (12, 6, 69)], BOLD)
    slab(s, 46, -30, 0, 26, 26, 6, 4)
    s.tube([(59, -17, 6), (59, -17, 96), (30, -17, 96), (20, 5, 84)], 1.6)
    f = lean(s, 0, 10, 72, 30)
    s.tube([f.p(10 + 12*cos(radians(t)), 2 + 12*sin(radians(t))) for t in range(0, 361, 8)], 1.8, BOLD)


# Shared with other figures.
def vase_outline(face, x, v, size, *, chipped=False, ink=EDGE):
    """Print the same accession vessel on both conservation records."""
    rim = [(.08, .5), (.14, .36), (.24, .45), (.28, .5)] if chipped else []
    outline = [(-.28, .5), *rim, (.30, .5), (.30, .39), (.19, .36),
               (.17, .18), (.34, .07), (.40, -.12), (.34, -.30), (.24, -.40),
               (.21, -.49), (-.21, -.49), (-.24, -.40), (-.34, -.30),
               (-.40, -.12), (-.34, .07), (-.17, .18), (-.19, .36), (-.28, .39)]
    face.stroke([(x + a * size, v + b * size) for a, b in outline], ink, closed=True)
    face.rules(x - .21 * size, v - .40 * size, [.42 * size])
