from scenes.redraws._kit import badge
from scenes.redraws._s3 import letter_trays

DESCRIPTION = "A stacked out-tray holds pages waiting to be exported, with a clock badge on its front."


def draw(s):
    right, front, top = letter_trays(s)
    badge(s, "clock", right - 6, front + 2, 9, 11)
