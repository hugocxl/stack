from scenes.redraws._kit import badge
from scenes.redraws._s0 import card_reader

DESCRIPTION = "A desk card reader holds a profile card upright in its slot, a check badge on the card's corner and a lit status light."


def draw(s):
    x, y, z = card_reader(s)
    badge(s, "check", x, y, z, 9)
