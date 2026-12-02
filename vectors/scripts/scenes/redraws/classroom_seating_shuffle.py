from scenes.redraws._s1 import BOLD, EDGE, badge, blk, chair, leg

DESCRIPTION = "Four school desks with chairs stand in two rows, one chair moved to a new desk under a refresh badge."


def desk(s, x, y, ink=EDGE):
    for dx, dy in ((2, 2), (30, 2), (2, 18), (30, 18)):
        leg(s, x + dx, y + dy, 0, 26, 1.1, ink)
    blk(s, x, y, 26, 32, 20, 2.5, 1.5, ink)


def draw(s):
    for row, y in enumerate((0, 46)):
        for col, x in enumerate((0, 50)):
            desk(s, x, y)
            if (row, col) != (0, 1):
                chair(s, x + 16, y + 30, "-y")
    chair(s, 104, 24, "-x", ink=BOLD)
    badge(s, "refresh", 92, 50, 52, 11)
