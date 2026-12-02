from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arc_pts, ticket

DESCRIPTION = "A thick support ticket with a headset emblem lies flat, its barcoded stub lifted, with an upward arrow badge."


def draw(s):
    body, stub = ticket(s, 0, 0, 0, 130, 60, EDGE, .7, 0)
    body.line(arc_pts(20, 32, 10, 0, 180, 16), EDGE)
    body.rect(8, 24, 5, 9, 1.5, EDGE)
    body.rect(27, 24, 5, 9, 1.5, EDGE)
    body.line([(30, 24), (30, 18), (22, 16)], DETAIL)
    body.rules(42, 42, [36, 28, 40], 7)
    body.rect(42, 10, 30, 8, 2, BOLD)
    badge(s, "up", 142, 34, 14, 12)
