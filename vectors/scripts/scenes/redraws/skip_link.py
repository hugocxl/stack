from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, browser, monitor

DESCRIPTION = "A desktop display shows a browser page where a bold arrow jumps from the toolbar past the navigation row to the start of the main article."


def draw(s):
    g = monitor(s, 0, 0, 0, 124, 84)
    w, h = 116, 76
    browser(g, w, h, sidebar=False)
    g.rect(4, 52, w - 8, 10, 2, DETAIL)
    for i in range(5):
        g.rect(8 + i*20, 54, 16, 6, 1.5, GUIDE)
    g.rect(28, 6, 80, 40, 2, EDGE)
    g.rules(34, 38, [60, 50, 64, 40], 7, DETAIL)
    g.line([(14, 64)] + arc_pts(14, 52, 12, 90, 270, 16) + [(28, 40)], BOLD)
    g.line([(23, 44), (28, 40), (23, 36)], BOLD)
