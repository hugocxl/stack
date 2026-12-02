from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, browser, monitor, turned

DESCRIPTION = "A desktop display shows a populated data table, and a small flask of sample liquid stands on the desk in front of it."


def draw(s):
    g = monitor(s, 0, 0, 0, 120, 80)
    w, h = 112, 72
    browser(g, w, h, sidebar=False)
    g.grid(6, 6, w - 12, 50, 4, 6, DETAIL)
    for i in range(4):
        for j in range(6):
            g.line([(10 + i*25, 10 + j*8.3), (10 + i*25 + (8 + (i*7 + j*5) % 12), 10 + j*8.3)], GUIDE)
    turned(s, [(14, 0), (14, 2), (12, 8), (5, 20), (4, 30), (5, 32), (.01, 32)], 138, 14, 0)
    s.ellipse(138, 14, 9, 11, 11, BOLD)
