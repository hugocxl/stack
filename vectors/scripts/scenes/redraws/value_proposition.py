from geometry import rounded
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, front, rod

DESCRIPTION = "A product box stands on a display plinth with a check rosette pinned to its front."


def draw(s):
    s.box(-10, -10, 0, 110, 90, 16, 3)
    s.box(10, 10, 16, 70, 50, 70, 2)
    face = front(s, 10, 60, 16)
    face.line([(35, 0), (35, 70)], DETAIL)
    s.line([(45, 10, 86), (45, 60, 86)], DETAIL)
    s.line([(10, 35, 86), (80, 35, 86)], DETAIL)
    side = front(s, 10, 60, 16)
    ros = face.at(0, 0, 0)
    ros.raised([(26, 16), (31, 4), (35, 10), (39, 4), (44, 16)], 1)
    ros.raised(arc_pts(35, 30, 15, 0, 360, 40)[:-1], 2.5)
    badge = face.at(0, 0, 2.5)
    badge.circle(35, 30, 11, DETAIL)
    badge.glyph("check", 35, 30, 8, BOLD)
