from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, smartphone

DESCRIPTION = "A smartphone in a desk stand shows a padlock on its lock screen and carries an approval check badge on its upper corner."


def draw(s):
    g = smartphone(s, 0, 0, 0, 52, 100)
    g.rect(14, 30, 18, 15, 3, BOLD)
    g.line(arc_pts(23, 45, 6, 180, 0, 12), BOLD)
    g.circle(23, 37.5, 1.6, BOLD)
    g.rules(12, 72, [22], 4, DETAIL)
    g.rect(16, 6, 14, 3, 1.5, GUIDE)
    badge(s, "check", 64, 2, 100, 12)
