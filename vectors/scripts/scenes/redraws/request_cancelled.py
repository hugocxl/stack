from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import line, rows
from scenes.redraws._s7 import ticket_dispenser

DESCRIPTION = "A request ticket hangs from the slot of a numbered ticket dispenser, an X badge on its detachable stub."


def request_ticket(s):
    """The ticket dispenser with its hanging ticket; returns the ticket plane (u across, v down)."""
    ticket = ticket_dispenser(s)
    rows(s, ticket, 5, 8, (16, 10), 4, EDGE)
    line(s, ticket, [(5, 24), (12, 24)], DETAIL)
    return ticket


def draw(s):
    ticket = request_ticket(s)
    p = ticket.at(26, 26, 2)
    badge(s, "x", p[0], p[1], p[2], 11)
