from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import drum

DESCRIPTION = "A three-tier database drum with its top tier filled carries a check badge standing at its upper corner."


def draw(s):
    drum(s, 0, 0, 0, 30, 18, top_ink=BOLD)
    badge(s, "check", 30, 24, 52, 12)
