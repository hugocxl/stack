from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, task

DESCRIPTION = "An index task card stands in a desk holder, a right-arrow badge attached to the end of its owner row."


def draw(s):
    card = task(s, owner=True)
    card.line([(8, 26), (88, 26)], BOLD)
    badge(s, "arrow", 96, 4, 22, 12)
