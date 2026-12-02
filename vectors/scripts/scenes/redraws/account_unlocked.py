from scenes.redraws._kit import badge
from scenes.redraws._s0 import card_reader

DESCRIPTION = "A profile card stands in a desk card reader with an open padlock badge on its corner."


def draw(s):
    x, y, z = card_reader(s)
    badge(s, "unlock", x, y, z, 9)
