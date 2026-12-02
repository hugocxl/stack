from scenes.redraws._kit import badge
from scenes.redraws._s8 import task

DESCRIPTION = "An index task card stands in a desk holder with a calendar date field below its title, and a clock badge over that field."


def draw(s):
    task(s, date=True)
    badge(s, "clock", 50, 4, 22, 11)
