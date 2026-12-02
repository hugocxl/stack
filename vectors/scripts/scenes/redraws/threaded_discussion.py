from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, bubble, front

DESCRIPTION = "Three speech balloons step in from the left on a wall panel, joined by two elbow reply connectors."


def draw(s):
    wall = front(s, 0, 0, 0)
    wall.plate([(0, 0), (130, 0), (130, 120), (0, 120)], 4)
    for i, (x, v) in enumerate(((10, 82), (34, 46), (58, 10))):
        b = wall.at(x, v, 0).raised(bubble(62, 26, 6, .2), 5, BOLD if i == 2 else EDGE)
        b.rules(8, 18, [40, 30], 6)
        if i < 2:
            wall.line([(x + 8, v - 9), (x + 8, v - 36 + 13), (x + 22, v - 36 + 13)], DETAIL)
