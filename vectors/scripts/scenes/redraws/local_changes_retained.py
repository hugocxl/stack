from scenes.redraws._s4 import *

DESCRIPTION = "A tablet on its stand shows a document with a penciled edit kept on the device, its stylus resting in the tray."


def draw(s):
    scr = tablet_stand(s, 0, 0, 120, 84, 16)
    lines(s, scr, 10, 64, [70, 60, 84, 50], 8)
    path(s, scr, [(10, 32), (60, 32)], BOLD)
    path(s, scr, [(10, 26), (40, 26)], DETAIL)
    path(s, scr, smooth([(64, 34), (70, 40), (78, 30), (86, 38)], 3), BOLD)
    pencil(s, 20, 4, 4, 80, 2.2)
    mark(s, scr, "check", 96, 12, 5, EDGE)
