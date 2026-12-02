from scenes.redraws._kit import warning
from scenes.redraws._s0 import card_reader

DESCRIPTION = "A profile card stands in a desk card reader with a warning triangle at its upper corner."


def draw(s):
    x, y, z = card_reader(s, led=0)
    warning(s, x, y, z - 8, 22)
