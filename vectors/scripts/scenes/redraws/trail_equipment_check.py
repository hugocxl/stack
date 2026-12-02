from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, arc_pts, front, rod, side

DESCRIPTION = "A hiking backpack with a flap lid, side bottle pocket and front zip pocket carries a check badge on the pocket."


def draw(s):
    body = front(s, 0, 40, 0)
    outline = [(0, 0), (70, 0)] + arc_pts(56, 82, 14, 0, 90, 8) + arc_pts(14, 82, 14, 90, 180, 8)
    body.plate(outline, 40)
    rod(s, (70, 20, 0), (70, 20, 34), 9)                      # side bottle pocket
    s.ellipse(70, 20, 34, 9, 9, DETAIL)
    lid = body.at(0, 0, 3)
    lid.plate([(-2, 56)] + arc_pts(56, 82, 16, 0, 90, 8)[0:1] + [(72, 82), (72, 60)] +
              arc_pts(56, 82, 16, 0, 90, 8) + arc_pts(14, 82, 16, 90, 180, 8) + [(-2, 82)], 3)
    lid.rect(30, 52, 10, 8, 1.5, DETAIL)
    pocket = body.at(0, 0, 3)
    pocket.raised(__import__("geometry").rounded(10, 6, 50, 38, 6), 6)
    zip_ = body.at(0, 0, 9)
    zip_.line([(14, 38), (56, 38)], DETAIL)
    zip_.rect(46, 30, 5, 8, 1.5, BOLD)
    for x in (16, 54):
        rod(s, (x, 41, 0), (x, 41, 4), 1.2)
    badge(s, "check", 64, 52, 18, 11)
