from scenes.redraws._s3 import BOLD, DETAIL, EDGE, GUIDE, drum_x, fy, panel, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A paint roller on a frame rolls down a wall panel, leaving a bold filled band inside the marked-out area."


def draw(s):
    wall = left_face(0, 0, 0)
    panel(s, wall, 120, 90, 4, 1)
    s.line([wall(u, v) for u, v in [(16, 12), (104, 12), (104, 78), (16, 78), (16, 12)]], GUIDE, dashed=True)
    for u in range(20, 62, 4):
        s.line([wall(u, 14), wall(u, 76)], DETAIL)
    s.line([wall(62, 14), wall(62, 76)], BOLD)
    # The roller: a drum along x against the wall, its frame and handle toward the viewer.
    drum_x(s, 60, 92, 7, 64, 7, BOLD)
    s.tube([(92, 7, 64), (96, 7, 64), (96, 16, 56), (96, 26, 40)], 1.4)
    s.tube([(96, 26, 40), (96, 34, 26)], 3.2)
