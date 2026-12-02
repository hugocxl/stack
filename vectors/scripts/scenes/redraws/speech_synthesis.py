from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, front, lean, top

DESCRIPTION = "A text page leans in a reading stand beside a small cube speaker whose cone faces out with two sound waves."


def draw(s):
    s.box(0, -30, 0, 90, 40, 6, 3)
    p = lean(s, 4, 6, 6, 16)
    p.plate([(0, 0), (82, 0), (82, 100), (0, 100)], 1)
    p.rules(8, 88, [60, 66, 52, 66, 60, 44, 62, 50], 8, DETAIL)
    p.line([(8, 88), (60, 88)], BOLD)
    s.box(100, 10, 0, 44, 40, 44, 4)
    f = front(s, 100, 50, 0)
    f.at(0, 0, 0).raised(arc_pts(22, 22, 14, 0, 360, 40)[:-1], 2)
    f.circle(22, 22, 8, DETAIL)
    f.circle(22, 22, 3, EDGE)
    for r, ink in ((24, BOLD), (32, EDGE)):
        f.at(0, 0, 4).line(arc_pts(22, 22, r, -40, 40, 12), ink)
