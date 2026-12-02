from math import atan2, degrees

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, prism, rr, seg, tilt

DESCRIPTION = "A desk nameplate holds a blank name field with a bold text cursor waiting after two typed letters' worth of space."


def draw(s):
    blk(s, -4, -4, 0, 108, 42, 2, 2)
    ring = [(100, 32, 2), (100, 4, 2), (100, 12, 30)]
    prism(s, ring, (-100, 0, 0))
    ang = degrees(atan2(28, 20))
    face = tilt(0, 32, 2, ang)
    L = (20**2 + 28**2) ** .5
    s.line([face(0, L), face(100, L)], EDGE)
    rr(s, face, 8, 7, 84, L - 14, 2, EDGE)
    for u in (16, 26):
        rr(s, face, u, 13, 7, L - 26, 1.5, DETAIL)
    seg(s, face, [(38, 11), (38, L - 11)], BOLD)
    seg(s, face, [(35.5, 11), (40.5, 11)], BOLD)
    seg(s, face, [(35.5, L - 11), (40.5, L - 11)], BOLD)
