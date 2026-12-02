from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, lanyard_badge, profile

DESCRIPTION = "An upright guest pass hangs from a lanyard clip with a contact pictogram and a bold validity band, and a clock badge on that band."


def draw(s):
    c = lanyard_badge(s, 0, 0, 0, 66, 96)
    profile(c, 33, 56, 13, EDGE)
    c.rules(14, 34, [38, 28], 6)
    c.rect(8, 8, 50, 12, 2, BOLD)
    badge(s, "clock", 60, 4, 14, 11)
