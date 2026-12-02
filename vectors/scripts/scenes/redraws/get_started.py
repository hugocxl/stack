from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, fx, fy, panel, rrect
from scenes.redraws._sf import left_face, plate

DESCRIPTION = "Three broad steps rise to an open doorway, light falling out across the top step."


def draw(s):
    # Wall with the door opening, facing +y.
    plate(s, left_face(0, 0, 30), [(0, 0), (30, 0), (30, 64), (62, 64), (62, 0), (92, 0), (92, 88), (0, 88)], 6, (0, -1, 0))
    # The door swung open inward (behind the opening), seen through it.
    for k, (y, h) in enumerate(((0, 30), (20, 20), (40, 10))):
        s.box(-4, y, 0, 100, 20, h, 1, ink=BOLD if k == 0 else EDGE)
    for x in (34, 58):
        s.line([(x, 2, 30), (x - 6, 18, 30)], GUIDE)
    s.line([(30, 0.5, 30.2), (62, 0.5, 30.2)], DETAIL)
