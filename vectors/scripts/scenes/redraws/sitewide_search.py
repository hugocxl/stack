from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, browser, front, magnifier, monitor

DESCRIPTION = "A desktop display shows three stepped browser windows, and a loupe stands in front framing a result in the frontmost one."


def draw(s):
    g = monitor(s, 0, 0, 0, 130, 86)
    for i in range(3):
        x, v = 6 + i*12, 34 - i*12
        g.at(0, 0, 0).raised([(x, v), (x + 70, v), (x + 70, v + 40), (x, v + 40)], 1.2, BOLD if i == 2 else EDGE)
        w = g.at(0, 0, 1.2)
        w.line([(x, v + 34), (x + 70, v + 34)], DETAIL)
        w.rules(x + 6, v + 26, [40, 30], 6, GUIDE)
    loupe = front(s, 0, 30, 0)
    magnifier(loupe, 76, 50, 16, -90, 22)
