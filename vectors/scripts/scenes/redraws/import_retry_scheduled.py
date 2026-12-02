from scenes.redraws._s4 import *

DESCRIPTION = "A sheet-fed scanner holds its full stack in the input tray, with a clock badge for the scheduled retry."


def draw(s):
    scanner(s, inp=5, out=0)
    badge(s, "clock", 122, 96, 18, 14)
