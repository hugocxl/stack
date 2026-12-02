from scenes.redraws._s4 import *

DESCRIPTION = "A sheet-fed scanner has passed only part of its stack into the output ledge, with a warning triangle at its front."


def draw(s):
    scanner(s, inp=3, out=2)
    warning(s, 128, 100, 2, 40)
