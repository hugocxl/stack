from scenes.redraws._s4 import *

DESCRIPTION = "A desk card file holds a complete run of staggered index cards, with a check badge in front."


def draw(s):
    card_file(s, 0, 0, 0, 80, 110, 7)
    badge(s, "check", 88, 112, 14, 14)
