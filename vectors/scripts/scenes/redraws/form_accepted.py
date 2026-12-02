from scenes.redraws._kit import badge
from scenes.redraws._s3 import drop_box

DESCRIPTION = "A steel form drop box takes a form into its top slot, with a check badge."


def draw(s):
    drop_box(s, lifted=0)
    badge(s, "check", 62, 44, 52, 12)
