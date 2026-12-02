from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, ticket_outline, top

DESCRIPTION = "A rail ticket is clipped onto the fare line of an expense form lying flat, the rest of the form ruled into fields."


def draw(s):
    form = top(s, 0, 120, 0)
    form.plate([(0, 0), (90, 0), (90, 120), (0, 120)], 1.5)
    form.rect(8, 100, 30, 10, 1.5, DETAIL)
    for i in range(6):
        v = 86 - i*12
        form.line([(8, v), (60, v)], GUIDE)
        form.rect(64, v - 1, 18, 8, 1, DETAIL)
    form.rect(64, 13, 18, 8, 1, BOLD)
    ticket = form.at(22, 30, 1.5)
    ticket.plate(ticket_outline(64, 32, 4, .7), 1.2, BOLD)
    ticket.line([(45, 2), (45, 30)], DETAIL, dashed=True)
    ticket.rect(6, 16, 18, 10, 1.5, DETAIL)
    ticket.rules(6, 10, [30, 22], 4)
    clip = ticket.at(0, 0, 1)
    clip.loop([(8, 26), (8, 42), (14, 42), (14, 20), (4, 20), (4, 38)], EDGE)
