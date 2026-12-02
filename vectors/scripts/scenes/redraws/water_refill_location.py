from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, front, rod, turned

DESCRIPTION = "A wall-mounted refill station fills a capped water bottle standing on its drip grille, a droplet falling from the spout."


def draw(s):
    W, D = 80, 40
    s.box(0, 0, 0, W, 10, 150, 2)
    s.box(0, 0, 110, W, D, 40, 4)
    s.box(4, 0, 20, W - 8, D, 8, 2)
    for k in range(6):
        s.line([(10 + k*12, 4, 28), (10 + k*12, D - 4, 28)], DETAIL)
    f = front(s, 0, D, 110)
    f.rect(8, 22, 26, 12, 2, DETAIL)
    f.circle(62, 28, 4, EDGE)
    rod(s, (40, 22, 110), (40, 22, 102), 3)
    turned(s, [(9, 0), (10, 4), (10, 40), (8, 46), (5, 50), (5, 56), (.01, 56)], 40, 22, 28)
    s.ellipse(40, 22, 48, 10, 10, BOLD, -45, 135)
    s.ellipse(40, 22, 40, 10, 10, DETAIL, -45, 135)
    turned(s, [(.01, 0), (2, 1), (2.6, 3), (1.6, 5.4), (.01, 7)], 40, 22, 90, BOLD)
