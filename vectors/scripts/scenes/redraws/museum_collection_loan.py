from scenes.redraws._s5 import *  # noqa: F401,F403
from geometry import EDGE, oval
from scenes.redraws._kit import badge
from scenes.redraws._w3 import Surface

DESCRIPTION = 'A slatted museum shipping crate on a pallet has one slat left off, showing the ring sculpture braced inside, under an outbound arrow badge.'


def draw(s):
    for x in (0, 40, 80):
        block(s, x, 0, 0, 8, 70, 6)
    block(s, -4, -4, 6, 100, 78, 3)
    close = tray(s, 0, 0, 9, 92, 70, 60, 3)
    r = front(s, 46, 36, 30)
    s.tube([r.p(20*cos(radians(t)), 30 + 20*sin(radians(t)), 0) for t in range(0, 361, 8)], 2.6, BOLD)
    block(s, 30, 30, 12, 32, 12, 18)
    close()
    f = front(s, 0, 70, 9)
    for k in range(5):
        f.line([(0, 12*k + 12), (92, 12*k + 12)], DETAIL)
    for x in (8, 84):
        f.line([(x, 0), (x, 60)], DETAIL)
    sd = side(s, 92, 70, 9)
    for k in range(5):
        sd.line([(0, 12*k + 12), (70, 12*k + 12)], DETAIL)
    lid = F(s, (-2, -2, 69), (1, 0, 0), (0, -.55, .83))
    lid.plate(rr(96, 40, 1), 3)
    for k in range(1, 4):
        lid.line([(0, k*10), (96, k*10)], DETAIL)
    badge(s, "arrow", 104, 78, 50, 12)


# Shared with other figures.
def ring_sculpture(face, x, v, size, ink=EDGE):
    """Print a ring sculpture with a block pedestal."""
    for rx, ry in ((.35, .39), (.18, .23)):
        face.stroke([(a, b) for a, b in oval(x, v + .10 * size, rx * size, ry * size, count=31)], ink)
    face.rect(x - .38 * size, v - .50 * size, .76 * size, .18 * size, .02 * size, ink)
