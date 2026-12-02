from math import cos, radians, sin

from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, front

DESCRIPTION = "A thick award seal with a scalloped rim stands on two ribbon tails, a single bold checkmark raised on its face."


def draw(s):
    rib = front(s, 0, -6, 0)
    rib.plate([(-26, 0), (-14, 0), (-6, 30), (-20, 34)], 2)
    rib.plate([(14, 0), (26, 0), (20, 34), (6, 30)], 2)
    seal = front(s, 0, 0, 52)
    rim = [((44 + 2*cos(radians(k*20)))*cos(radians(k*2.5)), (44 + 2*cos(radians(k*20)))*sin(radians(k*2.5))) for k in range(144)]
    seal.plate(rim, 8)
    seal.circle(0, 0, 38, DETAIL)
    face = seal.at(0, 0, 0).raised(arc_pts(0, 0, 32, 0, 360, 48)[:-1], 3)
    face.circle(0, 0, 28, GUIDE)
    face.glyph("check", 0, 0, 20, BOLD)
