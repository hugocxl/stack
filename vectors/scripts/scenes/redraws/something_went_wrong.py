from scenes.redraws._kit import warning
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, rod

DESCRIPTION = "A thick warning plate with rounded corners stands on a post in a weighted base, a large exclamation mark on its face."


def draw(s):
    s.box(-26, -26, 0, 52, 52, 10, 6)
    rod(s, (0, 0, 10), (0, 0, 60), 3)
    warning(s, 0, 6, 50, 110, 8)
