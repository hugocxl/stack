from scenes.redraws._s4 import *

DESCRIPTION = "A tablet on its stand shows an video lesson with a download bar filling beneath it."


def draw(s):
    scr = tablet_stand(s, 0, 0, 120, 84, 16)
    rect(s, scr, 26, 26, 58, 40, 4, EDGE)
    loop(s, scr, [(48, 36), (48, 56), (64, 46)], EDGE)
    rect(s, scr, 20, 10, 70, 6, 3, DETAIL)
    rect(s, scr, 20, 10, 46, 6, 3, BOLD)
    mark(s, scr, "down", 98, 13, 5, BOLD)
