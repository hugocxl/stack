from scenes.redraws._kit import badge
from scenes.redraws.material_samples import swatch_fan

DESCRIPTION = "Three paint-swatch chips stand in a slotted base, the front one carrying a check badge."


def draw(s):
    swatch_fan(s, paint=True)
    badge(s, "check", 15, 5, 68, 13)
