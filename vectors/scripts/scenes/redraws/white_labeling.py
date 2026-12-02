from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor

DESCRIPTION = "A blank brand plate slides down into the recessed logo holder of a web page's masthead on a desktop display."


def draw(s):
    g = monitor(s, 0, 0, 0, 120, 78)
    w, h = 112, 70
    browser(g, w, h, sidebar=False)
    g.rect(4, 42, w - 8, 16, 2, DETAIL)
    g.rect(8, 45, 30, 10, 2, EDGE, dashed=True)
    g.rules(46, 52, [20, 16, 18], 0)
    for i, x in enumerate((46, 68, 90)):
        g.line([(x, 50), (x + 16, 50)], DETAIL)
    g.rules(8, 34, [70, 60, 76, 40], 6, GUIDE)
    plate = g.at(0, 0, 4)
    plate.plate([(8, 62), (38, 62), (38, 72), (8, 72)], 2.4, BOLD)
    g.line([(23, 60), (23, 57)], DETAIL)
