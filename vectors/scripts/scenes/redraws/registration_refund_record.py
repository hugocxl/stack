from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import line, rows
from scenes.redraws._s7 import ticket_dispenser

DESCRIPTION = "A ticket dispenser issues a refund slip while two coins sit in its return cup, a curved return badge beside it."


def draw(s):
    slip = ticket_dispenser(s)
    rows(s, slip, 5, 8, (16, 10), 4, EDGE)
    s.box(14, 30, 2, 28, 10, 6, 2)
    s.disk(24, 36, 8, 4.5, 4.5, 1.6, BOLD)
    s.disk(31, 35, 8, 4.5, 4.5, 1.6, EDGE)
    badge(s, "back", 66, 30, 20, 11)
