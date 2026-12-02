from scenes.redraws._s1 import BOLD, DETAIL, EDGE, badge, blk, leg, rbox, seg, top

DESCRIPTION = "An empty tablet-arm classroom chair waits with its writing surface swung down, under a plus badge."


def draw(s):
    for x, y in ((2, 2), (30, 2), (2, 30), (30, 30)):
        leg(s, x, y, 0, 24, 1.3)
    blk(s, 0, 0, 24, 32, 32, 3, 2)
    rbox(s, (0, 0, 27), (32, 0, 0), (0, 3, 0), (0, -4, 30))
    leg(s, 34, 24, 24, 36, 1.2)
    s.box(30, 4, 36, 30, 28, 2, 4, BOLD)
    seg(s, top(30, 4, 38), [(6, 20), (22, 20)], DETAIL)
    leg(s, 34, 10, 24, 36, 1.2)
    badge(s, "plus", 36, 0, 64, 10)
