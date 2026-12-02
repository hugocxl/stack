from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import front, line, rod_x

DESCRIPTION = "A sealed software carton rides a hand truck tipped back on its wheels, a bold ground arrow showing it rolling back."


def draw(s):
    rod_x(s, -6, 58, 0, 8, 1.4)
    for x in (-8, 54):
        s.disk(x, 0, 0, 0, 0, 0)
    from scenes.redraws._s2 import side, circle
    for x in (-6, 58):
        w = side(x, 0, 8)
        from geometry import oval
        s.face([(x, 0 + 9*__import__('math').cos(__import__('math').radians(a)), 8 + 9*__import__('math').sin(__import__('math').radians(a))) for a in range(0, 360, 10)], EDGE)
        s.face([(x + 4, 0 + 9*__import__('math').cos(__import__('math').radians(a)), 8 + 9*__import__('math').sin(__import__('math').radians(a))) for a in range(0, 360, 10)], EDGE)
        circle(s, side(x + 4, 0, 8), 0, 0, 3, DETAIL)
    # Hand truck: nose plate, frame rails and wheels on an axle along x.
    s.box(0, 20, 0, 52, 22, 2.5, 1)
    for x in (2, 46):
        s.box(x, 2, 2.5, 4, 4, 92, 1)
    for z in (30, 60):
        rod_x(s, 2, 50, 4, z, 1.3, DETAIL)
    s.box(6, 6, 2.5, 40, 34, 40, 2)
    s.box(6, 6, 42.5, 40, 34, 30, 2)
    for z in (2.5, 42.5):
        s.line([(26, 40, z), (26, 40, z + 40 if z < 40 else z + 30)], DETAIL)
    f = front(6, 40, 52)
    line(s, f, [(10, 6), (6, 10), (10, 14)], EDGE)
    line(s, f, [(17, 5), (22, 15)], EDGE)
    line(s, f, [(30, 6), (34, 10), (30, 14)], EDGE)
    s.tube([(4, 4, 94), (4, 4, 104), (48, 4, 104), (48, 4, 94)], 2, EDGE)
    arrow(s, [(26, 46, 0), (26, 74, 0)], BOLD, head=8)
