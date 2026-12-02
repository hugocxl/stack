from geometry import BOLD
from scenes.redraws._s6 import map_pin
from scenes.redraws.material_samples import swatch_fan

DESCRIPTION = "Three paint-swatch chips stand in a slotted base, with a map pin planted beside them."


def draw(s):
    swatch_fan(s, paint=True)
    map_pin(s, 48, 22, 0, 11, 4, BOLD)
