from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, browser, monitor

DESCRIPTION = "A desktop telehealth call window shows a stethoscope in its video area above call controls, and carries a clock badge for the wait."


def draw(s):
    g = monitor(s, 0, 0, 0, 124, 80)
    w, h = 116, 72
    browser(g, w, h, sidebar=False)
    g.rect(6, 18, 104, 44, 2, EDGE)
    g.line(arc_pts(50, 50, 9, 200, 340, 14), BOLD)
    g.line([(50, 41), (50, 32)] + arc_pts(62, 32, 12, 180, 360, 14)[1:] + [(74, 40)], BOLD)
    g.circle(74, 43, 3, BOLD)
    for i in range(3):
        g.circle(46 + i*12, 10, 3.4, EDGE if i != 1 else DETAIL)
    badge(s, "clock", 116, 4, 92, 12)
