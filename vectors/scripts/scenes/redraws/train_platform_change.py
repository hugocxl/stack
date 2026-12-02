from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, arrow2, front, rod

DESCRIPTION = "An overhead station sign on two posts shows opposing arrows between two train fronts, each above its own platform edge."


def train(g, x, ink):
    g.rect(x, 12, 26, 28, 5, ink)
    g.rect(x + 4, 26, 18, 9, 2, DETAIL)
    g.circle(x + 6, 18, 2, DETAIL)
    g.circle(x + 20, 18, 2, DETAIL)
    g.line([(x - 2, 6), (x + 28, 6)], ink)


def draw(s):
    for x in (14, 156):
        s.box(x - 8, -10, 0, 16, 16, 4, 2)
        rod(s, (x, -2, 4), (x, -2, 96), 2.8)
    b = front(s, 0, 2, 70)
    b.plate([(0, 0), (170, 0), (170, 48), (0, 48)], 8)
    b.rect(4, 4, 162, 40, 2, DETAIL)
    for x in (8, 162):
        b.circle(x, 40, 1.2, DETAIL)
        b.circle(x, 8, 1.2, DETAIL)
    train(b.at(0, 0, 0), 18, EDGE)
    train(b.at(0, 0, 0), 126, BOLD)
    arrow2(b, [(58, 30), (112, 30)], BOLD, 5)
    arrow2(b, [(112, 18), (58, 18)], EDGE, 5)
