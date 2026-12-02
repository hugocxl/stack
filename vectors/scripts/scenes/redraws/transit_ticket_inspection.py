from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, magnifier, ticket

DESCRIPTION = "A magnifying glass lies over the barcode on the stub of a notched rail ticket with a train emblem."


def draw(s):
    body, stub = ticket(s, 0, 0, 0, 130, 58, EDGE, .64)
    body.rect(12, 22, 24, 20, 4, EDGE)
    body.rect(15, 32, 18, 7, 1.5, DETAIL)
    body.circle(17, 25, 1.8, DETAIL)
    body.circle(31, 25, 1.8, DETAIL)
    body.rules(44, 40, [30, 22], 7)
    body.rect(44, 12, 26, 8, 1.5, DETAIL)
    glass = stub.at(0, 0, 8)
    magnifier(glass, 22, 14, 16, -90, 26)
    glass.circle(22, 14, 9, BOLD)
