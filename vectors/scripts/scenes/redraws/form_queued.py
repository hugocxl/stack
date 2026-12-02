from scenes.redraws._kit import badge
from scenes.redraws._s3 import drop_box

DESCRIPTION = "A steel form drop box holds a form half inserted in its top slot, with a clock badge."


def draw(s):
    drop_box(s, lifted=0)
    badge(s, "clock", 62, 44, 52, 12)
