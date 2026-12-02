from scenes.redraws._kit import badge
from scenes.redraws._s0 import card_reader

DESCRIPTION = "A profile card stands in a desk card reader with a pause badge on its corner, the account on hold."


def draw(s):
    x, y, z = card_reader(s)
    badge(s, "pause", x, y, z, 9)
