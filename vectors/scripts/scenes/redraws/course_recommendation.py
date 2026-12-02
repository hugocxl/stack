from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, rr, seg, slab, squircle, tilt
from scenes.redraws.course_catalog import mortarboard

DESCRIPTION = "A featured course book stands on a display stand with a mortarboard on its cover, marked by a star badge."


def draw(s):
    blk(s, 0, 0, 0, 70, 44, 4, 2)
    s.face([(10, 6, 4), (60, 6, 4), (60, 14, 50), (10, 14, 50)], EDGE)
    at = tilt(4, 34, 8, 72)
    slab(s, at, squircle(62, 82, 2), 8, BOLD)
    rr(s, at, 5, 5, 52, 72, 1.5, DETAIL)
    mortarboard(s, at, 31, 54, 1, BOLD)
    seg(s, at, [(14, 26), (48, 26)], EDGE)
    seg(s, at, [(18, 19), (44, 19)], DETAIL)
    blk(s, 2, 32, 4, 66, 6, 7, 1.5)
    badge(s, "star", 66, 40, 70, 10)
