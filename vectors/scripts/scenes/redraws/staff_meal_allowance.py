from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, ticket

DESCRIPTION = "A perforated staff meal voucher lies flat with a fork and knife pictogram and a boxed value field on its stub."


def draw(s):
    body, stub = ticket(s, 0, 0, 0, 130, 60, EDGE, .66)
    body.line([(16, 14), (16, 46)], BOLD)
    for x in (13, 16, 19):
        body.line([(x, 38), (x, 46)], BOLD)
    body.line([(13, 38), (19, 38)], BOLD)
    body.loop([(26, 14), (26, 46), (30, 40), (30, 30), (27, 28)], BOLD)
    body.rules(40, 42, [36, 28], 7)
    stub.rect(8, 22, 26, 16, 2, BOLD)
    stub.line([(14, 30), (28, 30)], EDGE)
