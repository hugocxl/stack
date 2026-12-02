from geometry import BOLD, DETAIL
from scenes.redraws._kit import badge
from scenes.redraws.bike_share import bicycle

DESCRIPTION = "A city bicycle locks into a docking post with a check badge beside the latch."


def draw(s):
    s.box(104, -14, 0, 14, 18, 3, 2)
    s.box(106, -11, 3, 9, 11, 40, 2)
    s.line([(115, -4, 34), (115, -4, 38)], DETAIL)
    bicycle(s)
    s.tube([(106, -4, 30), (92, -4, 30), (80, 2, 30)], 1.8, BOLD)
    badge(s, "check", 128, 2, 24, 10.5)
