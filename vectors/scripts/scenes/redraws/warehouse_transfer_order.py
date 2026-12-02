from scenes.redraws._kit import arrow
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, side

DESCRIPTION = "Two depot buildings with roll-up doors face each other across the yard, a bold transfer arrow leading from one dock to the other."


def depot(s, x, y, ink=EDGE):
    s.box(x, y, 0, 60, 54, 40, 1.5, ink)
    s.solid([(x, y), (x + 60, y), (x + 60, y + 54), (x, y + 54)], 40, 12,
            top=[(x, y + 24), (x + 60, y + 24), (x + 60, y + 30), (x, y + 30)], crease=False, ink=ink)
    door = front(s, x, y + 54, 0)
    door.rect(14, 0, 32, 28, 0, EDGE)
    for k in range(1, 7):
        door.line([(14, k*4), (46, k*4)], DETAIL)
    door.rect(4, 30, 6, 4, 0, DETAIL)


def draw(s):
    depot(s, 0, 0)
    depot(s, 120, 0, EDGE)
    arrow(s, [(30, 70, 0), (30, 90, 0), (150, 90, 0), (150, 64, 0)], BOLD, 8)
