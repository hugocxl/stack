from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, ticket

DESCRIPTION = "A workshop admission ticket with a wrench emblem and seat rows lies flat, a plus badge standing on its stub."


def draw(s):
    body, stub = ticket(s, 0, 0, 0, 130, 58, EDGE, .7)
    body.loop([(14, 24), (18, 20), (32, 34), (36, 32), (40, 38), (36, 42), (34, 40), (31, 43), (35, 46), (29, 46), (26, 42), (27, 37), (14, 24)], BOLD)
    body.rules(48, 42, [34, 26], 7)
    body.rect(48, 12, 30, 9, 1.5, DETAIL)
    badge(s, "plus", 142, 34, 14, 12)
