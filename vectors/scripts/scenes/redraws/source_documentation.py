from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, top

DESCRIPTION = "A tabbed source dossier lies open on a ruled record, with a raised chain-link reference tab clipped to its edge."


def draw(s):
    f = top(s, 0, 100, 0)
    f.plate([(0, 0), (120, 0), (120, 90), (80, 90), (74, 98), (40, 98), (34, 90), (0, 90)], 3)
    d = f.at(10, 8, 0)
    d.plate([(0, 0), (96, 0), (96, 74), (0, 74)], .8)
    d.rect(6, 58, 40, 8, 1.5, EDGE)
    for i in range(6):
        d.line([(6, 48 - i*7), (6 + (80 if i % 2 else 64), 48 - i*7)], DETAIL)
    tab = f.at(0, 0, 0).raised([(120, 30), (150, 30), (150, 56), (120, 56)], 3, BOLD)
    tab.loop(arc_pts(130, 43, 5, 90, 270, 10) + arc_pts(136, 43, 5, 270, 450, 10), BOLD)
    tab.loop(arc_pts(136, 43, 5, 90, 270, 10) + arc_pts(142, 43, 5, 270, 450, 10), BOLD)
