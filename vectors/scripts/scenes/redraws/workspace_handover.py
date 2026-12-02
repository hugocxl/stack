from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, browser, laptop, top

DESCRIPTION = "An open laptop shows a workspace owner field with a right-arrow badge, and a tagged key ring lies on the desk beside it, ready to hand over."


def draw(s):
    deck, g = laptop(s, 0, 0, 0, 120, 78, 76)
    w, h = 110, 66
    browser(g, w, h)
    g.rect(32, 36, 72, 16, 2, BOLD)
    g.circle(40, 44, 4, EDGE)
    g.rules(48, 46, [40, 28], 4)
    g.rules(32, 26, [60, 50, 66], 6, GUIDE)
    tag = top(s, 132, 70, 0)
    tag.plate([(0, 0), (22, 0), (22, 30), (11, 38), (0, 30)], 1.6)
    tag.circle(11, 30, 2, DETAIL)
    tag.rules(4, 20, [14, 10], 5)
    tag.line(arc_pts(11, 46, 8, 0, 360, 30), EDGE)
    key = top(s, 132, 70, 0)
    key.at(0, 0, 0).raised([(16, 50), (40, 50), (40, 54), (36, 54), (36, 58), (32, 58), (32, 54), (16, 54)], 1.6, EDGE)
    badge(s, "arrow", 116, 2, 50, 11)
