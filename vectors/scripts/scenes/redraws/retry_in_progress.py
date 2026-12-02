from scenes.redraws._kit import badge
from scenes.redraws.request_cancelled import request_ticket

DESCRIPTION = "A request ticket hangs from the slot of a numbered ticket dispenser, a refresh badge on its stub as it is reissued."


def draw(s):
    ticket = request_ticket(s)
    p = ticket.at(26, 26, 2)
    badge(s, "refresh", p[0], p[1], p[2], 11)
