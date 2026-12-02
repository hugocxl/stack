from geometry import EDGE
from scenes.redraws._kit import arrow
from scenes.redraws.material_samples import swatch_fan

DESCRIPTION = "Three paint-swatch chips stand in a slotted base, with a share arrow leaving it across the floor."


def draw(s):
    swatch_fan(s, paint=True)
    arrow(s, [(10, 22, 0), (10, 58, 0)], EDGE, head=10)
