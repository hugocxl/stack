from scenes.redraws._kit import badge
from scenes.redraws._s0 import card_reader

DESCRIPTION = "Two profile cards stand one behind the other in a desk card reader, a check badge on the front card."


def draw(s):
    x, y, z = card_reader(s, cards=2)
    badge(s, "check", x, y, z, 9)
