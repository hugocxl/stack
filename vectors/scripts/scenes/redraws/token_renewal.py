from geometry import rounded
from scenes.redraws._kit import badge
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, ring_plate

DESCRIPTION = "A thick hardware security token shows a masked passcode in its display above a round button, with a key ring and a refresh badge."


def token(s, state):
    body = front(s, 0, 0, 0)
    ring = front(s, 24, -6, 104)
    ring_plate(ring, 0, 0, 10, 3, 2.5)
    body.plate(rounded(0, 0, 50, 108, 22), 16)
    body.circle(25, 98, 4, EDGE)
    win = body.at(0, 0, 0)
    win.raised(rounded(7, 56, 36, 24, 4), -1.6 if False else 1.2, DETAIL)
    d = body.at(0, 0, 1.2)
    for k in range(6):
        d.circle(12 + k*5.2, 68, 1.4, BOLD)
    d.line([(10, 61), (40, 61)], GUIDE)
    btn = body.at(0, 0, 0)
    btn.raised(__import__("geometry").oval(25, 30, 10, 10, 0, 360, 36)[:-1], 2.4)
    body.circle(25, 30, 13, DETAIL)
    for k in range(3):
        body.line([(18 + k*7, 8), (18 + k*7, 14)], GUIDE)
    badge(s, state, 52, 6, 66, 12)


def draw(s):
    token(s, "refresh")
