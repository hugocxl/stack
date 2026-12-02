from scenes.redraws._s4 import *

DESCRIPTION = "A desk card file holds staggered index cards with one card lifted out for re-filing, and a refresh badge in front."


def draw(s):
    card_file(s, 0, 0, 0, 80, 110, 7, lifted=3, lift=22)
    badge(s, "refresh", 88, 112, 14, 14)
