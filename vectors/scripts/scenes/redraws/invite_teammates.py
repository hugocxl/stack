from scenes.redraws._s4 import *
from scenes.redraws._sf import BACK, person, plate, screen

DESCRIPTION = "Stools stand around a round worktable, and one extra stool has been pulled out ready for a new teammate."


def token(s, u, v, r):
    """A round member token with a profile pictogram (used by other figures)."""
    at = screen()
    plate(s, lambda a, b: at(u + a, v + b), oval(0, 0, r, r, count=72)[:-1], r*.22, BACK)
    person(s, at, u, v - r*.08, r*1.1)


def stool(s, x, y, ink=EDGE):
    for dx, dy in ((-8, -8), (8, -8), (-8, 8), (8, 8)):
        s.tube([(x + dx*1.2, y + dy*1.2, 0), (x + dx*.6, y + dy*.6, 30)], 1.3)
    s.line([(x - 9, y + 9, 10), (x + 9, y + 9, 10), (x + 9, y - 9, 10)], DETAIL)
    s.disk(x, y, 30, 13, 13, 5, ink)


def draw(s):
    stool(s, 0, -62)
    stool(s, -62, 0)
    s.disk(0, 0, 0, 16, 16, 3)
    s.tube([(0, 0, 3), (0, 0, 44)], 5)
    s.disk(0, 0, 44, 46, 46, 5)
    top = G(0, 0, 49)
    rect(s, top, -14, -8, 28, 18, 2, DETAIL)
    circle(s, top, 22, 18, 5, DETAIL)
    stool(s, 62, 0)
    stool(s, 30, 96, BOLD)
    for k in range(3):
        s.line([(10 + k*6, 56 + k*10, 1), (14 + k*6, 62 + k*10, 1)], GUIDE)
