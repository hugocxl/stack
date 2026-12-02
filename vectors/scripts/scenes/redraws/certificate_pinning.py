from scenes.redraws._s1 import BOLD, DETAIL, EDGE, certificate_face, easel_stand, frame, seg, side
from scenes.redraws._sf import padlock

DESCRIPTION = "A framed certificate on a desk easel is locked to its stand by a padlock through the frame's hasp."


def draw(s):
    at = easel_stand(s, 0, 20, 96, 70)
    inner = frame(s, at, 96, 70, 4)
    certificate_face(s, inner, 88, 62)
    hx, hy, hz = at(96, 14)
    s.box(hx - 1, hy - 4, hz - 4, 8, 4, 10, 1)
    s.tube([(hx + 5, hy - 2, hz + 3), (hx + 9, hy - 2, hz + 3)], 1.2, EDGE)
    padlock(s, hx - 4, hy + 2, hz - 34, 26, 22, 8, shackle=6)
