from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import front, line, plate
from scenes.redraws._s7 import rack

DESCRIPTION = "A small house plaque is mounted on top of a server tower above its drive bays."


def draw(s):
    h = rack(s, 0, 0, units=3, w=48, d=60, uh=16)
    z = h
    s.box(8, 22, z, 32, 22, 3, 1.5, DETAIL)
    plaque = front(10, 36, z + 3)
    outline = [(0, 0), (28, 0), (28, 16), (14, 28), (0, 16)]
    from scenes.redraws._s2 import slab
    slab(s, plaque, outline, 4, BOLD)
    plate(s, plaque.lift(.1), 11, 0, 7, 11, .2, .8, EDGE)
    line(s, plaque, [(4, 18), (14, 26), (24, 18)], DETAIL)
