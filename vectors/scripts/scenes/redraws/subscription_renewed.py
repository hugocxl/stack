from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, lean, receipt, top

DESCRIPTION = "A curled subscription receipt stands on the desk with itemized charges and a bold circular renewal arrow beside its total."


def draw(s):
    s.box(-6, -24, 0, 80, 34, 4, 2)
    r = receipt(lean(s, 0, 4, 4, 10), 68, 108)
    r.rules(8, 94, [36, 50, 44, 50], 8, DETAIL)
    for v in (86, 78, 70, 62):
        r.line([(50, v), (60, v)], DETAIL)
    r.line([(6, 50), (62, 50)], GUIDE)
    r.rect(6, 30, 36, 12, 2, BOLD)
    r.line(arc_pts(54, 36, 7, 40, 320, 24), BOLD)
    tip = arc_pts(54, 36, 7, 320, 320, 1)[0]
    r.line([(tip[0] - 4, tip[1]), tip, (tip[0], tip[1] + 4)], BOLD)
    r.rules(8, 18, [40, 30], 5, GUIDE)
