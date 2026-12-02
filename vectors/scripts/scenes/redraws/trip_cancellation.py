from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, ticket

DESCRIPTION = "A boarding pass with an airplane emblem, route rows and a barcoded stub lies flat, with an X badge on the stub."


def draw(s):
    body, stub = ticket(s, 0, 0, 0, 140, 60, EDGE, .68)
    plane = [(0, 3), (-4, 3), (-10, 12), (-14, 12), (-10, 3), (-18, 3), (-21, 7), (-23, 7), (-21, 0)]
    plane = plane + [(x, -y) for x, y in reversed(plane[:-1])]
    body.loop([(30 + 0.9*(x + 12), 36 + 0.9*y) for x, y in [(12, 1.5), (12, -1.5)] + plane[::-1]][::-1], BOLD)
    body.rect(46, 34, 20, 8, 1.5, DETAIL)
    body.rect(70, 34, 18, 8, 1.5, DETAIL)
    body.rules(46, 22, [42, 30], 6)
    body.rect(8, 8, 26, 10, 1.5, DETAIL)
    badge(s, "x", 142, 34, 14, 12)
