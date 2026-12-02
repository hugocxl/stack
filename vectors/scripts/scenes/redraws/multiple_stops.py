from scenes.redraws._s5 import *  # noqa: F401,F403

DESCRIPTION = 'A small delivery van drives a winding road model past three numbered-free stop signs standing at its kerb.'


def draw(s):
    b = slab(s, 0, 0, 0, 150, 100, 4, 6)
    t = b.top
    road = [(6, 24), (50, 24), (70, 36), (84, 64), (104, 78), (146, 80)]
    t.line([(x, y - 10) for x, y in road], EDGE)
    t.line([(x, y + 10) for x, y in road], EDGE)
    t.line(road, GUIDE, dashed=True)
    for (x, y), ink in (((44, 12), EDGE), ((96, 56), BOLD), ((132, 68), EDGE)):
        py = 100 - y
        slab(s, x - 4, py - 4, 4, 8, 8, 2, 2)
        post(s, x, py, 6, 40, 1.4)
        sg = front(s, x - 9, py + .5, 38)
        sg.plate(circ(9, 8, 9), 1.6, ink)
        sg.circle(9, 8, 5.5, DETAIL)
        sg.line([(5.5, 8), (12.5, 8)], ink)
    v = block(s, 10, 68, 4, 34, 22, 20)
    v.front.rect(3, 9, 9, 8, 1, DETAIL)
    v.front.rect(15, 9, 9, 8, 1, DETAIL)
    v.side.rect(4, 9, 14, 8, 1, DETAIL)
    c = block(s, 44, 68, 4, 14, 22, 13)
    c.side.rect(4, 6, 14, 5, 1, DETAIL)
    for x in (18, 50):
        F(s, (x, 90.5, 8), (1, 0, 0), (0, 0, 1)).plate(circ(0, 0, 4.4), 2.4)
