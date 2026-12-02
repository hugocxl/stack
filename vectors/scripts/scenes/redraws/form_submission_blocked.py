from scenes.redraws._kit import badge
from scenes.redraws._s3 import drop_box

DESCRIPTION = "A steel form drop box has its top slot shut under a locked bar, with a lock badge."


def draw(s):
    drop_box(s, sheet=False, flap=True)
    badge(s, "lock", 62, 44, 52, 12)
