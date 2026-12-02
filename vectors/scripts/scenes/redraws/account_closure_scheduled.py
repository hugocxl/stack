from scenes.redraws._kit import badge
from scenes.redraws._s0 import card_reader

DESCRIPTION = "A profile card stands in a desk card reader with a clock badge on its corner, its closure waiting."


def draw(s):
    x, y, z = card_reader(s)
    badge(s, "clock", x, y, z, 9)
