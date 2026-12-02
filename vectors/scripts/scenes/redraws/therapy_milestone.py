from scenes.redraws._s9 import BOLD, DETAIL, EDGE, cylinder, front, rod

DESCRIPTION = "Stepping stones rise one by one toward the tallest stone, which carries a milestone flag."


def draw(s):
    stones = [(-10, 96, 4), (26, 86, 10), (50, 58, 16), (62, 26, 23), (92, 4, 31)]
    for i, (x, y, h) in enumerate(reversed(stones)):
        cylinder(s, x, y, 0, 15, h, BOLD if i == 0 else EDGE)
    for x, y, h in stones[:-1]:
        s.ellipse(x, y, h, 9, 9, DETAIL)
    x, y, h = stones[-1]
    rod(s, (x, y, h), (x, y, h + 58), 1.3)
    flag = front(s, x, y, h + 34)
    flag.plate([(0, 0), (30, 12), (0, 24)], 1.2, BOLD)
    flag.line([(5, 7), (14, 12)], DETAIL)
