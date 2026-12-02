from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, ticket

DESCRIPTION = "A perforated admission ticket with a star and seat rows lies flat, a clock badge standing above its stub."


def draw(s):
    body, stub = ticket(s, 0, 0, 0, 130, 58, EDGE, .7)
    from math import cos, radians, sin
    body.loop([(24 + (10 if i % 2 == 0 else 4.2)*cos(radians(90 + 36*i)), 30 + (10 if i % 2 == 0 else 4.2)*sin(radians(90 + 36*i))) for i in range(10)], BOLD)
    body.rules(42, 40, [38, 28], 7)
    for k in range(4):
        body.rect(42 + k*11, 12, 8, 8, 1.2, DETAIL)
    badge(s, "clock", 142, 34, 14, 12)
