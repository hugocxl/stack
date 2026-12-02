from scenes.redraws._s4 import *

DESCRIPTION = "An open laptop runs a terminal with a blinking prompt, cabled to a small local server box beside it."


def draw(s):
    s.box(140, -20, 0, 40, 70, 46, 4)
    f = R(180, 50, 0)
    for k in range(4):
        path(s, f, [(8, 8 + k*8), (48, 8 + k*8)], DETAIL)
    circle(s, f, 60, 36, 1.8, BOLD)
    s.tube([(140, 20, 3), (130, 20, 3), (130, 50, 3)], 1.6)
    scr = laptop(s, 0, 0, 120, 76, 76, 12)
    rect(s, scr, 4, 54, 102, 10, 2, DETAIL)
    for k, w in enumerate((40, 56, 30, 46)):
        path(s, scr, [(8, 44 - k*9), (12, 40.5 - k*9), (8, 37 - k*9)], DETAIL)
        path(s, scr, [(16, 40.5 - k*9), (16 + w, 40.5 - k*9)], DETAIL)
    path(s, scr, [(8, 8), (12, 11.5), (8, 15)], BOLD)
    rect(s, scr, 16, 8, 7, 7, 1, BOLD)
