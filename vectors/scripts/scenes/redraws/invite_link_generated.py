from scenes.redraws._s4 import *

DESCRIPTION = "A new chain link, drawn bold, is joined onto the end of a short chain lying on the table."


def draw(s):
    chain(s, 0, 0, 0, 4, 48, 24, 3.6, [EDGE, EDGE, EDGE, BOLD])
    badge(s, "plus", 150, 18, 32, 12)
