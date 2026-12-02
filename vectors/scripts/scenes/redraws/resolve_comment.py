from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import front, line, plate, rows

DESCRIPTION = "A framed cork board holds a pinned comment note with three lines, a check badge pinned over its corner as the thread is resolved."


def pin(s, x, y, z, ink=EDGE):
    s.tube([(x, y, z), (x, y + 4, z)], .6, DETAIL)
    s.disk(x, y + 4, z - 2, 2.4, 2.4, 0, ink)
    s.face([(x + 2.4*__import__("math").cos(a/10), y + 4, z + 2.4*__import__("math").sin(a/10)) for a in range(0, 63)], ink)


def draw(s):
    plate(s, front(0, 0, 0), 0, 0, 130, 90, 6, 3)
    board = front(0, 0, 0)
    line(s, board, [(6, 6), (124, 6), (124, 84), (6, 84), (6, 6)], DETAIL)
    for u, v, w, h in ((12, 50, 30, 26), (90, 14, 28, 22)):
        n = plate(s, front(u, 1.5, v), 0, 0, w, h, .6, 1, DETAIL)
        rows(s, front(u, 2.2, v), 4, h - 7, (w - 10, w - 16), 5)
    note = front(40, 2, 22)
    plate(s, note, 0, 0, 48, 50, .8, 1.5, EDGE)
    rows(s, front(40, 2.9, 22), 6, 38, (36, 30, 34), 9, EDGE)
    pin(s, 64, 2.9, 66)
    badge(s, "check", 88, 8, 70, 12)
