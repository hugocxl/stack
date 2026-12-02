from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import circle, front, line, plate

DESCRIPTION = "A metal hook screwed to a wall plate engraved with code brackets catches the looped end of an event cord."


def draw(s):
    plate(s, front(0, 0, 0), 0, 0, 100, 70, 5, 4)
    f = front(0, 0, 0)
    line(s, f, [(34, 56), (26, 50), (34, 44)], EDGE)
    line(s, f, [(46, 42), (54, 58)], EDGE)
    line(s, f, [(66, 56), (74, 50), (66, 44)], EDGE)
    for u in (8, 92):
        circle(s, f, u, 8, 2.5, DETAIL)
        circle(s, f, u, 62, 2.5, DETAIL)
    s.disk(50, 0, 26, 7, 0, 0)
    circle(s, f, 50, 26, 6, EDGE)
    s.tube([(50, 0, 26), (50, 18, 26), (50, 22, 22), (50, 22, 14), (50, 17, 10), (50, 12, 13)], 2.4, BOLD)
    s.tube([(50, 13, 12), (50, 18, 4), (50, 24, -12), (50, 26, -34)], .9, EDGE)
    s.disk(50, 26, -40, 3, 3, 6, EDGE)
