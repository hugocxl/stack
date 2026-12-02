from scenes.redraws._kit import glyph
from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, loop, oval, plate, smooth
from scenes.redraws._sf import left_face

DESCRIPTION = "A ribbon-tied gift box with an upright bow carries a hanging tag printed with a crossed-out coin."


def draw(s):
    s.box(-32, -26, 0, 64, 52, 34, 2)
    s.box(-34, -28, 30, 68, 56, 9, 2)
    for x in (-4, 4):
        s.line([(x, -28, 39), (x, 28, 39), (x, 28, 30)], EDGE)
        s.line([(x, 26, 30), (x, 26, 0)], DETAIL)
    for y in (-4, 4):
        s.line([(-34, y, 39), (34, y, 39), (34, y, 30)], EDGE)
        s.line([(32, y, 30), (32, y, 0)], DETAIL)
    # Two bow loops stand upright along the ribbon, with a knot between them.
    face = left_face(0, 1, 39)
    for sign in (-1, 1):
        lobe = smooth([(0, 2), (sign*8, 13), (sign*17, 16), (sign*19, 9), (sign*10, 3)], 5, closed=True)
        plate(s, face, lobe, 2, (0, -1, 0))
        s.line([face(sign*3, 3), face(sign*12, 9)], DETAIL)
    s.box(-3.5, -2, 39, 7, 6, 5, 1.6)
    # The tag hangs from the ribbon on the front face of the box.
    s.line([(4, 28, 30), (12, 28, 22)], DETAIL)
    tag = left_face(0, 28.5, 0)
    plate(s, tag, [(10, 21), (14, 24), (26, 24), (26, 4), (10, 4)], 1, (0, -1, 0), BOLD)
    loop(s, tag, [(13.5 + a, 20.8 + b) for a, b in oval(0, 0, 1.2, 1.2, count=16)], DETAIL)
    loop(s, tag, [(18 + a, 12 + b) for a, b in oval(0, 0, 5, 5, count=36)], EDGE)
    glyph(s, "slash", 18, 28.5, 12, 7, BOLD)
