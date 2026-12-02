from scenes.redraws._s5 import *  # noqa: F401,F403
from geometry import EDGE, rounded
from scenes.redraws._kit import badge
from scenes.redraws._w3 import Surface, printed_glyph

DESCRIPTION = 'A membership card slots into a handheld card terminal whose screen shows a renewal arrow above its keypad.'


def draw(s):
    b = slab(s, 0, 0, 0, 88, 100, 12, 8)
    c = top(s, 22, 128, 5)
    c.raised([(0, 28), (0, 3), (3, 0), (41, 0), (44, 3), (44, 28)], 1.2, BOLD)
    c2 = c.at(0, 0, 1.2)
    c2.rect(5, 12, 10, 8, 1.5, EDGE)
    c2.line([(20, 8), (38, 8)], DETAIL)
    b.front.rect(22, 4, 44, 4, 1.2, DETAIL)
    t = b.top
    t.well(10, 52, 68, 38, 3)
    t.glyph("refresh", 44, 71, 11, BOLD)
    for i in range(3):
        for j in range(3):
            t.key(16 + i*20, 12 + j*12, 16, 8, 1.6, 2)


# Shared with other figures.
def member_pass(s, origin=(0, 0, 0), *, width=94, height=59, lean=.22):
    """A plastic membership pass standing on its long edge."""
    face = Surface(s, origin, rise=(-lean, 1), back=(0, -1, -lean))
    face.plate(rounded(0, 0, width, height, 5), 5)
    return face
