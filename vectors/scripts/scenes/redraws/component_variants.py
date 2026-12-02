from scenes.redraws._s1 import BOLD, brick

DESCRIPTION = "Three bricks from the same family stand in a row at one, two and four studs long, the middle variant in bold."


def draw(s):
    brick(s, 0, 0, 0, 2, 1)
    brick(s, 24, 0, 0, 2, 2, BOLD)
    brick(s, 48, 0, 0, 2, 4)
