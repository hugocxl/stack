from scenes.redraws._kit import badge
from scenes.redraws._s0 import card_reader

DESCRIPTION = "A profile card with an empty portrait frame stands in a desk card reader, a padlock badge on its corner."


def draw(s):
    x, y, z = card_reader(s, led=0, empty=True)
    badge(s, "lock", x, y, z, 9)
