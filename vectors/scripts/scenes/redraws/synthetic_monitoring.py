from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor

DESCRIPTION = "A desktop uptime monitor shows a scheduled test pulse on a steady line, with a small flask pictogram in its header."


def draw(s):
    g = monitor(s, 0, 0, 0, 124, 80)
    w, h = 116, 72
    browser(g, w, h, sidebar=False)
    g.loop([(8, 50), (8, 58), (6, 60), (14, 60), (12, 58), (12, 50), (16, 44), (4, 44)], EDGE)
    g.rules(22, 54, [30], 0, DETAIL)
    g.grid(4, 6, w - 8, 36, 8, 3, GUIDE)
    g.line([(4, 22), (46, 22), (50, 36), (56, 10), (60, 22), (w - 4, 22)], BOLD)
