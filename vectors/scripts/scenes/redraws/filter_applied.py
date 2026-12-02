from scenes.redraws._kit import badge
from scenes.redraws._s3 import funnel_stand

DESCRIPTION = "A filter funnel on a lab stand has drained into its beaker, filled to a bold level, beside a check badge."


def draw(s):
    funnel_stand(s, fill=26)
    badge(s, "check", 76, 56, 22, 12)
