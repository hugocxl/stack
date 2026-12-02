from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arrow2, front, lean, rod

DESCRIPTION = "A special-issue magazine leans on an A-frame display stand, a bold rising arrow climbing beside it."


def draw(s):
    for x in (6, 84):
        rod(s, (x, 20, 0), (x, -10, 100), 2)
        rod(s, (x, -40, 0), (x, -14, 90), 2)
    mag = lean(s, 0, 24, 14, 16)
    s.box(-4, 16, 10, 98, 12, 4, 1)
    mag.plate([(0, 0), (90, 0), (90, 116), (0, 116)], 3)
    mag.rect(6, 92, 60, 16, 1.5, BOLD)
    mag.rect(6, 36, 78, 50, 2, EDGE)
    mag.line([(6, 36), (30, 64), (46, 50), (62, 72), (84, 46)], DETAIL)
    mag.circle(70, 76, 4, DETAIL)
    mag.rules(6, 26, [56, 44, 50], 6)
    a = front(s, 110, 30, 0)
    arrow2(a, [(0, 10), (20, 30), (30, 24), (52, 64)], BOLD, 8)
