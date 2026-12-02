from geometry import BOLD
from scenes.redraws._s6 import keyboard

DESCRIPTION = "A keyboard's Tab key is pressed down and drawn in bold, moving focus to the next control."


def draw(s):
    k = keyboard(s, 0, 0, 0, bold=(1, 0), pressed=(1, 0))
    k.glyph("arrow", 11.5, 19.2, 3.6, BOLD)
