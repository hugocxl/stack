from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, cyl, leg, turned

DESCRIPTION = "A studio microphone on a desk stand is checked as the chosen input beside a slim gooseneck microphone."


def draw(s):
    # Gooseneck mic, behind and to the left.
    cyl(s, 0, 0, 0, 12, 3)
    pts = [(0, 0, 3), (0, 0, 30), (2, 0, 42), (7, 0, 49), (13, 0, 52)]
    s.tube(pts, 1.5, EDGE)
    for k in range(2, 8):
        s.line([(0 - 1.6, 0, 3 + k*3), (1.6, 0, 3 + k*3)], DETAIL)
    s.tube([(13, 0, 52), (24, 0, 52)], 3.2, EDGE)
    # Studio mic on its stand.
    cyl(s, 56, 30, 0, 18, 3)
    leg(s, 56, 30, 3, 34, 2)
    s.tube([(48, 30, 34), (48, 30, 42)], 1.3, EDGE)
    s.tube([(64, 30, 34), (64, 30, 42)], 1.3, EDGE)
    s.tube([(48, 30, 34), (64, 30, 34)], 1.3, EDGE)
    turned(s, [(.2, 26), (6, 27), (9, 31), (10, 40), (10, 58), (9, 66), (6, 70), (.2, 71)], 56, 30, 0, BOLD)
    for z in (45, 50, 55):
        s.ellipse(56, 30, z, 10, 10, DETAIL, -60, 150)
    for z in (60, 64):
        s.ellipse(56, 30, z, 9.5 - (z - 60)*.4, 9.5 - (z - 60)*.4, DETAIL, -60, 150)
    badge(s, "check", 80, 40, 30, 10)
