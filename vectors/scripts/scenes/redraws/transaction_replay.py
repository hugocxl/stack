from scenes.redraws._kit import badge
from scenes.redraws.transaction_boundary import database

DESCRIPTION = "A refresh badge overlaps the top corner of a three-platter database cylinder with banded edges and status lights."


def draw(s):
    database(s, 0, 0, 0, 44)
    badge(s, "refresh", 56, 10, 72, 14)
