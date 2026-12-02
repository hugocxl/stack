from geometry import rounded
from scenes.redraws._w3 import Surface, printed_glyph
from scenes.redraws._kit import badge
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fx, fy, panel, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A membership card is pushed into an entry reader pillar marked with a clock badge."


# Shared with other figures.
def membership_pass(s, *, origin=(0, 0, 0)):
    face = Surface(s, origin, rise=(-.49, .87), back=(0, -.87, -.49))
    face.plate(rounded(0, 0, 98, 61, 6), 5)
    return face


def member_emblem(face, x, v, size):
    """An embossed membership seal with a star at its center."""
    face.oval(x, v, size, size, EDGE)
    printed_glyph(face, "star", x, v, size * .77)


def draw(s):
    s.box(-4, -4, 0, 36, 36, 3, 2)
    s.box(0, 0, 3, 28, 28, 70, 3)
    s.box(-2, -2, 73, 32, 32, 8, 2)
    front = fy(0, 28, 3)
    rrect(s, front, 5, 46, 18, 16, 2, EDGE)
    rrect(s, front, 8, 49, 12, 10, 1, DETAIL)
    for v in (10, 14):
        seg(s, front, (6, v), (22, v), DETAIL)
    # The slot on top and the card standing in it.
    s.box(6, 12, 81, 16, 3, .6, .4, ink=DETAIL)
    card = left_face(5, 13.5, 79)
    panel(s, card, 18, 26, 1, 2.5)
    rrect(s, card, 3, 14, 6, 5, 1, DETAIL)
    for v in (8, 11):
        seg(s, card, (3, v), (14, v), DETAIL)
    badge(s, "clock", 30, 34, 60, 11)
