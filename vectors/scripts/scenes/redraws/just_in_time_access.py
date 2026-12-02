from scenes.redraws._s4 import *

DESCRIPTION = "A timed padlock with a dial set into its body has sprung its shackle open for a short window."


def draw(s):
    body = padlock(s, 0, 0, 0, 70, 60, 20, open_=True, mark_=False)
    circle(s, body, 35, 30, 20, EDGE)
    for k in range(12):
        a = radians(90 - k*30)
        path(s, body, [(35 + 16*cos(a), 30 + 16*sin(a)), (35 + 18.5*cos(a), 30 + 18.5*sin(a))], DETAIL)
    path(s, body, arc(35, 30, 13, 90, 30, 8), BOLD)
    path(s, body, [(35, 30), (35, 41)], BOLD)
    path(s, body, [(35, 30), (46, 36)], BOLD)
    circle(s, body, 35, 6, 2, DETAIL)
