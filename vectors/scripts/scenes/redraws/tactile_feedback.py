from geometry import rounded
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, top

DESCRIPTION = "A smartphone lies flat on the desk buzzing, one short bold vibration arc hugging each of its long sides."


def draw(s):
    p = top(s, 0, 130, 0)
    p.plate(rounded(0, 0, 66, 130, 12), 7)
    p.rect(4, 4, 58, 122, 9, DETAIL)
    p.rect(24, 118, 18, 4, 2, DETAIL)
    p.rules(12, 100, [40, 30], 7, GUIDE)
    g = top(s, 0, 130, 0)
    for side, cx in ((-1, -6), (1, 72)):
        g.line(arc_pts(33, 65, 46, 90 + side*90 - 18*1, 90 + side*90 + 18, 12) if side < 0 else arc_pts(33, 65, 46, -18, 18, 12), BOLD)
        g.line(arc_pts(33, 65, 54, 180 - 12, 180 + 12, 10) if side < 0 else arc_pts(33, 65, 54, -12, 12, 10), DETAIL)
