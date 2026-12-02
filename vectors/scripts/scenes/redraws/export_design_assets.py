from scenes.redraws._s3 import oval, BOLD, DETAIL, EDGE, fy, panel, rrect
from scenes.redraws._sf import left_face

DESCRIPTION = "Framed prints stand packed in a slatted shipping crate while one framed print is lifted out above it."


def frame(s, x, y, z, w, h, ink=EDGE, art=True):
    at = left_face(x, y, z)
    panel(s, at, w, h, 2.4, 1, ink)
    rrect(s, at, 3, 3, w - 6, h - 6, .6, DETAIL)
    if art:
        s.line([at(6, 7), at(w*.38, h*.55), at(w*.55, h*.38), at(w*.7, h*.6), at(w - 6, 7)], ink if ink == BOLD else DETAIL)
        s.line([at(w*.72 + a, h*.75 + b) for a, b in oval(0, 0, 2.6, 2.6, count=24)], DETAIL)
    return at


def draw(s):
    W, D, H = 76, 46, 30
    s.box(0, 0, 0, W, D, H, 1)
    for y in (12, 22, 32):
        frame(s, 6 + (y % 7), y, 18, W - 18, 26, EDGE, art=False)
    s.box(-1, D - 4, 0, W + 2, 4, H, .6)
    face = fy(-1, D, 0)
    for v in (4, 13, 22):
        rrect(s, face, 2, v, W - 2, 6, .6, DETAIL)
    for x in (-1, W - 3):
        s.box(x, D - 5, -.01, 4, 5.2, H + .5, .4)
    frame(s, 10, 24, 46, W - 20, 34, BOLD)
