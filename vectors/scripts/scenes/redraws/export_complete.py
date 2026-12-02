from scenes.redraws._kit import badge
from scenes.redraws._s3 import letter_trays

DESCRIPTION = "A stacked out-tray holds the exported pages, with a check badge on its front."


def draw(s):
    right, front, top = letter_trays(s)
    badge(s, "check", right - 6, front + 2, 9, 11)
