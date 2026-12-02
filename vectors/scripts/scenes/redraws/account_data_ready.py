from scenes.redraws._kit import badge
from scenes.redraws._s0 import card_reader

DESCRIPTION = "A profile card stands in a desk card reader with a download arrow badge on its corner, its data ready to collect."


def draw(s):
    x, y, z = card_reader(s)
    badge(s, "down", x, y, z, 9)
