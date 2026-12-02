from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import drum

DESCRIPTION = "A database drum stands with its top tier gone to a dashed outline, an X badge at its lower rim."


def draw(s):
    drum(s, 0, 0, 0, 30, 18, ghost_top=True)
    badge(s, "x", 26, 28, 14, 12)
