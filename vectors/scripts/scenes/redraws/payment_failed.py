from geometry import BOLD
from scenes.redraws._s6 import pos_terminal

DESCRIPTION = "A card payment terminal holds a card in its slot while its screen shows a bold X."


def draw(s):
    scr = pos_terminal(s)
    scr.glyph("x", 17, 12, 6, BOLD)
