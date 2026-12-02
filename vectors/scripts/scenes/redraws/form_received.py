from scenes.redraws._kit import badge
from scenes.redraws._s3 import drop_box

DESCRIPTION = "A steel form drop box has swallowed a form down through its top slot, with a down-arrow badge."


def draw(s):
    drop_box(s, lifted=-26)
    badge(s, "down", 62, 44, 52, 12)
