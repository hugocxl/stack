from scenes.redraws._s4 import *

DESCRIPTION = "A blister pack lies with two capsules already taken and the rest still sealed, a pause badge beside it."


def draw(s):
    blister(s, 0, 0, 0, 4, 2, taken={(0, 1), (1, 1)})
    badge(s, "pause", 106, 70, 16, 13)
