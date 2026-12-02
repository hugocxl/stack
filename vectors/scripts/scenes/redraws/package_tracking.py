from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A taped parcel sits at the start of a dashed ground route that bends past two waypoints to a tall standing map pin.'


def draw(s):
    b = slab(s, -10, 0, 0, 170, 110, 4, 8)
    t = b.top
    for k in range(1, 4):
        t.line([(0, k*28), (170, k*28 - 10)], GUIDE)
    for k in range(1, 5):
        t.line([(k*36, 0), (k*36 - 8, 110)], GUIDE)
    c = block(s, 0, 56, 4, 44, 38, 30)
    c.top.line([(22, 0), (22, 38)], DETAIL)
    c.front.line([(22, 30), (22, 22)], DETAIL)
    c.front.rect(4, 6, 12, 8, 1, DETAIL)
    c.side.rect(6, 6, 14, 10, 1, DETAIL)
    route = [(46, 84), (70, 88), (92, 66), (110, 46), (134, 40), (146, 30)]
    s.line([(x, y, 4) for x, y in route], BOLD, dashed=True)
    for x, y in ((92, 66), (134, 40)):
        s.ellipse(x, y, 4, 3, 3, EDGE)
    pin(s, 148, 26, 4, 17, ink=BOLD)
