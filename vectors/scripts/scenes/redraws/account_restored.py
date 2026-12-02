from scenes.redraws._kit import badge
from scenes.redraws._s0 import card_reader

DESCRIPTION = "A profile card stands back in its desk card reader with a refresh badge on its corner."


def draw(s):
    x, y, z = card_reader(s)
    badge(s, "refresh", x, y, z, 9)
