from geometry import BOLD, DETAIL
from scenes.redraws._s6 import pos_terminal

DESCRIPTION = "A card payment terminal holds a card in its slot while its screen shows a bold clock face."


def draw(s):
    scr = pos_terminal(s)
    scr.oval(17, 12, 8, 8, DETAIL)
    scr.glyph("clock", 17, 12, 7, BOLD)
