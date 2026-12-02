from scenes.redraws._s1 import BOLD, DETAIL, baseplate, brick

DESCRIPTION = "A two-by-two brick lifts off a studded baseplate, leaving its four studs bare beside the bricks still attached."


def draw(s):
    baseplate(s, 0, 0, 8, 6)
    brick(s, 0, 0, 3.2, 4, 2)
    brick(s, 48, 16, 3.2, 2, 4)
    brick(s, 8, 32, 3.2, 3, 2)
    for x, y in ((36, 26), (44, 34)):
        s.line([(x, y, 6), (x, y, 26)], DETAIL, dashed=True)
    brick(s, 32, 22, 28, 2, 2, BOLD)
