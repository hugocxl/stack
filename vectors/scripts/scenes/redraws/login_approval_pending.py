from scenes.redraws._s4 import *

DESCRIPTION = "A phone stands in a dock showing a sign-in request with approve and deny buttons, waiting under an hourglass mark."


def draw(s):
    s.box(-8, -14, 0, 66, 34, 8, 6)
    scr = phone(s, 0, 0, 8, 50, 98, 6)
    rect(s, scr, 10, 56, 24, 24, 12, EDGE)
    circle(s, scr, 22, 72, 4, DETAIL)
    path(s, scr, arc(22, 58, 8, 150, 30, 8), DETAIL)
    lines(s, scr, 8, 46, [28, 20], 6)
    rect(s, scr, 4, 10, 17, 10, 3, DETAIL)
    rect(s, scr, 23, 10, 17, 10, 3, BOLD)
    x, y = 82, 0
    s.box(x - 13, y - 13, 0, 26, 26, 4, 2)
    s.box(x - 13, y - 13, 46, 26, 26, 4, 2)
    for dx, dy in ((10, -10), (-10, 10), (10, 10)):
        s.tube([(x + dx, y + dy, 4), (x + dx, y + dy, 46)], 1.1)
    turned(s, [(8, 4), (7, 9), (2.4, 23), (2.4, 27), (7, 41), (8, 46)], x, y, 0, steps=4)
    turned(s, [(7.6, 30), (6, 40), (.1, 44)], x, y, 0, BOLD, steps=3) if False else None
    s.ellipse(x, y, 36, 5, 5, BOLD)
    s.line([(x + 1, y + 1, 25), (x + 1, y + 1, 12)], BOLD)
