from geometry import BOLD
from scenes.redraws._s7 import rack

DESCRIPTION = "One blade server slides forward out of a four-unit rack cabinet, its vents and status light showing."


def draw(s):
    rack(s, 0, 0, units=4, out=2, w=60, d=52, uh=15)
