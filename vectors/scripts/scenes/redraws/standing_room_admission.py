from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, ticket

DESCRIPTION = "A perforated standing-room admission ticket lies flat with two side-by-side shoeprints printed on its face."


def draw(s):
    body, stub = ticket(s, 0, 0, 0, 140, 64, EDGE, .7)
    for x, ink in ((20, BOLD), (44, BOLD)):
        body.loop([(x, 14), (x + 10, 14), (x + 12, 22), (x + 11, 32), (x + 5, 36), (x, 32), (x - 1, 22)], ink)
        body.loop([(x + 1, 40), (x + 10, 40), (x + 11, 50), (x + 6, 54), (x + 1, 50)], ink)
    body.rules(66, 46, [24, 18], 7)
    body.rect(66, 12, 24, 10, 2, DETAIL)
